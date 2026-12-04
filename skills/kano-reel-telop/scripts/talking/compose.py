#!/usr/bin/env python3
"""raw.mov にイメージ動画・拡大を入れ、2つのレイアウトに配置し、テロップを重ね、倍速にして書き出す。

使い方: python3 compose.py <作業フォルダ> <出力.mp4> [倍速=1.16] [--skip-render]
  作業フォルダ: raw.mov, data.js, enable.txt, inserts.json, template.html（＋図解で使う画像）
  --skip-render: テロップ層の書き出しを飛ばし、final_1x.mov から効果音・倍速だけやり直す（数分）
  --no-sfx     : 効果音を付けない
  --prep       : イメージ動画・拡大を入れた raw_b.mov だけ作って終わる（静止画の確認用・数分）
  --end <秒>   : カット後の秒（倍速前）でそこまでにする。YouTube 版は特典案内（公式LINE〜）を落とす＝speed.json の切り替え秒を使う

手順
  1. raw_b.mov  : 拡大（ZOOM）→ イメージ動画（BROLL・縦長だけ・黒フィルター60%）を重ねる
  2. base.mov   : 通常モード（方眼背景＋角丸の動画カード）と、解説モード（上に図解・下に動画の窓）を enable.txt で切り替える
  3. final_1x.mov: scripts/build.sh でテロップ層（template.html）を4並列で書き出して重ねる（60秒あたり10〜15分）
  4. 出力.mp4   : sfx.json の効果音を声に重ね、倍速に（声の高さは保つ）
  5. 音量       : -14 LUFS・ピーク -1dB 以下にそろえる（SNSで小さく聞こえない）
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.dirname(os.path.dirname(HERE))
A = SK + '/assets/talking'
W, OUT = sys.argv[1], sys.argv[2]
END = None
if '--end' in sys.argv:  # --end <秒>：カット後の秒（倍速前）でそこまでにする。YouTube 版で特典案内を落とす時など
    k = sys.argv.index('--end'); END = float(sys.argv[k + 1]); del sys.argv[k:k + 2]
args = [a for a in sys.argv[3:] if not a.startswith('--')]
SPEED = float(args[0]) if args else 1.16
SKIP = '--skip-render' in sys.argv

def ff(*a):
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', *a], check=True)

if not SKIP:
    ins = json.load(open(W + '/inserts.json'))
    inputs = ['-i', W + '/raw.mov']; fc = []; cur = '0:v'
    for k, z in enumerate(ins['zoom']):
        s = z['scale']
        fc.append(f"[{cur}]split[zr{k}][zs{k}];[zs{k}]crop=iw/{s}:ih/{s}:(iw-ow)*{z.get('x', 0.5)}:(ih-oh)*{z.get('y', 0.3)},scale=1080:1920,setsar=1[zz{k}];"
                  f"[zr{k}][zz{k}]overlay=enable='between(t,{z['start']},{z['end']})'[zo{k}]")
        cur = f'zo{k}'
    br = ins['broll']
    for k, b in enumerate(br):
        n = k + 1
        clip = b['clip'] if os.path.isabs(b['clip']) else os.path.join(W, b['clip'])
        inputs += ['-ss', str(b['ss']), '-i', clip]
        d = b['end'] - b['start']
        if any(abs(o['start'] - b['end']) < 0.02 for o in br): d += 0.05  # 次のイメージ動画と1コマ重ねて、元の映像がチラッと見えるのを防ぐ
        # 黒フィルター：dk で暗くした映像を、dark の割合（0.6＝60%）で元の映像に重ねる
        dk = 'eq=saturation=0.65,colorlevels=romax=0.5:gomax=0.5:bomax=0.56,vignette=PI/4'
        if b.get('heavy'):  # マイナスを強調する場面：もっと暗く・色を抜く（明るい素材でも沈んで見える）
            dk = 'eq=saturation=0.35:brightness=-0.06,colorlevels=romax=0.34:gomax=0.34:bomax=0.40,vignette=PI/3.2'
        fc.append(f"[{n}:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p,split[bo{n}][bk{n}];"
                  f"[bk{n}]{dk}[bd{n}];[bd{n}][bo{n}]blend=all_mode=normal:all_opacity={b['dark']},"
                  f"tpad=stop_mode=clone:stop_duration=3,trim=duration={d:.3f},setpts=PTS-STARTPTS+{b['start']}/TB[bx{n}];"
                  f"[{cur}][bx{n}]overlay=eof_action=pass[bv{n}]")
        cur = f'bv{n}'
    fc.append(f'[{cur}]format=yuv420p[v]')
    ff(*inputs, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '0:a',
       '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-threads', '3', '-c:a', 'pcm_s16le', W + '/raw_b.tmp.mov')
    os.replace(W + '/raw_b.tmp.mov', W + '/raw_b.mov')  # 途中で止めても壊れた raw_b.mov が残らないように

    if '--prep' in sys.argv:  # イメージ動画・拡大を入れた raw_b.mov だけ作る（preview.py で確かめる用）
        print('raw_b.mov を作りました'); sys.exit(0)
    E = open(W + '/enable.txt').read().strip()
    # 'plain' のイメージ動画の間は、上の暗いグラデーションなしの枠（over_p.png）にする
    P = '+'.join(f"between(t,{b['start']},{b['end']})" for b in json.load(open(W + '/inserts.json'))['broll'] if b.get('plain')) or '0'
    ff('-i', W + '/raw_b.mov', '-loop', '1', '-framerate', '30', '-i', A + '/over_n.png', '-loop', '1', '-framerate', '30', '-i', A + '/over_e.png',
       '-loop', '1', '-framerate', '30', '-i', A + '/over_p.png',
       '-filter_complex',
       "[0:v]split=3[a][b][c];[a]scale=960:1707,pad=1080:1920:60:90[pn];[pn][1:v]overlay=shortest=1[N0];"
       "[c]scale=960:1707,pad=1080:1920:60:90[pp];[pp][3:v]overlay=shortest=1[PP];"
       f"[N0][PP]overlay=enable='{P}'[N];"
       "[b]scale=900:1600,crop=900:960:0:320,pad=1080:1920:90:960[pe];[pe][2:v]overlay=shortest=1[E];"
       f"[N][E]overlay=enable='{E}',format=yuv420p[v]",
       '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-threads', '3', '-c:a', 'pcm_s16le', W + '/base.tmp.mov')
    os.replace(W + '/base.tmp.mov', W + '/base.mov')

    subprocess.run(['rm', '-rf', W + '/frames'])
    subprocess.run(['bash', SK + '/scripts/build.sh', W + '/base.mov', W, W + '/final_1x.mov'], check=True)
    subprocess.run(['rm', '-rf', W + '/frames'])

# 効果音（sfx.json があれば声に重ねる。素材は Drive から作業フォルダの se/ に落とす）
SE = json.load(open(A + '/se.json'))['sounds']
sfx = json.load(open(W + '/sfx.json')) if os.path.exists(W + '/sfx.json') and '--no-sfx' not in sys.argv else []
if END: sfx = [e for e in sfx if e[0] < END - 0.3]
inputs = ['-i', W + '/final_1x.mov']; amix = []
os.makedirs(W + '/se', exist_ok=True)
SG = float(open(W + '/sfx_gain.txt').read()) if os.path.exists(W + '/sfx_gain.txt') else 0  # 効果音全体の音量調整（dB）
for k, (tt, name) in enumerate(sfx):
    f = f"{W}/se/{name}.mp3"
    if not os.path.exists(f):
        subprocess.run(['curl', '-sL', '-o', f, f"https://drive.usercontent.google.com/download?id={SE[name]['id']}&export=download&confirm=t"], check=True)
    inputs += ['-i', f]
    ms = int(round(tt * 1000))
    amix.append(f"[{k + 1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={SE[name]['gain'] + SG}dB,adelay={ms}|{ms}[s{k}]")
if amix:
    af = ';'.join(amix) + ';[0:a]' + ''.join(f'[s{k}]' for k in range(len(amix))) + \
         f'amix=inputs={len(amix) + 1}:duration=first:normalize=0,alimiter=limit=0.95[mx]'
else:
    af = '[0:a]anull[mx]'
# 倍速：全体 SPEED。speed.json に [出力の秒, 倍速] があれば、そこから先だけ変える
SP = json.load(open(W + '/speed.json')) if os.path.exists(W + '/speed.json') else []
cuts = [[0, SPEED]] + [x for x in SP if x[0] > 0 and (END is None or x[0] < END)]
n = len(cuts)
vf = f'[0:v]split={n}' + ''.join(f'[vi{i}]' for i in range(n)) + ';' if n > 1 else '[0:v]null[vi0];'
af += f';[mx]asplit={n}' + ''.join(f'[ai{i}]' for i in range(n)) if n > 1 else ';[mx]anull[ai0]'
for i, (a, v) in enumerate(cuts):
    b = f':{cuts[i + 1][0]}' if i + 1 < n else (f':{END}' if END else '')
    vf += f'[vi{i}]trim={a}{b},setpts=PTS-STARTPTS,setpts=PTS/{v}[vo{i}];'
    af += f';[ai{i}]atrim={a}{b},asetpts=PTS-STARTPTS,atempo={v}[ao{i}]'
vf += ''.join(f'[vo{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0,fps=30,format=yuv420p[v]'
af += ';' + ''.join(f'[ao{i}]' for i in range(n)) + f'concat=n={n}:v=0:a=1[a]'
ff(*inputs, '-filter_complex', vf + ';' + af,
   '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-threads', '3',
   '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT)

# 音量をSNSの目安にそろえる（-14 LUFS・ピーク -1dB 以下）。2回測って一定の量だけ上げ下げする＝声の抑揚はそのまま
# 元の音量（-20 LUFS 前後）のままだと、他のリールより小さく聞こえる
import re as _re
tmp = OUT + '.tmp.mp4'; os.replace(OUT, tmp)
m = subprocess.run(['ffmpeg', '-nostdin', '-i', tmp, '-vn', '-af', 'loudnorm=I=-14:TP=-2:LRA=11:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
J = json.loads(_re.search(r'\{[^{}]*"input_i"[^{}]*\}', m).group(0))
ln = (f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={J['input_i']}:measured_TP={J['input_tp']}:measured_LRA={J['input_lra']}"
      f":measured_thresh={J['input_thresh']}:offset={J['target_offset']}:linear=true,aresample=48000,alimiter=limit=0.78:level=false")  # 最後にピークを -2.2dB で頭打ち（AAC で少し上がるため余裕を持たせる）
ff('-i', tmp, '-c:v', 'copy', '-af', ln, '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT)
os.remove(tmp)
r = subprocess.run(['ffmpeg', '-nostdin', '-i', OUT, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = _re.findall(r'I:\s+(-?[0-9.]+) LUFS', r)[-1]; P = _re.findall(r'Peak:\s+(-?[0-9.]+) dBFS', r)[-1]
d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT], capture_output=True, text=True).stdout.strip()
print('完成:', OUT, d, '秒 / 音量', I, 'LUFS・ピーク', P, 'dB')

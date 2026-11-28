#!/usr/bin/env python3
"""raw.mov にイメージ動画・拡大を入れ、2つのレイアウトに配置し、テロップを重ね、倍速にして書き出す。

使い方: python3 compose.py <作業フォルダ> <出力.mp4> [倍速=1.08] [--skip-render]
  作業フォルダ: raw.mov, data.js, enable.txt, inserts.json, template.html（＋図解で使う画像）
  --skip-render: テロップ層の書き出しを飛ばし、final_1x.mov から倍速だけやり直す

手順
  1. raw_b.mov  : 拡大（ZOOM）→ イメージ動画（BROLL・縦長だけ・黒フィルター60%）を重ねる
  2. base.mov   : 通常モード（方眼背景＋角丸の動画カード）と、解説モード（上に図解・下に動画の窓）を enable.txt で切り替える
  3. final_1x.mov: scripts/build.sh でテロップ層（template.html）を4並列で書き出して重ねる（60秒あたり10〜15分）
  4. 出力.mp4   : 全体を同じ倍速に（声の高さは保つ）。本人の決定は 1.08倍
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.dirname(os.path.dirname(HERE))
A = SK + '/assets/talking'
W, OUT = sys.argv[1], sys.argv[2]
args = [a for a in sys.argv[3:] if not a.startswith('--')]
SPEED = float(args[0]) if args else 1.08
SKIP = '--skip-render' in sys.argv

def ff(*a):
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', *a], check=True)

if not SKIP:
    ins = json.load(open(W + '/inserts.json'))
    inputs = ['-i', W + '/raw.mov']; fc = []; cur = '0:v'
    for k, z in enumerate(ins['zoom']):
        s = z['scale']
        fc.append(f"[{cur}]split[zr{k}][zs{k}];[zs{k}]crop=iw/{s}:ih/{s}:(iw-ow)/2:(ih-oh)*0.3,scale=1080:1920,setsar=1[zz{k}];"
                  f"[zr{k}][zz{k}]overlay=enable='between(t,{z['start']},{z['end']})'[zo{k}]")
        cur = f'zo{k}'
    br = ins['broll']
    for k, b in enumerate(br):
        n = k + 1
        clip = b['clip'] if os.path.isabs(b['clip']) else os.path.join(W, b['clip'])
        inputs += ['-ss', str(b['ss']), '-i', clip]
        d = b['end'] - b['start']
        if any(abs(o['start'] - b['end']) < 0.02 for o in br): d += 0.05  # 次のイメージ動画と1コマ重ねて、元の映像がチラッと見えるのを防ぐ
        dk = 'eq=saturation=0.65,colorlevels=romax=0.5:gomax=0.5:bomax=0.56,vignette=PI/4'
        fc.append(f"[{n}:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p,split[bo{n}][bk{n}];"
                  f"[bk{n}]{dk}[bd{n}];[bo{n}][bd{n}]blend=all_mode=normal:all_opacity={b['dark']},"
                  f"tpad=stop_mode=clone:stop_duration=3,trim=duration={d:.3f},setpts=PTS-STARTPTS+{b['start']}/TB[bx{n}];"
                  f"[{cur}][bx{n}]overlay=eof_action=pass[bv{n}]")
        cur = f'bv{n}'
    fc.append(f'[{cur}]format=yuv420p[v]')
    ff(*inputs, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '0:a',
       '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-threads', '3', '-c:a', 'pcm_s16le', W + '/raw_b.mov')

    E = open(W + '/enable.txt').read().strip()
    ff('-i', W + '/raw_b.mov', '-loop', '1', '-framerate', '30', '-i', A + '/over_n.png', '-loop', '1', '-framerate', '30', '-i', A + '/over_e.png',
       '-filter_complex',
       "[0:v]split[a][b];[a]scale=960:1707,pad=1080:1920:60:90[pn];[pn][1:v]overlay=shortest=1[N];"
       "[b]scale=900:1600,crop=900:960:0:320,pad=1080:1920:90:960[pe];[pe][2:v]overlay=shortest=1[E];"
       f"[N][E]overlay=enable='{E}',format=yuv420p[v]",
       '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-threads', '3', '-c:a', 'pcm_s16le', W + '/base.mov')

    subprocess.run(['rm', '-rf', W + '/frames'])
    subprocess.run(['bash', SK + '/scripts/build.sh', W + '/base.mov', W, W + '/final_1x.mov'], check=True)
    subprocess.run(['rm', '-rf', W + '/frames'])

ff('-i', W + '/final_1x.mov', '-filter_complex', f'[0:v]setpts=PTS/{SPEED},fps=30,format=yuv420p[v];[0:a]atempo={SPEED}[a]',
   '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-threads', '3',
   '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT)
d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT], capture_output=True, text=True).stdout.strip()
print('完成:', OUT, d, '秒')

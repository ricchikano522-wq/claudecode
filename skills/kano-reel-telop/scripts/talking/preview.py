#!/usr/bin/env python3
"""書き出す前に、指定した秒の完成イメージを静止画で確かめる（数秒で終わる）。

使い方: python3 preview.py <作業フォルダ> <出力秒をカンマ区切り 例 1.5,12,42.3> [縮小幅=540] [--ui]
  --ui : インスタのリール画面のボタン・名前・キャプションの位置（だいたい）を赤で重ねる。字幕がかぶらないか確かめる
  raw_b.mov があればそれを、なければ raw.mov を下地にする（イメージ動画の確認は compose 後に）
出力: <作業フォルダ>/preview/p_<秒>.png と、横に並べた preview/all.png
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SK = os.path.dirname(os.path.dirname(HERE)); A = SK + '/assets/talking'
args = [a for a in sys.argv[1:] if not a.startswith('--')]
W, TS = args[0], args[1]; SW = args[2] if len(args) > 2 else '540'
P = W + '/preview'; os.makedirs(P, exist_ok=True)
src = W + '/raw_b.mov' if os.path.exists(W + '/raw_b.mov') else W + '/raw.mov'
subprocess.run(['node', SK + '/scripts/render_overlay.js', W + '/template.html', P, '0', '0', TS], check=True, capture_output=True)
E = open(W + '/enable.txt').read().strip()
outs = []
for t in TS.split(','):
    on = eval(E.replace('between', 'bt').replace('+', ' or '), {'bt': lambda x, a, b: a <= x <= b, 't': float(t)})
    lay = ("[0:v]scale=900:1600,crop=900:960:0:320,pad=1080:1920:90:960[p];[p][1:v]overlay" if on else
           "[0:v]scale=960:1707,pad=1080:1920:60:90[p];[p][1:v]overlay")
    o = f'{P}/p_{t}.png'
    ui = ['-i', A + '/reels_ui.png'] if '--ui' in sys.argv else []
    tail = '[r];[r][3:v]overlay' if ui else ''
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', t, '-i', src, '-i', A + ('/over_e.png' if on else '/over_n.png'),
                    '-i', f'{P}/check_{t}.png', *ui, '-frames:v', '1', '-filter_complex', f'{lay}[q];[q][2:v]overlay{tail},scale={SW}:-2', o], check=True)
    outs.append(o)
if len(outs) > 1:
    args = sum([['-i', o] for o in outs], [])
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', *args, '-filter_complex', f'hstack={len(outs)}', P + '/all.png'], check=True)
print('\n'.join(outs))

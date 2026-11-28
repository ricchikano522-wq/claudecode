#!/usr/bin/env python3
"""story.py（元動画の秒で書いた字幕・図解・イメージ動画）を、カット後の秒に直して data.js などを作る。

使い方: python3 timeline.py <story.py> <作業フォルダ>
  作業フォルダには cut.py が作った segs.json / act.json が必要。
出力: data.js（template.html が読む）, enable.txt（解説モードの時間帯・ffmpeg の式）, inserts.json（イメージ動画・拡大の出力秒）

story.py に書くもの（例: examples/talking_shusei/story.py）
  CAPS  = [(元の秒, 'j' or 's', ...), ...]
          'j' 通常モードの字幕 : (秒, 'j', 前の小さい文字, 大きい文字, 後の小さい文字, トーン)
               トーン: n=白 / w=暖色(プラス) / c=寒色(マイナス) / y=黄 / p=ピンク。縦書きは 'c vt' のように vt を足す
          's' 解説モードの字幕 : (秒, 's', 文（<br>で改行・<em>で強調）, '' or 'c')
          字幕は次の字幕が出るまで出し続ける
  def CARDS(t, nextj, lab, DUR): [[開始, 終了, 中身HTML], ...] を返す
          t(秒)    : 元の秒 → 出力の秒（字幕と同じ遅れ LAG 込み）
          nextj(秒): その後で最初に通常モードの字幕が出る秒（図解はそこで消す＝顔に小さい字幕が残らない）
          lab(文字): 「—— ✦ POINT 01 ✦ ——」のラベル
  BROLL = [{'clip': 動画のパス, 'from': 元の秒, 'to': 元の秒, 'ss': 素材の開始秒}, ...]
          from/to は「その字幕が出る元の秒」をそのまま書く（字幕の切り替わりとぴったり合う）
  ZOOM  = [{'from': 元の秒, 'to': 元の秒, 'scale': 1.15}]
  LAG   = 0.1（字幕を声より少し遅らせる。早いと言われたら増やす）
"""
import json, sys, runpy

story = runpy.run_path(sys.argv[1]); W = sys.argv[2]
segs = json.load(open(W + '/segs.json')); act = json.load(open(W + '/act.json'))
ns = [0]
for d in act: ns.append(ns[-1] + d)
DUR = round(ns[-1], 3); LAG = story.get('LAG', 0.1)

def o(s):
    for j, (a, b) in enumerate(segs):
        if a - 1e-3 <= s <= b + 1e-3: return round(ns[j] + (s - a), 3)
        if s < a: return round(ns[j], 3)
    return DUR

C = story['CAPS']
st = [min(DUR, o(c[0]) + LAG) for c in C]; st[0] = 0.05
jc, sc = [], []
for i, c in enumerate(C):
    e = st[i + 1] if i + 1 < len(C) else DUR
    if c[1] == 'j': jc.append([st[i], e, c[2], c[3], c[4], c[5]])
    else: sc.append([st[i], e, c[2], c[3] if len(c) > 3 else ''])
t = lambda s: round(min(DUR, o(s) + LAG), 3)
nextj = lambda s: min([c[0] for c in jc if c[0] > o(s)] + [DUR])
lab = lambda n: f'<div class="lab">—— ✦ {n} ✦ ——</div>'
cards = story['CARDS'](t, nextj, lab, DUR) if 'CARDS' in story else []
open(W + '/data.js', 'w').write('window.DATA=' + json.dumps({'jcaps': jc, 'scaps': sc, 'cards': cards}, ensure_ascii=False) + ';\n')

mg = []
for a, b, _ in sorted(cards):
    if mg and a - mg[-1][1] < 0.3: mg[-1][1] = max(mg[-1][1], b)
    else: mg.append([a, b])
open(W + '/enable.txt', 'w').write('+'.join(f'between(t,{a},{b + 0.03})' for a, b in mg) or '0')

ins = {'broll': [], 'zoom': []}
for b in story.get('BROLL', []):
    ins['broll'].append({'clip': b['clip'], 'ss': b.get('ss', 0), 'start': t(b['from']), 'end': t(b['to']), 'dark': b.get('dark', 0.6)})
for z in story.get('ZOOM', []):
    ins['zoom'].append({'start': t(z['from']), 'end': t(z['to']), 'scale': z.get('scale', 1.15)})
json.dump(ins, open(W + '/inserts.json', 'w'), ensure_ascii=False, indent=1)

print('長さ', DUR, '秒 / 解説モード', mg)
for c in sc:
    if not any(a - 0.05 <= c[0] and c[1] <= b + 0.05 for a, b in mg): print('注意: 図解の外に解説字幕', c)
for c in jc:
    if any(a + 0.05 < c[0] < b - 0.05 for a, b in mg): print('注意: 図解の中に通常字幕', c)

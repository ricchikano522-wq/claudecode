#!/usr/bin/env python3
"""story.py（元動画の秒で書いた字幕・図解・イメージ動画）を、カット後の秒に直して data.js などを作る。

使い方: python3 timeline.py <story.py> <作業フォルダ>
  作業フォルダには cut.py が作った segs.json / act.json が必要。
出力: data.js（template.html が読む）, enable.txt（解説モードの時間帯・ffmpeg の式）, inserts.json（イメージ動画・拡大の出力秒）

story.py に書くもの（例: examples/talking_shusei/story.py）
  CAPS  = [(元の秒, 'j' or 's', ...), ...]
          'j' 通常モードの字幕 : (秒, 'j', 前の小さい文字, 大きい文字, 後の小さい文字, トーン[, 大きい文字だけ遅れて出す元の秒])
               トーンに box を足すと大きい文字が黄色の箱＋白文字になる（例 'y box'）
               トーン: n=白 / w=暖色(プラス) / c=寒色(マイナス) / y=黄 / p=ピンク。縦書きは 'c vt' のように vt を足す
               縦書きを右上に置く（顔にかからない）: 'n vt vtr bk'（bk＝枠なし・強調語だけ強調色の箱＋白文字。bx は行ごとに白い枠＝メロジョイ v3 で外すよう言われた。数字は自動で縦向き）
               小さい文字の中の強調語の箱: <span class='kb'>完璧に</span>（列を減らす。2列を基本に）
               中央上の深刻な一言（白い明朝）: 'n mid mc'
               項目の見出し（1つ目は〜）: 'n head'（動画全体に透けた濃いピンク＋中央に文字。前の文字を '01' にすると丸枠の番号）
          中央上に大きく（インパクトを出す一言）: 'c mid'（大きい文字は '案件は<br>来ません' のように2行に）
          's' 解説モードの字幕 : (秒, 's', 文（<br>で改行・<em>で強調）, '' or 'c')
          字幕は次の字幕が出るまで出し続ける
  def CARDS(t, nextj, lab, DUR): [[開始, 終了, 中身HTML], ...] を返す
          t(秒)    : 元の秒 → 出力の秒（字幕と同じ遅れ LAG 込み）
          nextj(秒): その後で最初に通常モードの字幕が出る秒（図解はそこで消す＝顔に小さい字幕が残らない）
          lab(文字): 「—— ✦ POINT 01 ✦ ——」のラベル
  BROLL = [{'clip': 動画のパス, 'from': 元の秒, 'to': 元の秒, 'ss': 素材の開始秒}, ...]
          from/to は「その字幕が出る元の秒」をそのまま書く（字幕の切り替わりとぴったり合う）
          'heavy': True でもっと暗く・色を抜く（マイナスを強調する場面。'dark': 1.0 と一緒に）
          'plain': True でその間だけ上の暗いグラデーションを消す（イラストなど明るい静止画の場面）
          冒頭から入れる時は 'from': None（字幕より先に1コマ目から出す。元の映像が一瞬映ると言われた）
  ZOOM  = [{'from': 元の秒, 'to': 元の秒, 'scale': 1.15, 'y': 0.3}]  y＝切り抜く高さ（0＝上・1＝下。手元の紙などは 0.8）・x＝横（0＝左）。顔を真ん中に大きく見せる時にも使う
  NOTES  = [(元の秒から or None, 元の秒まで, 'HTML', 左x, 上y)]  顔の横に重ねる一言（例：「在宅歴6年」の札＋本人を指す矢印。.ovnote .pill が札）。None＝1コマ目から
  IMAGES = [(元の秒から|None, 元の秒まで, '画像', x中心, y中心, 幅)]  ロゴなどを重ねる（例：顔の上にブランドのロゴ）。None は動画の最初から
  SPOTS = [(元の秒から, 元の秒まで, x, y, 半径)]  丸枠で物を見せ、ほかは淡いピンクで隠す（x,y,半径は通常モードの画面上の px）
  CAP_SCALE = 1.15  字幕（縦書き右上・解説字幕）を一回り大きく
  VT_SCALE = 1.35   縦書き右上だけさらに大きく（人物とテロップの間の余白を埋める）。小さい文字の長い文は '<br>' で2列に分ける（強調文字は1行のまま＝箱の中で2列にしない）
  VT_L_ADJ = -3     縦書き右上の強調文字だけ px で大きさを調整
  VT_MX = 1000      縦書き右上の1列の長さの上限 px（既定 740。長い列も文字を縮めず同じ大きさにしたい時）
  VT_L_MAX = 145    縦書き右上の強調文字の上限 px（3〜4字の短い言葉が大きくなりすぎない）
  ACCENT = '#E8336F'  その動画だけの強調色（強調語の箱・図解の強調）。商品のイメージカラーに合わせる時に
  BUBBLES = [(元の秒から, 元の秒まで, '文', x, y, 'l' or 'r'), ...]  吹き出し（相手の心の声など）。右下のリールのボタン（x 940〜・y 1000〜）を避ける
  LAG   = 0.1（字幕を声より少し遅らせる。早いと言われたら増やす）
  SFX_EXTRA = [(元の秒, '音の名前'), ...]  効果音を足す（名前は assets/talking/se.json）
  SFX_SKIP  = [元の秒, ...]                その秒（±0.3秒）に自動で付く効果音を外す
  SFX = False                              効果音を付けない
  SFX_GAIN = -5                            効果音全体の音量（dB）。既定 -5（ポートフォリオ v6「効果音を5ほど小さく」）
  SPEED_FROM = [(元の秒, 倍速), ...]       その秒から先の倍速を変える（例：特典案内だけ速く）。切れ目はカットの境目（無音）にそろう

効果音の自動ルール（sfx.json に書き出す。compose.py が声に重ねる）
  - 黄 y・ピンク p の決め言葉 → kiran（どこでも）
  - 通常字幕の大きいキーワード → pop。ただし最初の図解より前（冒頭のつかみ）は鳴らさない（うるさいと言われた）
  - 図解カードが出る → scene ／ 図解の項目が1行ずつ出る → pi
  - 特典画像（img.full）→ kiran ／ プロフィールの強調枠（.hl）→ pikon
  - 0.35秒以内に続く音は後ろを省く（鳴りすぎない）
"""
import os, json, sys, runpy, re

story = runpy.run_path(sys.argv[1]); W = sys.argv[2]
segs = json.load(open(W + '/segs.json')); act = json.load(open(W + '/act.json'))
ns = [0]
for d in act: ns.append(ns[-1] + d)
DUR = round(ns[-1], 3); LAG = story.get('LAG', 0.1)

def o(s):
    # 元の秒 → 出力の秒。話の順番を入れ替えた時（区間が時刻順でない時）も、その秒を含む区間を探す
    for j, (a, b) in enumerate(segs):
        if a - 1e-3 <= s <= b + 1e-3: return round(ns[j] + (s - a), 3)
    for j, (a, b) in enumerate(segs):  # 区間の頭の直前（無音を詰めた所）→ その区間の頭
        if a - 0.5 <= s < a: return round(ns[j], 3)
    # カットした所の秒 → 元の時刻ですぐ前にある区間の終わり（なければすぐ後ろの区間の頭）
    prv = [(b, j) for j, (a, b) in enumerate(segs) if b <= s]
    if prv:
        b, j = max(prv); return round(ns[j] + (segs[j][1] - segs[j][0]), 3)
    nxt = [(a, j) for j, (a, b) in enumerate(segs) if a > s]
    return round(ns[min(nxt)[1]], 3) if nxt else DUR

C = sorted(story['CAPS'], key=lambda c: (o(c[0]), c[0]))  # 出力の順に並べる（順番の入れ替えに対応）
C = [c for c in C if any(a - 0.6 <= c[0] <= b + 0.3 for a, b in segs)]  # カットした所の字幕は出さない（区間の頭の無音を詰めた分は残す。0.3では冒頭の字幕が消えた）
JLAG = story.get('JLAG', -0.08)  # 横書きの字幕は1文字ずつ弾んで出るので、声より0.08秒早く出し始める（AI v11「音声に対してテロップが少し遅い」で +0.1→-0.08）
st = [max(0.05, min(DUR, o(c[0]) + (JLAG if c[1] == 'j' else LAG))) for c in C]; st[0] = 0.05
# 1文字ずつ出す字幕を声に合わせる（AI v13「言い終える前にテロップが出終わる。言葉と同じタイミングで1文字ずつ」）
# 作業フォルダに words.json（audio.wav を asr.py にかけた結果・出力の秒）があれば、字幕の i 文字目を、声の i/n 番目の文字の秒に出す
ACH = []
if os.path.exists(W + '/words.json'):
    for sg in json.load(open(W + '/words.json')):
        for ws, we, wd in sg['w']:
            cs = [ch for ch in wd if ch.strip() and ch not in '、。，．,.!?！？「」']
            for k, ch in enumerate(cs): ACH.append(ws + (we - ws) * k / len(cs))
def chartimes(i):
    c = C[i]
    if not ACH or re.search(r'\b(head|vt|nopop)\b', c[5] or ''): return None
    n = len(re.sub(r'\s', '', re.sub(r'<[^>]+>', '', ''.join(x or '' for x in c[2:5]))))
    a = o(c[0]) - 0.12; b = o(C[i + 1][0]) - 0.12 if i + 1 < len(C) else DUR
    v = [x for x in ACH if a <= x < b]
    if n == 0 or len(v) < 2: return None
    out, prev = [], st[i]
    for k in range(n):
        x = max(prev, v[min(len(v) - 1, k * len(v) // n)] - 0.05); out.append(round(x, 3)); prev = x
    return out
jc, sc = [], []
for i, c in enumerate(C):
    e = st[i + 1] if i + 1 < len(C) else DUR
    if c[1] == 'j': jc.append([st[i], e, c[2], c[3], c[4], c[5], round(o(c[6]) + LAG, 3) if len(c) > 6 else None, chartimes(i)])
    else: sc.append([st[i], e, c[2], c[3] if len(c) > 3 else ''])
t = lambda s: round(min(DUR, o(s) + LAG), 3)
nextj = lambda s: min([c[0] for c in jc if c[0] > o(s)] + [DUR])
lab = lambda n: f'<div class="lab">—— ✦ {n} ✦ ——</div>'
cards = story['CARDS'](t, nextj, lab, DUR) if 'CARDS' in story else []
for c in cards:
    if c[1] - c[0] <= 0.1: print('注意: 長さのない図解カードを外しました（順番を入れ替えた時は終わりの秒を見直す）', round(c[0], 2), re.sub('<[^>]+>', '', c[2])[:30])
cards = [c for c in cards if c[1] - c[0] > 0.1]  # カットで長さがなくなったカードは出さない（1コマだけ解説画面になるのを防ぐ）
bubbles = [[t(b[0]), t(b[1]), b[2], b[3], b[4], b[5] if len(b) > 5 else 'l'] for b in story.get('BUBBLES', [])]
open(W + '/data.js', 'w').write('window.DATA=' + json.dumps({'jcaps': jc, 'scaps': sc, 'cards': cards, 'bubbles': bubbles, 'spots': [[t(a), t(b), x, y, r] for a, b, x, y, r in story.get('SPOTS', [])], 'images': [[t(a) if a is not None else 0, t(b), src, x, y, w] for a, b, src, x, y, w in story.get('IMAGES', [])], 'notes': [[t(a) if a is not None else 0, t(b), h, x, y] for a, b, h, x, y in story.get('NOTES', [])], 'accent': story.get('ACCENT'), 'anim': story.get('CAP_ANIM'), 'linegap': story.get('LINE_GAP'), 'capscale': story.get('CAP_SCALE'), 'vtscale': story.get('VT_SCALE'), 'vtladj': story.get('VT_L_ADJ', 0), 'vtlmax': story.get('VT_L_MAX'), 'vtmx': story.get('VT_MX')}, ensure_ascii=False) + ';\n')

mg = []
for a, b, _ in sorted(cards):
    if mg and a - mg[-1][1] < 0.3: mg[-1][1] = max(mg[-1][1], b)
    else: mg.append([a, b])
open(W + '/enable.txt', 'w').write('+'.join(f'between(t,{a},{b + 0.03})' for a, b in mg) or '0')

ins = {'broll': [], 'zoom': []}
# イメージ動画の切り替わりを字幕・図解の切り替わりにそろえる（AI v19「画面の切り替わり時に別の動画が一瞬出てくる」）
# 字幕は声より早め（JLAG）、イメージ動画は声の後（LAG）に合わせていたので、0.1〜0.2秒ずれて前の動画が2〜4コマ残っていた
EDGES = sorted(set([c[0] for c in jc] + [c[0] for c in cards] + [c[1] for c in cards]))
CSTART = set(c[0] for c in cards)  # 図解が出る所で終わるイメージ動画は2コマ長く残し、図解と一緒に始まるイメージ動画は2コマ遅らせる（境目で元の顔／イメージ動画が1コマ全画面に出た：お任せ v3・v7）
def snap(x):
    near = [e for e in EDGES if abs(e - x) <= 0.3]
    return min(near, key=lambda e: abs(e - x)) if near else x
for b in story.get('BROLL', []):
    ins['broll'].append({'clip': b['clip'], 'ss': b.get('ss', 0), 'start': 0 if b['from'] is None else snap(t(b['from'])) + (0.06 if snap(t(b['from'])) in CSTART else 0),  # None＝動画の1コマ目から（冒頭に元の映像が一瞬映らない）
                          'end': snap(t(b['to'])) + (0.06 if snap(t(b['to'])) in CSTART else 0), 'dark': b.get('dark', 0.6), 'heavy': b.get('heavy', False), 'plain': b.get('plain', False)})
for z in story.get('ZOOM', []):
    ins['zoom'].append({'start': t(z['from']), 'end': t(z['to']), 'scale': z.get('scale', 1.15), 'y': z.get('y', 0.3), 'x': z.get('x', 0.5)})
json.dump(ins, open(W + '/inserts.json', 'w'), ensure_ascii=False, indent=1)

import re
sfx = []
if story.get('SFX', True):
    # 本人の指示「うるさい。強調したい時と図解を出す時だけ」：
    #   冒頭（最初の図解より前）の通常字幕には鳴らさない。黄・ピンクの決め言葉（kiran）だけ鳴らす
    #   最初の図解から後は、区切りの字幕（2つ目は…など）にも pop を鳴らす
    first = min([c[0] for c in cards] + [DUR])
    for r in jc:
        a, big, tone = r[0], r[3], r[5]; at = r[6] if len(r) > 6 and r[6] is not None else a  # 大きい文字が遅れて出る時はその瞬間に鳴らす
        if not big: continue
        if tone.split()[0] in ('y', 'p'): sfx.append([at, 'kiran'])
        elif a >= first - 0.05: sfx.append([at, 'pop'])
    for a, b, html in cards:
        if 'img class="full"' in html: sfx.append([a, 'kiran']); continue
        sfx.append([a, 'scene'])
        for m in re.finditer(r'class="(row|note|prof|hl)"[^>]*data-t="([0-9.]+)"', html):
            k, tt = m.group(1), float(m.group(2))
            if k == 'hl': sfx.append([tt, 'pikon'])
            elif k != 'prof' and tt - a > 0.3: sfx.append([tt, 'pi'])
    skip = [o(s) + LAG for s in story.get('SFX_SKIP', [])]
    sfx = [e for e in sfx if not any(abs(e[0] - k) < 0.3 for k in skip)]
    sfx += [[t(s), n] for s, n in story.get('SFX_EXTRA', [])]
    sfx.sort(); out = []
    for e in sfx:
        if out and e[0] - out[-1][0] < 0.35: continue
        out.append([round(e[0], 3), e[1]])
    sfx = out
json.dump(sfx, open(W + '/sfx.json', 'w'), ensure_ascii=False)
open(W + '/sfx_gain.txt', 'w').write(str(story.get('SFX_GAIN', -5)))  # 効果音全体の音量（dB）
sp = []
for s0, v in story.get('SPEED_FROM', []):
    tt = o(s0)
    for j, (a, b) in enumerate(segs):  # 区間の頭（声の前の無音）で切り替える＝音が変にならない
        if a - 1e-3 <= s0 <= b + 1e-3: tt = round(ns[j], 3)
    sp.append([tt, v])
json.dump(sp, open(W + '/speed.json', 'w'))
if sp: print('倍速の切り替え', sp)
print('効果音', len(sfx), '個')
print('長さ', DUR, '秒 / 解説モード', mg)
for c in sc:
    if not any(a - 0.05 <= c[0] and c[1] <= b + 0.05 for a, b in mg): print('注意: 図解の外に解説字幕', c)
for c in jc:
    if any(a + 0.05 < c[0] < b - 0.05 for a, b in mg): print('注意: 図解の中に通常字幕', c)
# 図解カード同士が重なると、後ろのカードが切り替わりの瞬間に透けて二重に見える（本人に指摘された）
cs = sorted(cards)
for x, y in zip(cs, cs[1:]):
    if y[0] < x[1] - 0.05: print('エラー: 図解カードが重なっています', round(x[0], 2), '-', round(x[1], 2), 'と', round(y[0], 2), '-', round(y[1], 2), '→ 前のカードの終わりを次のカードの開始にする')

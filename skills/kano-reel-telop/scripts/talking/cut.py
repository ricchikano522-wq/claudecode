#!/usr/bin/env python3
"""顔出しの撮りっぱなし動画から、言い直し・無音を詰めた素材 raw.mov を作る。

使い方: python3 cut.py <cut.json> <作業フォルダ>

cut.json の例は examples/talking_shusei/cut.json。
  src      : 元動画（1080x1920・30fps 前提）
  ranges   : 使う区間 [[開始秒, 終了秒], ...]（元動画の秒）。言い直し・噛み・カット指示の部分はここから外す
             3つ目に [開始, 終了, "A"] / "B" / "AB" を書くと、その端は無音で詰めずに指定秒のまま使う（"L" を足すと区間内の間を緩めに残す）
             （語頭の小さい子音や、語の途中で切りたい時）
  tail_boost : 語尾だけ持ち上げる最大dB（例 8）。フレーズの終わり0.4秒で、直前の声より6dB以上小さい所だけ上げる（ツール v8）
  pause_after : 言い切りの間 [{"at": 元の秒, "sec": 0.15}]。次の言葉とくっついて切れて聞こえる所に、止めたコマ＋無音を挟む
  seg_fix  : 自動で切った後の細かい直し [{"seg": 直したい区間の開始秒(segs.json の値), "start"/"end": 新しい秒}]
             噛み（「しゃ写真」）や言葉の切れ端（「だからこそ」の「そ」）を音量の波形で探して切る時に使う

やっていること（本人の指摘から決まった値。references/feedback-log.md 参照）:
  - 16kHz の音量(dB)を 25ms ごとに測り、-50dB 未満を無音とみなす
  - 区間の頭と尻は、声の始まり/終わりから EDGE=0.08 秒の余白を残す（語尾が切れない）
  - 区間の中の 0.12 秒より長い無音（句読点の間）は、前後 PAD=0.012 秒ずつ残して詰める（≒ 0.025 秒の間になる）
  - 0.05〜0.12 秒の短い無音（小さい「っ」の詰まりなど）は前後 0.02 秒ずつ残す（≒ 0.04 秒。詰めすぎると「もっと」が「もと」になる）
  - 切れ目はすべて 1/30 秒（1コマ）にそろえる
  - 映像は「映像だけ」をコマ数ぴったりで書き出し、音声は PCM のままサンプル数ぴったりでつなぐ
    （AAC で区間ごとに書き出すと、つなぐたびに少しずつ口と声がずれる）
  - 各区間の音声の頭 12ms・尻 30ms に短いフェードをかけ、プツッという音を防ぐ
出力: segs.json（使った区間）, act.json（区間ごとの長さ）, parts/, audio.wav, raw.mov
"""
import json, os, subprocess, sys, wave
import numpy as np

TH, PAD, EDGE, MAXSIL, HOP, F = -50, 0.012, 0.08, 0.12, 0.025, 1 / 30  # 句読点の間は約0.025秒（「句読点の無音が目立つ」と5回言われて詰めた。ちいかわ v8 で 0.04→0.025）
LPAD = 0.2  # 3つ目に "L" を含む区間は句読点の間を最大約0.4秒まで残す（AI v7 で0.07→v8「まだ詰まっている」で0.2）
SPAD, SHORT = 0.02, 0.05  # 0.05〜0.12秒の短い無音（多くは小さい「っ」の詰まり）は約0.04秒までしか詰めない。0.025秒まで詰めると「もっと」が「もと」に聞こえた

cfg = json.load(open(sys.argv[1]))
EDGE = cfg.get('edge', EDGE)
TH2, MIN2 = cfg.get('th2'), cfg.get('min2', 0.2); PROTECT = cfg.get('protect', []); PRE2 = int(round(cfg.get('pre2', 0) / HOP))  # pre2：th2 で詰めた間の、次の声の直前に残す秒（ツール v5：語頭の無声の子音「つ・さ・と」が削れて「使う→買う」に聞こえた）  # protect：th2 で詰めない元動画の秒（小さい「っ」の前後。お任せ v5「って」「っていう」「決まって」の「っ」が消えた）  # 動画ごとに句読点の間をさらに詰める（お任せ v4「句読点の余白をもう少し詰めたい」）：部屋の雑音で -50dB に届かない間が残っていた。
# th2（例 -45）で MIN2 秒より長く静かな所だけを無音として足す。th 自体を -45 にすると「ほっと」の「っ」（0.125秒）まで句読点扱いで詰まった
W = sys.argv[2]
os.makedirs(W + '/parts', exist_ok=True)
base = os.path.dirname(os.path.abspath(sys.argv[1]))
src = cfg['src'] if os.path.isabs(cfg['src']) else os.path.join(base, cfg['src'])

def tail_boost(Y, bounds, sr, db_max):
    """語尾だけ持ち上げる（ツール v8「語尾の音量が小さく聞き取りにくい。語尾の音量のみ上げて」）
    フレーズの終わり（区間のつなぎ目・80ms以上の無音の手前）から0.4秒以内で、直前1.5秒の声の大きさ（中央値）より
    6dB以上小さい所を、差の分だけ（最大 db_max）上げる。無音（-50dB未満）は上げない。50msでなめらかにつなぐ"""
    hop = sr // 100; m = Y.mean(axis=1) / 32768; nf = len(m) // hop
    lv = np.array([20 * np.log10(np.sqrt(np.mean(m[i * hop:(i + 1) * hop] ** 2)) + 1e-9) for i in range(nf)])
    voiced = lv > -50; ends = set(min(nf, b // hop) for b in bounds)
    i = 0
    while i < nf:  # 無音が8フレーム（80ms）以上続く手前もフレーズの終わり
        if not voiced[i]:
            e = i
            while e < nf and not voiced[e]: e += 1
            if e - i >= 8: ends.add(i)
            i = e
        else: i += 1
    g = np.zeros(nf)
    for e in ends:
        s0 = max(0, e - 40); ref_v = lv[max(0, e - 150):e][voiced[max(0, e - 150):e]]
        if len(ref_v) < 20: continue
        ref = np.median(ref_v)
        for k in range(s0, e):
            if voiced[k] and lv[k] < ref - 6: g[k] = max(g[k], min(db_max, ref - 6 - lv[k] + 3))
    g = np.convolve(g, np.ones(5) / 5, mode='same')
    gl = np.interp(np.arange(len(Y)), np.arange(nf) * hop + hop / 2, 10 ** (g / 20))
    return np.clip(Y * gl[:, None], -32767, 32767)

def sh(*a):
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', *a], check=True)

# 解析用 16kHz モノラルと、書き出し用の元の音声
if not os.path.exists(W + '/a16.wav'):
    sh('-i', src, '-vn', '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', W + '/a16.wav')
if not os.path.exists(W + '/src.wav'):
    sh('-i', src, '-vn', '-ac', '2', '-ar', '48000', '-c:a', 'pcm_s16le', W + '/src.wav')

w = wave.open(W + '/a16.wav')
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
n = int(len(x) // (16000 * HOP)); k = int(16000 * HOP)
db = np.array([20 * np.log10(np.sqrt(np.mean(x[i * k:(i + 1) * k] ** 2)) + 1e-9) for i in range(n)])

segs = []
for r in cfg['ranges']:
    a, b = r[0], r[1]; fix = r[2] if len(r) > 2 else ''
    v = db[int(round(a / HOP)):int(round(b / HOP))]; loud = np.where(v >= TH)[0]
    if len(loud) == 0: continue
    a2 = a if 'A' in fix else a + max(0, loud[0] * HOP - EDGE)
    b2 = b if 'B' in fix else min(b, a + (loud[-1] + 1) * HOP + EDGE)
    q = db[int(round(a2 / HOP)):int(round(b2 / HOP))] < TH; cur = a2; j = 0
    if TH2 is not None:
        q2 = db[int(round(a2 / HOP)):int(round(b2 / HOP))] < TH2; i = 0
        while i < len(q2):
            if q2[i]:
                e = i
                while e < len(q2) and q2[e]: e += 1
                if (e - i) * HOP > MIN2 and not any(pa + 0.15 < a2 + e * HOP and a2 + i * HOP < pb - 0.1 for pa, pb in PROTECT): q[i:max(i, e - (PRE2 if e < len(q2) else 0))] = True  # 声の端まで無音とみなす（端を0.025〜0.05秒残すと詰める効果がほぼ消えた。「進めて」が「詰めて」に聞こえるのは v3 から同じで、詰めたせいではない）
                i = e
            else: i += 1
    while j < len(q):
        if q[j]:
            e = j
            while e < len(q) and q[e]: e += 1
            s0, e0 = a2 + j * HOP, a2 + e * HOP
            pad = min(LPAD, (e0 - s0) / 2) if 'L' in fix and e0 - s0 > MAXSIL else PAD if e0 - s0 > MAXSIL else SPAD if e0 - s0 > SHORT else None
            if e0 - s0 <= 0.35 and any(pa + 0.15 < e0 and s0 < pb - 0.1 for pa, pb in PROTECT): pad = None  # 0.35秒より長い無音は「っ」の詰まりではないので protect でも詰める（リピート v3：文頭「実は」の窓が前の3.5秒の無音にかかり残った）  # 窓の前後の余白（-0.15/+0.1）は除いて語の中だけ見る（YESマン v4：文頭の「実は」「もっと」の窓が前の無音にかかり、文の間が切れずに残った）  # protect の中は th でも詰めない（YESマン v3「にとって」の「っ」の詰まりが -50dB 未満で詰められ「とて」になった）
            if 'N' in fix: pad = None  # 3つ目に "N"：区間の中は詰めない（ツール v6「覚えるべき機能も」「得意を伸ばして」が細かく切れて聞こえた）
            if pad is not None and j > 0 and e < len(q):
                segs.append([cur, s0 + pad]); cur = e0 - pad
            elif pad is not None and j == 0 and e < len(q) and 'A' not in fix:
                cur = e0 - pad  # 区間の頭が th2 で無音になった時も詰める（ツール v9「伸ばしていくことです」の後の0.45秒の無音が残っていた）
            j = e
        else:
            j += 1
    segs.append([cur, b2])

segs = [[round(a / F) * F, round(b / F) * F] for a, b in segs if round(b / F) > round(a / F)]
for fx in cfg.get('seg_fix', []):
    for sg in segs:
        if abs(sg[0] - fx['seg']) < 0.02:
            if 'start' in fx: sg[0] = round(fx['start'] / F) * F
            if 'end' in fx: sg[1] = round(fx['end'] / F) * F
# 言い切りの間：{"at": 元の秒, "sec": 長さ} の所で区間を分け、最後のコマを止めた無音を挟む
#（次の言葉とくっついて「切れて聞こえる」所に使う。本人の指摘「応募しなくても…の直後が切れている」）
PAUSE = {}
for pz in cfg.get('pause_after', []):
    at = round(pz['at'] / F) * F
    for k, sg in enumerate(segs):
        if sg[0] < at < sg[1]:
            segs[k:k + 1] = [[sg[0], at], [at, at], [at, sg[1]]]; PAUSE[len([x for x in segs[:k + 1]])] = pz['sec']; break
json.dump(segs, open(W + '/segs.json', 'w'))

w = wave.open(W + '/src.wav'); sr = w.getframerate()
A = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32)
L, aud = [], []
NF = []
for i, (a, b) in enumerate(segs):
    o = f'{W}/parts/v{i:03d}.mp4'
    if i in PAUSE:  # 止めたコマ＋無音
        nf = round(PAUSE[i] * 30); NF.append(nf)
        sh('-ss', f'{max(0, a - 1 / 30):.4f}', '-i', src, '-an', '-frames:v', '1', '-vf', 'fps=30,scale=1080:1920', W + '/parts/still.png')
        sh('-loop', '1', '-framerate', '30', '-i', W + '/parts/still.png', '-frames:v', str(nf), '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', o)
        L.append(f"file '{o}'"); aud.append(np.zeros((round(nf / 30 * sr), 2), np.float32)); continue
    nf = round((b - a) * 30); NF.append(nf)
    sh('-ss', f'{a:.4f}', '-i', src, '-an', '-frames:v', str(nf), '-vf', 'fps=30,scale=1080:1920',
       '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-threads', '2', o)
    L.append(f"file '{o}'")
    s0 = round(a * sr); ns = round(nf / 30 * sr); seg = A[s0:s0 + ns].copy()
    f1, f2 = int(0.012 * sr), int(0.03 * sr)
    seg[:f1] *= np.linspace(0, 1, f1)[:, None]; seg[-f2:] *= np.linspace(1, 0, f2)[:, None]; aud.append(seg)
open(W + '/parts/list.txt', 'w').write('\n'.join(L))
Y = np.concatenate(aud)
if cfg.get('tail_boost'):
    bounds = np.cumsum([len(x) for x in aud])[:-1]
    Y = tail_boost(Y, bounds, sr, cfg['tail_boost'])
out = wave.open(W + '/audio.wav', 'wb'); out.setnchannels(2); out.setsampwidth(2); out.setframerate(sr)
out.writeframes(Y.astype(np.int16).tobytes()); out.close()
json.dump([n / 30 for n in NF], open(W + '/act.json', 'w'))
sh('-f', 'concat', '-safe', '0', '-i', W + '/parts/list.txt', '-i', W + '/audio.wav',
   '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'pcm_s16le', W + '/raw.mov')
print('区間', len(segs), '長さ', round(sum(NF) / 30, 2), '秒 →', W + '/raw.mov')

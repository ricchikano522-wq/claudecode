# 「圧倒的に成長する人の5つの共通点」（元動画 g.mp4 の秒）。動画では3つまで・残り2つはキャプション。特典案内なし → リール版のみ
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
CAPS = [
(3.45,'j',f"スキルも学んだ<br>{K('高額スクール')}にも入った","","","n vt vtr"),
(5.97,'j',f"それでも<br><span class='kb' style='background:#7E5BA6'>案件が受注できない</span>","","","n vt vtr"),
(8.11,'j',"実はこれ<br>デザイナーになってから","","","n vt vtr"),
(9.85,'j',f"<span class='kb' style='padding:14px 2px 21px'>８割</span>の人が<br>抱える課題なんです","","","n vt vtr"),
(17.14,'j',"その中で<br>気づいた","","","n vt vtr"),
(18.19,'j',f"{K('圧倒的に成長する人')}の<br>5つの共通点","","","n vt vtr"),
(28.14,'j',"01","インプットと<br>アウトプットをセットで","","n head"),
(33.54,'s',"知識を<em>吸収する</em>ことも大事です",""),
(35.86,'s',"でも成果を出す人は",""),
(36.86,'s',"<em>アウトプット6割</em>・<em>インプット4割</em>で<br>進めてます",""),
(39.88,'s',"多くの方は動画を見たり<br>課題を終えたりしたところで",""),
(42.80,'s',"<em>満足</em>してしまいますよね",""),
(44.66,'s',"成果を出す人はそこから<em>もう一歩</em><br>次のステップに進んでます",""),
(48.54,'j',"02","問題を解決する力を<br>身につける","","n head"),
(55.92,'s',"スクールで学べば<br>講師の方に<em>質問</em>することもできますよね",""),
(59.52,'s',"例えば<em>技術的な問題</em>なら<br>質問するのがいちばん手っ取り早いです",""),
(69.94,'s',"でも<em>SNSの発信</em>のように<br>人によって答えが違うものは",""),
(76.49,'s',"まず<em>自分で方向性を考えて</em>から質問する",""),
(79.37,'s',"これを身につけると",""),
(81.46,'s',"もらえる<em>フィードバック</em>も<br>的確になっていきます",""),
(85.35,'j',"03","主体性を持つ","","n head"),
(87.15,'s',"例えば<em>案件で失敗</em>してしまった時",""),
(89.37,'s',"多くの方は<em>ミスそのもの</em>ばかりに<br>目を向けてしまいます",""),
(92.29,'s',"でも成長する人は<br><em>なぜこの問題が起きたのか</em>に注目",""),
(96.69,'s',"クライアントのせいにするのではなく",""),
(98.83,'s',"次は<em>どう防ぐか</em>まで具体的に考える",""),
(101.63,'s',"主体性がある人ほど<br>自分で解決しようとするので",""),
(105.13,'s',"<em>どんな壁にも立ち向かえる力</em>が<br>身についていくんです",""),
(108.55,'s',"ただ<em>何でも自分で</em><br>解決しようとしなくて大丈夫です",""),
(112.15,'s',"経験がある方に聞いた方が<br>早いこともあるので",""),
(115.19,'s',"<em>頼るべきところはちゃんと頼る</em>ことも<br>大事なんです",""),
(118.25,'j',f"残りの2つは<br>{K('キャプション')}にまとめてます","","","n vt vtr"),
]
_col = 'flex:1;background:#fff;border:3px solid {c};border-radius:22px;padding:0 0 20px;text-align:center;overflow:hidden'
_pill = 'background:{c};color:#fff;font-size:30px;font-weight:800;letter-spacing:.08em;padding:8px 0 10px'
def _side(tm, c, label, body, sub):
    return (f'<div data-t="{tm}" style="{_col.format(c=c)}"><div style="{_pill.format(c=c)}">{label}</div>'
            f'<div style="font-size:40px;font-weight:800;line-height:1.4;margin-top:16px;padding:0 10px">{body}</div>'
            f'<div style="font-size:28px;font-weight:700;color:#9A8A7A;margin-top:8px">{sub}</div></div>')
_ar = '<div data-t="{}" style="align-self:center;font-size:44px;color:#BA685C;flex:none">▶</div>'
# 円グラフ（アウトプット6割・インプット4割を比べる）。r=15.915 で円周≒100 → dasharray がそのまま％
_LEG = '<div style="display:flex;align-items:center;gap:14px;font-size:36px;font-weight:800;margin:4px 0"><span style="width:34px;height:34px;border-radius:8px;background:{c}"></span>{t}<span style="font-size:54px;color:{c};margin-left:10px">{n}<span style="font-size:34px">割</span></span></div>'
_BAR = ('<div style="display:flex;align-items:center;justify-content:center;gap:40px;margin:-6px 0 -4px">'
        '<svg viewBox="0 0 42 42" width="190" height="190" style="transform:rotate(-90deg)">'
        '<circle cx="21" cy="21" r="15.915" fill="none" stroke="#9AA8B4" stroke-width="10"/>'
        '<circle cx="21" cy="21" r="15.915" fill="none" stroke="var(--rose)" stroke-width="10" stroke-dasharray="60 40"/></svg>'
        '<div>' + _LEG.format(c='var(--rose)', t='アウトプット', n='6') + _LEG.format(c='#9AA8B4', t='インプット', n='4') + '</div></div>')
def CARDS(t, nextj, lab, DUR):
    return [
    # 01 インプットとアウトプットをセットで
    [t(33.54), nextj(33.54), lab('POINT 01') + '<div class="hd"><em>アウトプット</em>を多めに</div>'
     + f'<div data-t="{t(36.86)}">{_BAR}</div>'
     + f'<div class="row" data-t="{t(39.88)}"><div class="mk c">×</div><div class="tag">動画・課題が終わって <span class="k">満足</span></div></div>'
     + f'<div class="row" data-t="{t(44.66)}"><div class="mk">○</div><div class="tag">そこから <span class="k">もう一歩</span> 次のステップへ</div></div>'],
    # 02 問題を解決する力（質問の仕方）
    [t(55.92), nextj(55.92), lab('POINT 02') + '<div class="hd"><em>質問の仕方</em>を変える</div>'
     + '<div style="display:flex;gap:16px">'
     + _side(t(59.52), '#9AA8B4', '技術的な問題', 'すぐ質問', 'いちばん早い')
     + _side(t(69.94), '#BA685C', 'SNSの発信など', '自分で考えて<br>から質問', '人によって答えが違う')
     + '</div>'
     + f'<div class="note" data-t="{t(81.46)}">→ フィードバックが <span class="k">的確に</span></div>'],
    # 03 主体性を持つ
    [t(87.15), nextj(87.15), lab('POINT 03') + '<div class="hd"><em>主体性</em>を持つ</div>'
     + '<div style="display:flex;gap:16px">'
     + _side(t(89.37), '#9AA8B4', '多くの方', 'ミス<br>そのもの', 'に目を向ける')
     + _ar.format(t(92.2))
     + _side(t(92.29), '#BA685C', '成長する人', 'なぜ<br>起きたのか', 'に目を向ける')
     + '</div>'
     + f'<div class="row" data-t="{t(98.83)}"><div class="mk">○</div><div class="tag">次は <span class="k">どう防ぐか</span> まで考える</div></div>'
     + f'<div class="note" data-t="{t(115.19)}">頼るべきところは <span class="k">ちゃんと頼る</span></div>'],
    ]
_PILL = '<div class="pill" style="background:#CF6A8A;font-size:58px;padding:8px 30px 12px;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(120,20,60,.25)">在宅歴6年</div>'
NOTES = []   # v3：「在宅歴6年」は消す   # 権威づけ：冒頭だけ胸元に「在宅歴6年」（ツール・副業と同じ。控えめに）
BROLL = [
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 5.97, 'to': 8.11, 'dark': 0.45},     # それでも案件が受注できない → 悩む
    {'clip': B + '/1YxKpli69wrJ437uYjTA8Vc9cJ-X-zfMz.MOV', 'ss': 0, 'from': 8.11, 'to': 9.85},                   # v9 実はこれデザイナーになってから → キッチンで飲み物を用意（後ろ姿。PC作業は他のリールで使いすぎ）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 10.4, 'from': 9.85, 'to': 17.14, 'dark': 0.45},  # v10 8割の人が抱える課題なんです → 額に手を当てて悩む（同じ素材の後半）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 3.5, 'from': 33.54, 'to': 35.86, 'dark': 0.3},  # v11 知識を吸収する → メガネでノートに書き込む（本を読む素材は漫画に見えるので使わない）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 39.88, 'to': 42.80, 'dark': 0.3},    # v11 動画を見たり課題を終えたり → PCで作業（窓の中）
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 44.66, 'to': 48.54, 'dark': 0.3},    # v6 もう一歩次のステップへ → 遠くを見つめる（窓の中）
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0, 'from': 55.92, 'to': 59.52, 'dark': 0.3},    # v6 講師に質問できる → ソファでPC（窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 0, 'from': 69.94, 'to': 76.49, 'dark': 0.3},    # v6 SNSの発信は人によって答えが違う → ノートに書く（窓の中）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 3.0, 'from': 76.49, 'to': 79.37, 'dark': 0.3},    # 自分で方向性を考えてから → PC作業（窓の中）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 5.0, 'from': 87.15, 'to': 92.29, 'dark': 0.3},  # 案件で失敗・ミスばかりに目を向ける → 悩む（窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 6.0, 'from': 98.83, 'to': 101.63, 'dark': 0.3}, # v6 次はどう防ぐか考える → ノートに書く（窓の中）
    {'clip': B + '/1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS.MOV', 'ss': 0, 'from': 112.15, 'to': 115.19, 'dark': 0.3},  # v6 経験がある方に聞いた方が早い → ソファでひと息（窓の中）
]
BUBBLES = []
SFX_SKIP = []
SFX_EXTRA = []
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

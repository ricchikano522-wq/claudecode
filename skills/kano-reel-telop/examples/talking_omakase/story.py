# 「「お任せします」と言われたら聞く3つ」（元動画 o.mp4 の秒）。特典案内なし → リール版のみ
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
CAPS = [
(0.21,'j',f"クライアントから<br>{K('お任せします')}って言われて","","","n vt vtr"),
(3.13,'j',"ほっと<br>してませんか？","","","n vt vtr"),
(4.83,'j',f"実はその一言が<br>{K('修正が増える')}きっかけに","","","n vt vtr"),
(9.85,'j',f"お任せしますは<br>{K('安心')}してくれている言葉","","","n vt vtr"),
(13.43,'j',f"でも頭の中には<br>{K('イメージ')}があるんです","","","n vt vtr"),
(28.05,'s',"「<em>お任せします</em>」という時には",""),
(29.78,'s',"だいたい<em>イメージは頭の中にある</em>けど",""),
(32.56,'s',"<em>うまく伝えられない</em>から<br>とりあえず任せてみるパターンや",""),
(37.94,'s',"作ったものを元に<em>修正していけばいい</em><br>という考えの方が多いので",""),
(52.85,'j',f"このまま作り続けると<br>{K('修正地獄')}になりかねない","","","c vt vtr"),
(63.00,'j',f"もし私が<br>{K('お任せします')}と言われたら","","","n vt vtr"),
(64.94,'j',f"この{K('3つ')}だけは<br>必ず確認します","","","n vt vtr"),
(67.04,'j',"01","誰に届けたいか","","n head"),
(69.42,'s',"届ける<em>相手</em>が決まると",""),
(71.12,'s',"<em>色やフォント</em>の方向性が<br>自然に決まっていきます",""),
(74.16,'j',"02","見た人にどうしてほしいか","","n head"),
(77.08,'s',"<em>予約</em>してほしいのか<br><em>お問い合わせ</em>してほしいのか",""),
(79.92,'s',"<em>ゴール</em>が分かると<br>デザインの<em>優先順位</em>がはっきりします",""),
(84.74,'j',"03","好きな雰囲気と苦手な雰囲気","","n head"),
(88.08,'s',"参考になる<em>サイトや画像</em>を<br>2〜3個もらうだけで",""),
(90.64,'s',"<em>イメージのズレ</em>がグッと減ります",""),
(92.30,'s',"打ち合わせ中に<em>Pinterest</em>を見せながら",""),
(94.78,'s',"「こんなデザインどうですか？」と<br><em>イメージを共有</em>するのもありです",""),
(101.55,'j',f"お任せしますと<br>言われた時にも","","","n vt vtr"),
(103.28,'j',f"勝手に進めずに<br>{K('必ずヒアリング')}を","","","n vt vtr"),
(106.08,'j',f"行った上で<br>{K('進めて')}みてください","","","n vt vtr"),
]
_col = 'flex:1;background:#fff;border:3px solid {c};border-radius:22px;padding:0 0 22px;text-align:center;overflow:hidden'
_pill = 'background:{c};color:#fff;font-size:30px;font-weight:800;letter-spacing:.08em;padding:8px 0 10px'
def _side(tm, c, label, body, sub=''):
    s = f'<div style="font-size:30px;font-weight:700;color:#9A8A7A;margin-top:8px">{sub}</div>' if sub else ''
    return (f'<div data-t="{tm}" style="{_col.format(c=c)}"><div style="{_pill.format(c=c)}">{label}</div>'
            f'<div style="font-size:42px;font-weight:800;line-height:1.4;margin-top:16px;padding:0 10px">{body}</div>{s}</div>')
_ar = '<div data-t="{}" style="align-self:center;font-size:44px;color:#BA685C;flex:none">▶</div>'
def CARDS(t, nextj, lab, DUR):
    return [
    # 「お任せします」の本音
    [t(28.05), nextj(28.05), lab('HONNE') + '<div class="hd">「<em>お任せします</em>」の本音</div>'
     + f'<div class="row" data-t="{t(29.78)}"><div class="mk">1</div><div class="tag">イメージは <span class="k">頭の中にある</span></div></div>'
     + f'<div class="row" data-t="{t(32.56)}"><div class="mk">2</div><div class="tag"><span class="k">うまく伝えられない</span> から任せる</div></div>'
     + f'<div class="row" data-t="{t(37.94)}"><div class="mk">3</div><div class="tag">作ったものを元に <span class="k">修正すればいい</span></div></div>'],
    # 01 誰に届けたいか
    [t(69.42), nextj(69.42), lab('POINT 01') + '<div class="hd"><em>誰に</em>届けたいか</div>'
     + '<div style="display:flex;gap:16px">'
     + _side(t(69.42), '#9AA8B4', 'まず決める', '<span class="k">届ける相手</span>')
     + _ar.format(t(71.12))
     + _side(t(71.12), '#BA685C', '自然に決まる', '<span class="k">色</span>・<span class="k">フォント</span>の<br>方向性')
     + '</div>'],
    # 02 見た人にどうしてほしいか
    [t(77.08), nextj(77.08), lab('POINT 02') + '<div class="hd">見た人に<em>どうしてほしいか</em></div>'
     + f'<div class="row" data-t="{t(77.08)}"><div class="mk">○</div><div class="tag"><span class="k">予約</span> してほしい？</div></div>'
     + f'<div class="row" data-t="{t(78.58)}"><div class="mk">○</div><div class="tag"><span class="k">お問い合わせ</span> してほしい？</div></div>'
     + f'<div class="note" data-t="{t(79.92)}">→ ゴールが分かると <span class="k">優先順位</span> がはっきり</div>'],
    # 03 好きな雰囲気と苦手な雰囲気
    [t(88.08), nextj(88.08), lab('POINT 03') + '<div class="hd"><em>好き</em>と<em>苦手</em>の雰囲気</div>'
     + f'<div class="row" data-t="{t(88.08)}"><div class="mk">○</div><div class="tag">参考の <span class="k">サイトや画像</span> を2〜3個</div></div>'
     + f'<div class="row" data-t="{t(92.30)}"><div class="mk">○</div><div class="tag">打ち合わせで <span class="k">Pinterest</span> を見せる</div></div>'
     + f'<div class="note" data-t="{t(90.64)}">→ <span class="k">イメージのズレ</span> がグッと減る</div>'],
    ]
_PILL = '<div class="pill" style="background:#CF6A8A;font-size:58px;padding:8px 30px 12px;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(120,20,60,.25)">在宅歴6年</div>'
NOTES = [(None, 3.13, _PILL, 50, 1010)]   # v2：イメージ動画の上に出ないよう冒頭の顔の間だけ   # 権威づけ：冒頭だけ胸元に「在宅歴6年」（控えめに）
BROLL = [
    {'clip': B + '/1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS.MOV', 'ss': 0, 'from': 3.13, 'to': 4.83},                    # v2 ほっとしてませんか？ → ソファで紅茶（ほっと）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 4.83, 'to': 9.85, 'dark': 0.45},      # v2 実はその一言が修正が増えるきっかけに → 悩む
    {'clip': B + '/upload_advice_notebook.MOV', 'ss': 0, 'from': 13.43, 'to': 28.05},                             # v2 でも頭の中にはイメージがある → ソファでノートに書き込む
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 37.94, 'to': 52.85, 'dark': 0.3},     # 作ったものを元に修正していけばいい → PC作業（窓の中）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 9.4, 'from': 52.85, 'to': 56.65, 'dark': 0.45},  # このまま作り続けると修正地獄 → 悩む（額に手・後半）
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0, 'from': 71.12, 'to': 74.16, 'dark': 0.3},     # v2 色やフォントの方向性が自然に決まる → ソファでPC（窓の中）
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 79.92, 'to': 84.74, 'dark': 0.3},     # v2 ゴールが分かると優先順位がはっきり → ベランダで遠くを見る（窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 2.0, 'from': 88.08, 'to': 92.30, 'dark': 0.3},   # 参考になるサイトや画像を → ノートに書く（窓の中）
    {'clip': B + '/1hbyfXE5IfhN1FM0tWtU4LxcPLRuzCZQK.MOV', 'ss': 0, 'from': 92.30, 'to': 94.78, 'dark': 0.3},     # v2 打ち合わせ中にPinterestを見せながら → 紅茶を注ぐ（打ち合わせ・窓の中）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 3.0, 'from': 94.78, 'to': 101.55, 'dark': 0.3},  # v2 こんなデザインどうですか？とイメージを共有 → PC作業（窓の中）
]
BUBBLES = []
SFX_SKIP = []
SFX_EXTRA = [(28.05, 'pop')]
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

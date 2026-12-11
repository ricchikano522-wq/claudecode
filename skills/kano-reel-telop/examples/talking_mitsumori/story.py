# 「見積もりを出すときの3つの考え方」（元動画 m.mp4 の秒）。3つ目は撮影で「付加価値を追加する」に変更。特典案内なし → リール版のみ
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
def T(w): return f"<span class='tcy'>{w}</span>"
CAPS = [
(0.43,'j',"「いくらで作れますか？」<br>って聞かれて","","","n vt vtr"),
(2.83,'j',f"つい{K('安い金額')}で<br>答えてしまってませんか？","","","n vt vtr"),
(5.93,'j',f"実は{K('見積もり')}には<br>ちゃんと出し方があるんです","","","n vt vtr"),
(9.37,'j',f"私の初案件は<br>{T('LP')}{T('1')}件{K('1万円')}","","","n vt vtr"),
(12.53,'j',f"相場の{K('20分の1')}ほどの<br>金額でした","","","n vt vtr"),
(15.65,'j',f"修正も重なって<br>時給に直すと{K('100円以下')}","","","n vt vtr"),
(18.75,'j',f"金額に{K('根拠')}がないと<br>自分の時間を守れないんですよね","","","n vt vtr"),
(22.39,'j',f"だからこそ<br>{K('なんとなく')}で決めないこと","","","n vt vtr"),
(25.79,'j',f"もし私が今<br>{K('見積もり')}を出すなら","","","n vt vtr"),
(28.45,'j',f"この{K('3つ')}を<br>意識します","","","n vt vtr"),
(30.41,'j',"01","作業時間から逆算する","","n head"),
(31.41,'s',"<em>作業時間から逆算</em>して<br>理想の金額を設定すること",""),
(35.15,'s',"制作に<em>何時間</em>かかりそうか",""),
(36.93,'s',"<em>時給</em>をいくらにしたいか",""),
(41.25,'s',"この<em>2つ</em>から金額を考えることが重要です",""),
(44.13,'j',"02","相場を知る","","n head"),
(45.89,'s',"同じ<em>バナーやLP</em>でも",""),
(47.55,'s',"相場を知らないと<br>自分だけ<em>極端に安い金額</em>で",""),
(51.67,'s',"提案してしまうことになります",""),
(53.87,'j',"03","付加価値を追加する","","n head"),
(59.80,'s',"自分に<em>実績や経験</em>が少ない場合",""),
(62.09,'s',"そのままの相場で伝えるのには<br><em>不安</em>があると思います",""),
(65.83,'s',"なので私が<em>1年目</em>の時には",""),
(70.70,'s',"例えば<em>ECサイト</em>のご依頼をされた<br>お客様がいたら",""),
(76.69,'s',"<em>集客</em>につながる<br><em>インスタ運用代行</em>もセットでご提案",""),
(81.23,'s',"<em>単価</em>が上がりました",""),
(86.37,'s',"このような<em>付加価値</em>をつけるメリットは",""),
(89.87,'s',"他のデザイナーさんと<br><em>比較されない</em>ためにもとても重要なんです",""),
(94.07,'s',"ただ<em>デザイン単体</em>を売るのか",""),
(96.01,'s',"それとも<em>課題解決</em>まで<br>セットにした提案をするのか",""),
(110.36,'s',"これによって<em>見積もりの出しやすさ</em>も<br><em>成約率</em>も変わっていきます",""),
(113.80,'j',f"ぜひ{K('試して')}<br>みてください","","","n vt vtr"),
]
_box = 'flex:1;background:#fff;border:3px solid {c};border-radius:22px;padding:14px 8px 18px;text-align:center'
def _b(tm, c, top, big):
    return (f'<div data-t="{tm}" style="{_box.format(c=c)}"><div style="font-size:28px;font-weight:700;color:#9A8A7A">{top}</div>'
            f'<div style="font-size:44px;font-weight:800;line-height:1.35;margin-top:6px">{big}</div></div>')
_op = '<div data-t="{}" style="align-self:center;font-size:52px;font-weight:900;color:#BA685C;flex:none">{}</div>'
_col = 'flex:1;background:#fff;border:3px solid {c};border-radius:22px;padding:0 0 22px;text-align:center;overflow:hidden'
_pill = 'background:{c};color:#fff;font-size:30px;font-weight:800;letter-spacing:.08em;padding:8px 0 10px'
def _side(tm, c, label, body):
    return (f'<div data-t="{tm}" style="{_col.format(c=c)}"><div style="{_pill.format(c=c)}">{label}</div>'
            f'<div style="font-size:42px;font-weight:800;line-height:1.4;margin-top:16px;padding:0 10px">{body}</div></div>')
def CARDS(t, nextj, lab, DUR):
    return [
    # 01 作業時間 × 時給
    [t(31.41), nextj(31.41), lab('POINT 01') + '<div class="hd"><em>作業時間</em>から逆算</div>'
     + '<div style="display:flex;gap:12px">'
     + _b(t(35.15), '#CFC4B8', '制作にかかる', '◯時間')
     + _op.format(t(36.93), '×')
     + _b(t(36.93), '#CFC4B8', '理想の', '時給')
     + _op.format(t(41.25), '＝')
     + _b(t(41.25), 'var(--rose)', '見積もりの', '<span class="k">金額</span>')
     + '</div>'],
    # 02 相場を知る
    [t(45.89), nextj(45.89), lab('POINT 02') + '<div class="hd"><em>相場</em>を知る</div>'
     + f'<div class="row" data-t="{t(45.89)}"><div class="mk">!</div><div class="tag">同じ <span class="k">バナー・LP</span> でも</div></div>'
     + f'<div class="row" data-t="{t(47.55)}"><div class="mk c">×</div><div class="tag">知らないと自分だけ <span class="k">極端に安く</span></div></div>'],
    # 03 付加価値：ECサイト＋インスタ運用代行
    [t(59.80), t(94.07), lab('POINT 03') + '<div class="hd"><em>付加価値</em>をつける</div>'
     + f'<div class="row" data-t="{t(59.80)}"><div class="mk c">△</div><div class="tag">実績が少ないと <span class="k">相場のままは不安</span></div></div>'
     + '<div style="display:flex;gap:12px;margin-top:10px">'
     + _b(t(70.70), '#9AA8B4', 'ご依頼', 'ECサイト')
     + _op.format(t(76.69), '＋')
     + _b(t(76.69), 'var(--rose)', '集客につながる', 'インスタ<br>運用代行')
     + '</div>'
     + f'<div class="note" data-t="{t(81.23)}">→ <span class="k">単価が上がった</span></div>'
     + f'<div class="note" data-t="{t(89.87)}">ほかのデザイナーと <span class="k">比較されない</span></div>'],
    # デザイン単体 vs 課題解決までセット
    [t(94.07), nextj(94.07), lab('POINT 03') + '<div class="hd">何を<em>売る</em>か</div>'
     + '<div style="display:flex;gap:16px">'
     + _side(t(94.07), '#9AA8B4', 'デザイン単体', 'デザインを<br>作るだけ')
     + _side(t(96.01), '#BA685C', 'セットで提案', '<span class="k">課題解決</span><br>まで')
     + '</div>'
     + f'<div class="note" data-t="{t(110.36)}">→ <span class="k">出しやすさ</span>も <span class="k">成約率</span>も変わる</div>'],
    ]
_PILL = '<div class="pill" style="background:#CF6A8A;font-size:58px;padding:8px 30px 12px;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(120,20,60,.25)">在宅歴6年</div>'
NOTES = [(None, 5.93, _PILL, 50, 1010)]   # 権威づけ：冒頭だけ胸元に「在宅歴6年」（控えめに）
BROLL = [
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 2.83, 'to': 5.93, 'dark': 0.45},      # つい安い金額で答えてしまってませんか → 悩む
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 15.65, 'to': 18.75, 'dark': 0.5},     # 修正も重なって時給100円以下 → PC作業
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 9.8, 'from': 18.75, 'to': 22.39, 'dark': 0.45},  # v2 根拠がないと自分の時間を守れない → 額に手を当てて悩む（後半）
    {'clip': B + '/upload_advice_notebook.MOV', 'ss': 0, 'from': 25.79, 'to': 28.45},                             # v2 もし私が今見積もりを出すなら → ソファでノートに書き込む
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 2.0, 'from': 35.15, 'to': 41.25, 'dark': 0.3},   # 何時間・時給 → ノートに計算（窓の中）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 1.5, 'from': 45.89, 'to': 51.67, 'dark': 0.3},   # v2 同じバナーやLPでも相場を知らないと → PCで調べる（窓の中）
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0, 'from': 65.83, 'to': 70.70, 'dark': 0.3},     # 私が1年目の時には → ソファでPC（窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 6.0, 'from': 76.69, 'to': 81.23, 'dark': 0.3},   # v2 インスタ運用代行もセットで提案 → ノートに企画を書く（窓の中）
    {'clip': B + '/1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS.MOV', 'ss': 0, 'from': 81.23, 'to': 86.37, 'dark': 0.3},     # v2 単価が上がりました → ソファでひと息（窓の中）
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 94.07, 'to': 110.36, 'dark': 0.3},    # v2 デザイン単体か課題解決までセットか → ベランダで遠くを見つめる（窓の中）
]
BUBBLES = []
SFX_SKIP = []
SFX_EXTRA = []
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

# 「平日1時間でもセンスを伸ばす2つの習慣」（元動画 h.mp4 の秒）。特典案内なし → リール版のみ
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
N1 = "<span class='tcy'>1</span>"
CAPS = [
(0.46,'j',f"本業があって<br>平日は","","","n vt vtr"),
(2.04,'j',f"{K(N1+'時間')}くらいしか<br>作業できない","","","n vt vtr"),
(5.10,'j',f"そんな方にこそ<br>{K('センスと技術')}を伸ばすために","","","n vt vtr"),
(7.66,'j',f"やってほしいことが<br>{K('2つ')}あります","","","n vt vtr"),
(10.06,'j',"01","参考サイトで1日30分 リサーチと分析","","n head"),
(15.52,'s',"センスとは<br><em>知識量 × 経験値</em>で磨かれるものです",""),
(19.56,'s',"だから知識がないまま<br>デザインを作るのは",""),
(22.08,'s',"<em>真っ白な紙</em>にいきなり<br>絵を描くようなものなんです",""),
(25.18,'s',"何から始めればいいのかも<br><em>作る段取り</em>もわからないんですよね",""),
(28.78,'s',"でも<em>基礎</em>が分かれば別です",""),
(31.00,'s',"例えば<em>レイアウトの4法則</em>を使って",""),
(34.48,'s',"この情報を伝えるなら<br><em>グループ化</em>した方がいいなとか",""),
(38.00,'s',"<em>的確に判断</em>できるようになるんです",""),
(42.72,'s',"時間がない方は<br>『<em>なるほどデザイン</em>』で",""),
(45.04,'s',"サクッと<em>デザインの基礎</em>を<br>学ぶのがおすすめです",""),
(47.32,'j',"02","1週間に2〜3個 制作物を作る","","n head"),
(50.94,'s',"最初は<em>量をこなす</em>ことが<br>とても大事です",""),
(53.28,'s',"限られた時間でも<br><em>ツールに触れる時間</em>を増やして",""),
(56.48,'s',"<em>自分でデザインを作る力</em>を<br>鍛えていきましょう",""),
(59.64,'s',"私もベンチャーで<br>働いていた頃",""),
(63.80,'s',"<em>終電</em>で自宅に帰って その後",""),
(66.08,'s',"<em>夜中の2時から3時</em>まで",""),
(69.35,'s',"デザインツールを<br><em>ひたすら触っている時期</em>もありました",""),
(82.59,'j',f"そして<br>{K('何より大事')}なのが","","","n vt vtr"),
(84.01,'j',f"この{K('2つ')}を<br>セットで繰り返すこと","","","n vt vtr"),
(93.49,'s',"知識を入れる<em>インプット</em>と<br>実際に作る<em>アウトプット</em>",""),
(96.13,'s',"この<em>繰り返し</em>こそが<br>デザインの力を磨いてくれます",""),
(98.89,'s',"この方法を実践したことで",""),
(100.84,'s',"<em>会社員から3ヶ月</em>で<br><em>単価15万</em>の案件を受注できた方や",""),
(107.52,'s',"<em>未経験から半年</em>で<br>フリーランスになった方もいます",""),
(114.76,'j',f"時間が{K('少ない方')}こそ","","","n vt vtr"),
(115.94,'j',f"インプットと<br>アウトプットの{K('セット')}を","","","n vt vtr"),
(117.66,'j',f"{K('毎週')}<br>続けてみてください","","","n vt vtr"),
]
_col = 'flex:1;background:#fff;border:3px solid {c};border-radius:22px;padding:0 0 22px;text-align:center;overflow:hidden'
_pill = 'background:{c};color:#fff;font-size:30px;font-weight:800;letter-spacing:.12em;padding:8px 0 10px'
def _side(tm, c, label, body, sub):
    return (f'<div data-t="{tm}" style="{_col.format(c=c)}"><div style="{_pill.format(c=c)}">{label}</div>'
            f'<div style="font-size:46px;font-weight:800;margin-top:18px;line-height:1.35">{body}</div>'
            f'<div style="font-size:30px;font-weight:700;color:#9A8A7A;margin-top:8px">{sub}</div></div>')
_ar = '<div data-t="{}" style="align-self:center;font-size:44px;color:#BA685C;flex:none">⇄</div>'
def CARDS(t, nextj, lab, DUR):
    return [
    # 01 センス＝知識量×経験値。基礎があると判断できる
    [t(15.52), nextj(15.52), lab('POINT 01') + '<div class="hd">センス＝<em>知識量</em>×<em>経験値</em></div>'
     + f'<div class="row" data-t="{t(22.08)}"><div class="mk c">×</div><div class="tag">知識なし＝<span class="k">真っ白な紙</span>に絵を描く</div></div>'
     + f'<div class="row" data-t="{t(28.78)}"><div class="mk">○</div><div class="tag">基礎があれば <span class="k">的確に判断</span> できる</div></div>'
     + f'<div class="note" data-t="{t(42.72)}">時間がない方は『<span class="k">なるほどデザイン</span>』で</div>'],
    # 02 週2〜3個つくる
    [t(50.94), nextj(50.94), lab('POINT 02') + '<div class="hd">週<em>2〜3個</em>つくる</div>'
     + f'<div class="row" data-t="{t(50.94)}"><div class="mk">○</div><div class="tag">最初は <span class="k">量をこなす</span></div></div>'
     + f'<div class="row" data-t="{t(53.28)}"><div class="mk">○</div><div class="tag"><span class="k">ツールに触れる時間</span> を増やす</div></div>'
     + f'<div class="note" data-t="{t(66.08)}">私も 終電のあと <span class="k">夜中2〜3時</span> に触っていた</div>'],
    # いちばん大事：インプットとアウトプットをセットで
    [t(93.49), t(98.89), lab('MOST IMPORTANT') + '<div class="hd"><em>セット</em>で繰り返す</div>'
     + '<div style="display:flex;gap:16px">'
     + _side(t(93.49), '#9AA8B4', 'INPUT', '知識を入れる', 'リサーチ・分析')
     + _ar.format(t(94.6))
     + _side(t(94.75), '#BA685C', 'OUTPUT', '実際に作る', '週2〜3個')
     + '</div>'
     + f'<div class="note" data-t="{t(96.13)}">この繰り返しが <span class="k">デザインの力</span> を磨く</div>'],
    # 実例
    [t(98.89), nextj(98.89), lab('VOICE') + '<div class="hd">実践した方の<em>変化</em></div>'
     + f'<div class="row" data-t="{t(100.84)}"><div class="mk">✓</div><div class="tag">会社員から<span class="k">3ヶ月</span>で 単価<span class="k">15万</span>の案件</div></div>'
     + f'<div class="row" data-t="{t(107.52)}"><div class="mk">✓</div><div class="tag">未経験から<span class="k">半年</span>で フリーランスに</div></div>'],
    ]
_PILL = '<div class="pill" style="background:#CF6A8A;font-size:58px;padding:8px 30px 12px;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(120,20,60,.25)">在宅歴6年</div>'
NOTES = [(None, 5.10, _PILL, 50, 1010)]   # v2：5.10 からイメージ動画を入れるので札はそこまで   # 権威づけ：冒頭だけ胸元に「在宅歴6年」（控えめに）
BROLL = [   # v2：顔のままが10秒以上続かないように（成長 v6 のルール）。本を読む素材は使わない
    {'clip': B + '/1YxKpli69wrJ437uYjTA8Vc9cJ-X-zfMz.MOV', 'ss': 0, 'from': 5.10, 'to': 7.66},                    # そんな方にこそセンスと技術を → キッチンで飲み物を用意（平日の暮らし）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 2.0, 'from': 15.52, 'to': 19.56, 'dark': 0.3},   # 知識量×経験値 → ノートに書く（窓の中）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 6.0, 'from': 25.18, 'to': 28.78, 'dark': 0.45},  # 何から始めればいいのかも分からない → PCの前で悩む（窓の中）
    {'clip': B + '/1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS.MOV', 'ss': 0, 'from': 31.00, 'to': 34.48, 'dark': 0.3},     # レイアウトの4法則を使って → ソファでPC（窓の中）
    {'clip': B + '/upload_advice_notebook.MOV', 'ss': 0, 'from': 42.72, 'to': 47.32, 'dark': 0.3},                # なるほどデザインでサクッと基礎を学ぶ → ベッドでスマホを見る（本人素材 5.3秒・窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 6.5, 'from': 50.94, 'to': 53.28, 'dark': 0.3},   # 最初は量をこなす → ノートに書く（別の場面・窓の中）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 63.80, 'to': 69.35, 'dark': 0.45},    # 終電で帰って夜中の2時から3時まで → PC作業（窓の中・暗め）
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0.3, 'from': 69.35, 'to': 73.6, 'dark': 0.45},   # ツールをひたすら触っている時期 → ソファでPC（窓の中・暗め）
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 100.84, 'to': 107.52, 'dark': 0.3},   # 会社員から3ヶ月で単価15万 → ベランダで遠くを見つめる（窓の中）
    {'clip': B + '/1hbyfXE5IfhN1FM0tWtU4LxcPLRuzCZQK.MOV', 'ss': 0, 'from': 107.52, 'to': 114.76, 'dark': 0.3},   # 未経験から半年でフリーランスに → 紅茶を注ぐ（自由な働き方・窓の中）
]
BUBBLES = []
SFX_SKIP = []
SFX_EXTRA = []
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

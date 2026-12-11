# 「リピートされるデザイナーが最初にやっていること」（元動画 r.mp4 の秒）。特典案内なし → リール版のみ
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
def T(w): return f"<span class='tcy'>{w}</span>"
CAPS = [
(12.12,'j',f"クラウドワークスや<br>{T('SNS')}を巡回して","","","n vt vtr"),
(14.40,'j',f"毎回{K('新しい案件')}を<br>探すことにもう疲れてませんか？","","","n vt vtr"),
(21.57,'j',f"実は次のお仕事は<br>今のクライアントとの{K('関係')}から","","","n vt vtr"),
(24.95,'j',f"{K('生まれる')}ことが<br>多いんです","","","n vt vtr"),
(26.97,'j',"新しい人に<br>知ってもらうことも重要です","","","n vt vtr"),
(29.75,'j',f"でも一度お仕事をした方に<br>{K('また選んでもらえる')}と","","","n vt vtr"),
(34.39,'j',f"毎日の{K('安心感')}が<br>全く違いますよね","","","n vt vtr"),
(36.85,'j',f"私自身も今では<br>{K('リピート・ご紹介')}が中心","","","n vt vtr"),
(40.11,'j',f"実は{K('受注')}に関する発信は<br>ほとんどしてないんです","","","n vt vtr"),
(44.39,'s',"お気に入りの<em>カフェ</em>に何度も通うのは<br>味だけじゃなく",""),
(47.87,'s',"<em>居心地が良かったり</em>",""),
(49.07,'s',"<em>そのお店にしかないもの</em>が<br>あったりするからですよね",""),
(52.72,'s',"デザインも<em>それと同じ</em>です",""),
(54.59,'j',f"もし私が今<br>{K('継続のお仕事')}を増やすなら","","","n vt vtr"),
(60.29,'j',f"まず大事にするのは<br>{K('この一択')}です","","","n vt vtr"),
(68.76,'j',"","お客様の事業と課題を知る","","n head"),
(73.12,'s',"例えば<em>バナー</em>を頼まれたら",""),
(74.70,'s',"多くの方は<br><em>バナーを作ること</em>だけを考えます",""),
(77.92,'s',"でもお客様の本当の目的は",""),
(80.22,'s',"<em>新しいお客様を増やしたい</em>といった<br>もっと大きな課題なんです",""),
(84.66,'s',"実際に話を聞いていくと<br>バナーで広告を回すより",""),
(87.88,'s',"今のインスタを<br><em>認知が広がる発信</em>に変えた方が",""),
(91.16,'s',"<em>成果につながる</em>ケースもあります",""),
(93.24,'s',"お客様の課題と<em>本当の解決策</em>を<br>考えて提案できる人ほど",""),
(97.30,'s',"<em>求められる人</em>になります",""),
(105.32,'j',f"自分には{K('集客の知識')}も<br>経験もないし…","","","n vt vtr"),
(108.36,'j',"って思った方も<br>いると思います","","","n vt vtr"),
(110.10,'j',f"私もデザイナー{T('1')}年目は<br>{K('ほとんど知識')}がなかった","","","n vt vtr"),
(114.58,'s',"そこでやってたのが<br><em>打ち合わせの前</em>に",""),
(116.84,'s',"お客様の<em>事業や競合</em>",""),
(118.34,'s',"売れている事業の<em>集客の流れ</em>を<br>徹底的に調べてきたことです",""),
(123.28,'s',"調べるからこそ<br>お客様に<em>何が足りないのか</em>が",""),
(126.28,'s',"<em>あらかじめ見える</em>んです",""),
(128.10,'j',"知識や経験が<br>少ないうちは","","","n vt vtr"),
(130.04,'j',f"まず{K('調べて分析')}<br>から始めてみてください","","","n vt vtr"),
(133.04,'j',f"ただデザインを作れる人か<br>{K('課題まで解決するプロ')}か","","","n vt vtr"),
(137.86,'j',f"そこが{K('リピートされる人')}との<br>分かれ道になります","","","n vt vtr"),
]
_col = 'flex:1;background:#fff;border:3px solid {c};border-radius:22px;padding:0 0 22px;text-align:center;overflow:hidden'
_pill = 'background:{c};color:#fff;font-size:30px;font-weight:800;letter-spacing:.08em;padding:8px 0 10px'
def _side(tm, c, label, body, sub=''):
    s = f'<div style="font-size:30px;font-weight:700;color:#9A8A7A;margin-top:8px">{sub}</div>' if sub else ''
    return (f'<div data-t="{tm}" style="{_col.format(c=c)}"><div style="{_pill.format(c=c)}">{label}</div>'
            f'<div style="font-size:44px;font-weight:800;line-height:1.4;margin-top:16px;padding:0 10px">{body}</div>{s}</div>')
_ar = '<div data-t="{}" style="align-self:center;font-size:44px;color:#BA685C;flex:none">▶</div>'
def CARDS(t, nextj, lab, DUR):
    return [
    # カフェの例え
    [t(44.39), nextj(44.39), lab('例えば') + '<div class="hd">お気に入りの<em>カフェ</em></div>'
     + f'<div class="row" data-t="{t(44.39)}"><div class="mk c">△</div><div class="tag">味だけじゃない</div></div>'
     + f'<div class="row" data-t="{t(47.87)}"><div class="mk">○</div><div class="tag"><span class="k">居心地</span>が良い</div></div>'
     + f'<div class="row" data-t="{t(49.07)}"><div class="mk">○</div><div class="tag"><span class="k">そのお店にしかないもの</span>がある</div></div>'
     + f'<div class="note" data-t="{t(52.72)}">→ デザインも <span class="k">同じ</span></div>'],
    # バナーの例
    [t(73.12), nextj(73.12), lab('EXAMPLE') + '<div class="hd"><em>バナー</em>を頼まれたら</div>'
     + '<div style="display:flex;gap:16px">'
     + _side(t(74.70), '#9AA8B4', '多くの方', 'バナーを<br>作るだけ')
     + _ar.format(t(77.92))
     + _side(t(80.22), '#BA685C', '本当の目的', '<span class="k">新しいお客様</span><br>を増やしたい')
     + '</div>'
     + f'<div class="note" data-t="{t(87.88)}">→ 発信を変えた方が <span class="k">成果</span>につながることも</div>'
     + f'<div class="note" data-t="{t(93.24)}"><span class="k">課題と解決策</span>を提案できる人が求められる</div>'],
    # 1年目にやっていたこと
    [t(114.58), nextj(114.58), lab('MY ROUTINE') + '<div class="hd">打ち合わせの前に<em>調べる</em></div>'
     + f'<div class="row" data-t="{t(116.84)}"><div class="mk">1</div><div class="tag">お客様の <span class="k">事業</span></div></div>'
     + f'<div class="row" data-t="{t(117.90)}"><div class="mk">2</div><div class="tag"><span class="k">競合</span></div></div>'
     + f'<div class="row" data-t="{t(118.34)}"><div class="mk">3</div><div class="tag">売れている事業の <span class="k">集客の流れ</span></div></div>'
     + f'<div class="note" data-t="{t(123.28)}">→ 何が足りないかが <span class="k">あらかじめ見える</span></div>'],
    ]
_PILL = '<div class="pill" style="background:#CF6A8A;font-size:58px;padding:8px 30px 12px;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(120,20,60,.25)">在宅歴6年</div>'
NOTES = [(None, 14.40, _PILL, 50, 1010)]   # 権威づけ：冒頭だけ胸元に「在宅歴6年」（控えめに）
BROLL = [
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 14.40, 'to': 21.57, 'dark': 0.45},   # 毎回新しい案件を探すことに疲れてませんか → 悩む
    {'clip': B + '/1YxKpli69wrJ437uYjTA8Vc9cJ-X-zfMz.MOV', 'ss': 0, 'from': 21.57, 'to': 26.97},                  # v2 次のお仕事は今のクライアントとの関係から → キッチンの後ろ姿
    {'clip': B + '/1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS.MOV', 'ss': 0, 'from': 34.39, 'to': 36.85},                  # v2 毎日の安心感が全く違う → ソファでひと息
    {'clip': B + '/1hbyfXE5IfhN1FM0tWtU4LxcPLRuzCZQK.MOV', 'ss': 0, 'from': 44.39, 'to': 49.07, 'dark': 0.3},     # お気に入りのカフェ → 紅茶を注ぐ（窓の中）
    {'clip': B + '/1f46ciET-3H9caN9rwD5E9mABpF7HMet8.MOV', 'ss': 0, 'from': 49.07, 'to': 52.72, 'dark': 0.3},     # v2 そのお店にしかないもの → キッチンの手元（窓の中）
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 54.59, 'to': 60.29},                  # v2 もし私が今継続のお仕事を増やすなら → ベランダで遠くを見る
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 3.0, 'from': 74.70, 'to': 77.92, 'dark': 0.3},   # v2 バナーを作ることだけを考える → PC作業（窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 0, 'from': 84.66, 'to': 87.88, 'dark': 0.3},     # v2 実際に話を聞いていくと → ノートに書く（窓の中）
    {'clip': B + '/upload_advice_notebook.MOV', 'ss': 0, 'from': 93.24, 'to': 97.30, 'dark': 0.3},                # v2 課題と本当の解決策を考えて提案 → ソファでノートに書く（窓の中）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 8.0, 'from': 105.32, 'to': 110.10, 'dark': 0.45}, # v2 集客の知識も経験もないし… → 悩む（後半・額に手）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 5.0, 'from': 114.58, 'to': 116.84, 'dark': 0.3},  # v2 打ち合わせの前に → ノートに書く（別の場面・窓の中）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 116.84, 'to': 123.28, 'dark': 0.3},   # 事業・競合・集客の流れを調べる → PC作業（窓の中）
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0, 'from': 128.10, 'to': 133.04},                # v2 まず調べて分析から → ソファでPC
]
BUBBLES = []
SFX_SKIP = []
SFX_EXTRA = []
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

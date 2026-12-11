# 「ツールを全部覚える前に意識する3つ」（元動画 t.mp4 の秒）。特典案内なし（最後は YouTube への案内）→ リール版のみ
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
CAPS = [
(0.53,'j',f"ツールを覚えて<br>知識も{K('完璧に')}入れてから","","","n vt vtr"),
(3.45,'j',"お仕事を<br>受けようとしてませんか？","","","n vt vtr"),
(5.97,'j',f"実はツールを<br>{K('全部')}覚える必要はないんです","","","n vt vtr"),
(11.59,'j',f"{K('完璧')}にしようとすると<br>準備が終わらないんですよね","","","n vt vtr"),
(15.69,'j',f"大事なのはツールを<br>{K('使えること')}ではなく","","","n vt vtr"),
(18.91,'j',f"作りたいものから<br>{K('逆算')}して学ぶこと","","","n vt vtr"),
(23.13,'j',f"もし私が今<br>{K('ツール')}を覚えるなら","","","n vt vtr"),
(25.21,'j',f"この{K('3つ')}を<br>意識します","","","n vt vtr"),
(26.63,'j',"01","使うツールを1つに絞る","","n head"),
(29.83,'s',"<em>Photoshop</em>も<em>Figma</em>も<em>Canva</em>も学んでも",""),
(32.67,'s',"結局メインで使うのは<em>1つ</em>だったりします",""),
(35.29,'s',"初心者の方に特におすすめなのが<em>Figma</em>",""),
(38.67,'s',"<em>難しさ</em>でいうと",""),
(39.77,'s',"Photoshopが<em>星4</em>",""),
(41.15,'s',"Figmaが<em>星3</em>",""),
(42.61,'s',"Canvaが<em>星2</em>のイメージです",""),
(44.61,'s',"Canvaは<em>いちばん手軽</em>ですが",""),
(46.39,'s',"作れるものに<em>制限</em>があったり<br>細かい<em>余白の調整</em>が難しかったりします",""),
(50.77,'s',"Figmaはプロとして<em>細かく調整しやすく</em>",""),
(53.29,'s',"<em>無料</em>から始めることもできます",""),
(55.33,'j',"02","何を作るかを決める","","n head"),
(58.03,'s',"作りたいものによって<br><em>向いているツール</em>は変わります",""),
(61.29,'s',"<em>紙のデザイン</em>が中心なら<em>Illustrator</em>",""),
(63.61,'s',"<em>ホームページやLP</em>など<br>ウェブのデザインなら<em>Figma</em>",""),
(66.67,'s',"作るものが決まると<br><em>覚えるべき機能</em>も絞れます",""),
(70.31,'j',"03","やること・やらないことを決める","","n head"),
(73.81,'s',"最初に学んだ<em>コーディング</em>を<br><em>1週間</em>で挫折したので",""),
(77.25,'s',"自分では<em>やらない道</em>を選びました",""),
(79.47,'s',"フリーランスに大事なのは<br><em>苦手を克服する</em>ことより",""),
(82.89,'s',"<em>得意を伸ばしていく</em>こと",""),
(84.21,'j',f"今 学ぶ前に<br>{K('手が止まっている')}方","","","n vt vtr"),
(87.21,'j',f"まずは作るものを<br>{K('1つ')}決めて","","","n vt vtr"),
(90.39,'j',f"{K('実際に作って')}<br>みてください","","","n vt vtr"),
(92.15,'s',"ホームページやバナーの作り方は<br><em>YouTube</em>でも詳しく紹介しています",""),
(102.50,'s',"YouTubeで「<em>かのの在宅デザイン</em>」で<br>調べてみてください",""),
]
_st = lambda n: '<span style="color:#E8A93B;letter-spacing:.06em">' + '★' * n + '</span><span style="color:#E2DAD0;letter-spacing:.06em">' + '★' * (4 - n) + '</span>'
def _tool(tm, name, n, rec=False, sub=''):
    badge = (f'<span data-t="{rec}" style="background:var(--rose);color:#fff;font-size:26px;border-radius:999px;padding:4px 16px 6px;margin-left:12px">おすすめ</span>' if rec else '')
    s = f'<div style="font-size:28px;color:#9A8A7A;font-weight:700;margin-top:4px">{sub}</div>' if sub else ''
    return (f'<div data-t="{tm}" style="background:#fff;border:3px solid {"var(--rose)" if rec else "#CFC4B8"};border-radius:22px;padding:14px 26px 16px;margin:14px 0">'
            f'<div style="display:flex;align-items:center;font-size:44px;font-weight:800"><span style="flex:1">{name}{badge}</span>{_st(n)}</div>{s}</div>')
_col = 'flex:1;background:#fff;border:3px solid {c};border-radius:22px;padding:0 0 22px;text-align:center;overflow:hidden'
_pill = 'background:{c};color:#fff;font-size:30px;font-weight:800;letter-spacing:.08em;padding:8px 0 10px'
def _side(tm, c, label, body, sub):
    return (f'<div data-t="{tm}" style="{_col.format(c=c)}"><div style="{_pill.format(c=c)}">{label}</div>'
            f'<div style="font-size:30px;font-weight:700;color:#9A8A7A;margin-top:18px">{sub}</div>'
            f'<div style="font-size:50px;font-weight:800;margin-top:6px">{body}</div></div>')
_SEARCH = ('<div style="display:flex;align-items:center;gap:16px;background:#fff;border:3px solid #CFC4B8;border-radius:999px;padding:18px 30px;font-size:44px;font-weight:800">'
           '<svg viewBox="0 0 24 24" width="48" height="48"><circle cx="10" cy="10" r="7" fill="none" stroke="#9A8A7A" stroke-width="2.6"/><path d="M15 15l6 6" stroke="#9A8A7A" stroke-width="2.6" stroke-linecap="round"/></svg>'
           '<span>かのの在宅デザイン</span></div>')
def CARDS(t, nextj, lab, DUR):
    return [
    # 01 ツールは1つに絞る（難しさの星）
    [t(29.83), nextj(29.83), lab('POINT 01') + '<div class="hd">ツールは<em>1つ</em>に絞る</div>'
     + _tool(t(39.77), 'Photoshop', 4)
     + _tool(t(35.29), 'Figma', 3, rec=t(35.29), sub=f'<span data-t="{t(50.77)}">細かく調整しやすい・無料から始められる</span>')
     + _tool(t(42.61), 'Canva', 2, sub=f'<span data-t="{t(44.61)}">手軽だけど、作れるものに制限・余白の調整が難しい</span>')
     + f'<div class="note" data-t="{t(32.67)}">結局 メインで使うのは <span class="k">1つ</span></div>'],
    # 02 作るものでツールを選ぶ
    [t(58.03), nextj(58.03), lab('POINT 02') + '<div class="hd"><em>作るもの</em>で選ぶ</div>'
     + '<div style="display:flex;gap:16px">'
     + _side(t(61.29), '#9AA8B4', '紙のデザイン', 'Illustrator', 'チラシ・名刺など')
     + _side(t(63.61), '#BA685C', 'ウェブのデザイン', 'Figma', 'ホームページ・LP')
     + '</div>'
     + f'<div class="note" data-t="{t(66.67)}">→ <span class="k">覚えるべき機能</span>も絞れる</div>'],
    # 03 やらないことを決める
    [t(73.81), nextj(73.81), lab('POINT 03') + '<div class="hd"><em>やらないこと</em>も決める</div>'
     + f'<div class="row" data-t="{t(73.81)}"><div class="mk c">×</div><div class="tag">コーディングは <span class="k">1週間で挫折</span></div></div>'
     + f'<div class="row" data-t="{t(77.25)}"><div class="mk c">→</div><div class="tag">自分では <span class="k">やらない道</span> を選んだ</div></div>'
     + f'<div class="note" data-t="{t(79.47)}">苦手の克服より <span class="k">得意を伸ばす</span></div>'],
    # 最後：YouTube の案内
    [t(92.15), DUR, lab('YOUTUBE') + '<div class="hd">作り方は<em>YouTube</em>で</div>'
     + f'<div data-t="{t(102.50)}">{_SEARCH}</div>'
     + f'<div class="note" data-t="{t(102.50)}">ホームページ・バナーの作り方を紹介中</div>'],
    ]
_PILL = '<div class="pill" style="background:#CF6A8A;font-size:58px;padding:8px 30px 12px;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(120,20,60,.25)">在宅歴6年</div>'
NOTES = [(None, 11.59, _PILL, 50, 1010)]   # 権威づけ：冒頭だけ胸元に「在宅歴6年」（副業と同じ。控えめに）
BROLL = [
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 11.59, 'to': 15.69, 'dark': 0.45},   # 完璧にしようとすると準備が終わらない → 悩む
    {'clip': B + '/upload_advice_notebook.MOV', 'ss': 0, 'from': 18.91, 'to': 23.13},                              # v2 作りたいものから逆算して学ぶ → ソファでノートに書き込む
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 29.83, 'to': 34.55, 'dark': 0.3},     # いろいろ学んでも結局メインは1つ → PC作業（窓の中）
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0, 'from': 44.61, 'to': 46.39, 'dark': 0.3},     # v2 Canvaはいちばん手軽 → ソファでPC（窓の中）
    {'clip': B + '/1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS.MOV', 'ss': 0, 'from': 53.29, 'to': 55.33, 'dark': 0.3},     # v2 無料から始められる → ソファでPC＋紅茶（窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 2.0, 'from': 58.03, 'to': 61.29, 'dark': 0.3},   # 作りたいものによって → ノートに書く（窓の中）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 3.0, 'from': 63.61, 'to': 66.67, 'dark': 0.3},   # v2 ウェブのデザインならFigma → PC作業（窓の中）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 9.8, 'from': 73.81, 'to': 77.25, 'dark': 0.3},   # v2 コーディングを1週間で挫折 → 額に手を当てて悩む（窓の中）※本の素材は漫画に見えるので外した
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 77.25, 'to': 79.47, 'dark': 0.3},     # v2 やらない道を選んだ → ベランダで遠くを見つめる（窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 6.5, 'from': 87.21, 'to': 90.39},                # v2 まずは作るものを1つ決めて → ノートに書く
]
BUBBLES = []
SFX_SKIP = []
SFX_EXTRA = []
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

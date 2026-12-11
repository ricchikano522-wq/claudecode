# 「AI時代に今からデザインを始める3つ」（元動画 a.mp4 の秒）。特典案内なし → リール版のみ
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
AI = "<span class='tcy'>AI</span>"
N30 = "<span class='tcy'>30</span>"
CAPS = [
(0.56,'j',f"{AI}でデザインが<br>{K('作れる時代')}に","","","n vt vtr"),
(2.98,'j',f"今からデザインを学んでも<br>{K('遅い')}と思ってませんか？","","","n vt vtr"),
(6.22,'j',f"実は{AI}が広がるほど<br>{K('求められるデザイナー')}がいる","","","n vt vtr"),
(9.82,'j',f"確かに{K('言われた通り')}に<br>やるだけの作業は","","","n vt vtr"),
(12.54,'j',f"{AI}に<br>{K('置き換わり始めて')}います","","","n vt vtr"),
(14.30,'j',f"でも{AI}は使う人がいて<br>{K('初めて力を発揮')}します","","","n vt vtr"),
(18.36,'j',f"私もデザインで迷うと<br>{K('眉間にシワ')}を寄せて","","","n vt vtr"),
(21.42,'j',f"{N30}分以上<br>悩むタイプだったんですが","","","n vt vtr"),
(24.60,'j',f"{AI}に相談するようになって<br>その{K(N30+'分が消えました')}","","","n vt vtr"),
(27.92,'j',f"{K('眉間のシワ')}も<br>消えました","","","n vt vtr"),
(29.60,'j',f"もし私が今{AI}時代に<br>{K('デザイン')}を始めるなら","","","n vt vtr"),
(32.60,'j',f"この{K('3つ')}を<br>大事にします","","","n vt vtr"),
(34.50,'j',"01","作業ではなく考える力を届ける","","n head"),
(38.16,'s',"<em>誰に・何を・どう</em>伝えるか",""),
(40.10,'s',"ここを考えられる人は<br>AIがあっても<em>選ばれ続けます</em>",""),
(43.68,'j',"02","お客様の課題を知る","","n head"),
(52.10,'s',"AIは<em>本当に困っていること</em>までは<br>聞き出してくれません",""),
(55.67,'s',"<em>直接話を聞ける</em>のは<br>人だからこそなんです",""),
(58.87,'j',"03","AIを道具として使いこなす","","n head"),
(78.28,'s',"AIを<em>怖がる</em>より",""),
(79.61,'s',"<em>アイデア出し</em>や<br><em>自分の考えをまとめる</em>のに使えば",""),
(86.63,'s',"その分を<em>考える時間</em>に<br>回せるようになります",""),
(95.50,'j',f"{AI}はデザイナーの<br>仕事を{K('奪うもの')}ではなく","","","n vt vtr"),
(98.22,'j',f"考える時間をくれる<br>{K('相棒')}でもあります","","","n vt vtr"),
(101.00,'j',f"最高の<br>{K('パートナー')}です","","","n vt vtr"),
(103.08,'j',f"今から{AI}を<br>{K('学び始めれば')}","","","n vt vtr"),
(110.78,'j',f"{AI}と協業して<br>{K('新しいデザインの価値')}を","","","n vt vtr"),
(113.84,'j',"生み出すことも<br>できます","","","n vt vtr"),
]
_chip = '<div data-t="{}" style="flex:1;background:#fff;border:3px solid #CFC4B8;border-radius:22px;padding:18px 0 20px;text-align:center;font-size:48px;font-weight:800">{}</div>'
def CARDS(t, nextj, lab, DUR):
    return [
    # 01 考える力：誰に・何を・どう伝えるか
    [t(38.16), nextj(38.16), lab('POINT 01') + '<div class="hd">作業ではなく<em>考える力</em></div>'
     + '<div style="display:flex;gap:16px">'
     + _chip.format(t(38.16), '誰に') + _chip.format(t(38.76), '何を') + _chip.format(t(39.14), 'どう伝える')
     + '</div>'
     + f'<div class="note" data-t="{t(40.10)}">→ AIがあっても <span class="k">選ばれ続ける</span></div>'],
    # 02 お客様の課題を知る
    [t(52.10), nextj(52.10), lab('POINT 02') + '<div class="hd">お客様の<em>課題</em>を知る</div>'
     + f'<div class="row" data-t="{t(52.10)}"><div class="mk c">×</div><div class="tag">AIは <span class="k">本当の困りごと</span> を聞き出せない</div></div>'
     + f'<div class="row" data-t="{t(55.67)}"><div class="mk">○</div><div class="tag">人は <span class="k">直接話を聞ける</span></div></div>'],
    # 03 AIは道具として使う
    [t(78.28), nextj(78.28), lab('POINT 03') + '<div class="hd">AIは<em>道具</em>として使う</div>'
     + '<div style="display:flex;gap:16px">'
     + _chip.format(t(79.61), 'アイデア出し') + _chip.format(t(80.57), '考えをまとめる')
     + '</div>'
     + f'<div class="note" data-t="{t(86.63)}">→ その分を <span class="k">考える時間</span> に</div>'],
    ]
_PILL = '<div class="pill" style="background:#CF6A8A;font-size:58px;padding:8px 30px 12px;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(120,20,60,.25)">在宅歴6年</div>'
NOTES = [(None, 9.82, _PILL, 50, 1010)]   # 権威づけ：冒頭だけ胸元に「在宅歴6年」（控えめに）
BROLL = [
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 9.82, 'to': 14.30},                    # 言われた通りにやるだけの作業 → PC作業
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 18.36, 'to': 24.60, 'dark': 0.45},      # 迷うと眉間にシワを寄せて30分悩む → 悩む
    {'clip': B + '/1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS.MOV', 'ss': 0, 'from': 24.60, 'to': 27.92},                    # v2 AIに相談して30分が消えた → ソファでPC＋紅茶（ひと息）
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 29.60, 'to': 32.60},                    # v2 もし私が今AI時代にデザインを始めるなら → ベランダで遠くを見つめる
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 2.0, 'from': 38.16, 'to': 43.68, 'dark': 0.3},     # 誰に何をどう伝えるか（考える）→ ノートに書く（窓の中）
    {'clip': B + '/upload_advice_notebook.MOV', 'ss': 0, 'from': 52.10, 'to': 55.67, 'dark': 0.3},                  # v2 本当に困っていることまでは聞き出せない → ソファでノートに書き込む（窓の中）
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0.3, 'from': 79.61, 'to': 86.63, 'dark': 0.3},     # アイデア出しや考えをまとめるのに使えば → ソファでPC（窓の中）
    {'clip': B + '/1hbyfXE5IfhN1FM0tWtU4LxcPLRuzCZQK.MOV', 'ss': 0, 'from': 86.63, 'to': 95.50, 'dark': 0.3},       # v2 その分を考える時間に回せる → 紅茶を注ぐ（窓の中）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 3.0, 'from': 98.22, 'to': 101.00},                 # v2 考える時間をくれる相棒 → PC作業（9.82 とは別の場面）
]
BUBBLES = []
SFX_SKIP = []
SFX_EXTRA = []
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

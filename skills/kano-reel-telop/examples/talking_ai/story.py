# 「AI時代に今からデザインを始める3つ」（元動画 a.mp4 の秒）。特典案内なし → リール版のみ
B = 'broll'
LAG = 0.1
def K(w, big=False): return f"<span class='kb{' big' if big else ''}'>{w}</span>"          # 強調・ポイント（ローズコーラル）
def KW(w, big=False): return f"<span class='kb kw{' big' if big else ''}'>{w}</span>"     # 注意喚起（黄色）
AI = "<span class='tcy'>AI</span>"
N30 = "<span class='tcy'>30</span>"
CAPS = [
(0.56,'j',f"{AI}でデザインが<br>{K('作れる時代')}に","","","n"),
(2.98,'j',f"今からデザインを<br>学んでも","","","c"),
(4.78,'j',f"{KW('遅い')}と<br>思ってませんか？","","","c"),
(6.22,'j',f"実は{AI}が<br>広がるほど","","","n"),
(7.70,'j',f"{K('求められる', True)}<br>{K('デザイナー', True)}がいる","","","n"),
(9.82,'j',f"確かに<br>{KW('言われた通り')}に","","","n"),
(11.50,'j',f"やるだけの<br>作業は","","","n"),
(12.54,'j',f"{AI}に{KW('置き換わり')}<br>始めています","","","n"),
(14.30,'j',f"でも{AI}は<br>使う人がいて","","","n"),
(16.84,'j',f"{K('初めて力を発揮')}<br>します","","","n"),
(18.36,'j',f"私もデザインで<br>迷うと","","","n"),
(22.30,'j',f"{N30}分以上悩む<br>タイプだったんですが","","","n"),
(24.60,'j',f"{AI}に相談する<br>ようになって","","","n"),
(26.44,'j',f"その<br>{K(N30+'分が消えました', True)}","","","n"),
(30.04,'j',f"もし私が今<br>{AI}時代に","","","n"),
(31.76,'j',f"{K('デザイン')}を<br>始めるなら","","","n"),
(32.60,'j',f"この{K('3つ')}を<br>大事にします","","","n"),
(34.50,'j',"01","作業ではなく<br>考える力を届ける","","n head"),
(38.16,'s',"<em>誰に・何を・どう</em>伝えるか",""),
(40.10,'s',"ここを考えられる人は<br>AIがあっても<em>選ばれ続けます</em>",""),
(43.68,'j',"02","お客様の<br>課題を知る","","n head"),
(52.10,'s',"AIは<em>本当に困っていること</em>までは<br>聞き出してくれません",""),
(55.67,'s',"<em>直接話を聞ける</em>のは<br>人だからこそなんです",""),
(58.87,'j',"03","AIを道具として<br>使いこなす","","n head"),
(78.28,'s',"AIを<em>怖がる</em>より",""),
(79.61,'s',"<em>アイデア出し</em>や<br><em>自分の考えをまとめる</em>のに使えば",""),
(86.78,'s',"その分を<em>考える時間</em>に<br>回せるようになります",""),
(95.50,'j',f"{AI}はデザイナーの仕事を<br>{KW('奪うもの')}ではなく","","","n"),
(101.10,'j',f"最高の<br>{K('パートナー', True)}です","","","n"),
]

# v3：図解にはアイコンを添える（線のアイコン・ローズ色）
_SV = '<svg viewBox="0 0 48 48" width="{w}" height="{w}" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" style="display:block;margin:0 auto 6px">{p}</svg>'
_IP = {
 'person': '<circle cx="24" cy="16" r="8"/><path d="M8 42c2-9 9-14 16-14s14 5 16 14"/>',
 'doc': '<path d="M12 6h17l9 9v27H12z"/><path d="M29 6v9h9"/><path d="M18 24h14M18 31h14M18 38h9"/>',
 'mega': '<path d="M8 20v8h7l14 9V11L15 20z"/><path d="M35 17c3 2 3 12 0 14"/><path d="M39 13c5 4 5 18 0 22"/>',
 'robot': '<rect x="9" y="14" width="30" height="24" rx="6"/><path d="M24 6v8"/><circle cx="24" cy="5" r="2"/><circle cx="18" cy="25" r="2.5"/><circle cx="30" cy="25" r="2.5"/><path d="M18 32h12"/>',
 'talk': '<path d="M6 10h22v14H16l-6 5v-5H6z"/><path d="M32 20h10v14h-4v5l-6-5h-8v-6"/>',
 'bulb': '<path d="M24 6a12 12 0 0 0-7 22c1 1 2 3 2 5h10c0-2 1-4 2-5A12 12 0 0 0 24 6z"/><path d="M19 38h10M21 43h6"/>',
 'memo': '<rect x="10" y="7" width="24" height="34" rx="3"/><path d="M16 16h12M16 23h12M16 30h7"/><path d="M38 14l4 4-12 16-5 1 1-5z"/>',
 'clock': '<circle cx="24" cy="24" r="17"/><path d="M24 14v10l7 5"/>',
}
def IC(k, w=84, c='#BA685C'): return _SV.format(w=w, c=c, p=_IP[k])
def ICi(k, w=34, c='#BA685C'): return f'<span style="display:inline-block;vertical-align:-7px;margin-right:6px">{_SV.format(w=w, c=c, p=_IP[k]).replace("margin:0 auto 6px","margin:0")}</span>'
_chip = '<div data-t="{}" style="flex:1;background:#fff;border:3px solid #CFC4B8;border-radius:22px;padding:18px 0 20px;text-align:center;font-size:48px;font-weight:800">{}</div>'
_cmp_box = 'flex:1;background:#fff;border:3px solid {c};border-radius:22px;padding:16px 8px 18px;text-align:center'
def _cmp(tm, c, ic, mk, who, body):
    return (f'<div data-t="{tm}" style="{_cmp_box.format(c=c)}">'
            f'<div style="display:flex;align-items:center;justify-content:center;gap:10px">{IC(ic, 96, c)}'
            f'<span style="font-size:58px;font-weight:900;color:{c};line-height:1">{mk}</span></div>'
            f'<div style="font-size:34px;font-weight:800;color:#9A8A7A;margin-top:4px">{who}</div>'
            f'<div style="font-size:42px;font-weight:800;line-height:1.35;margin-top:4px">{body}</div></div>')
def CARDS(t, nextj, lab, DUR):
    return [
    # 01 考える力：誰に・何を・どう伝えるか
    [t(38.16), nextj(38.16), lab('POINT 01') + '<div class="hd">作業ではなく<em>考える力</em></div>'
     + '<div style="display:flex;gap:16px">'
     + _chip.format(t(38.16), IC('person') + '誰に') + _chip.format(t(38.76), IC('doc') + '何を') + _chip.format(t(39.14), IC('mega') + 'どう伝える')
     + '</div>'
     + f'<div class="note" data-t="{t(40.10)}">→ AIがあっても <span class="k">選ばれ続ける</span></div>'],
    # 02 お客様の課題を知る
    [t(52.10), nextj(52.10), lab('POINT 02') + '<div class="hd">お客様の<em>課題</em>を知る</div>'
     + '<div style="display:flex;gap:16px">'
     + _cmp(t(52.10), '#9AA8B4', 'robot', '×', 'AIは', '本当の困りごとを<br>聞き出せない')
     + _cmp(t(55.67), '#BA685C', 'talk', '○', '人は', '直接話を<br>聞ける')
     + '</div>'],
    # 03 AIは道具として使う
    [t(78.28), nextj(78.28), lab('POINT 03') + '<div class="hd">AIは<em>道具</em>として使う</div>'
     + '<div style="display:flex;gap:16px">'
     + _chip.format(t(79.61), IC('bulb') + 'アイデア出し') + _chip.format(t(80.57), IC('memo') + '考えをまとめる')
     + '</div>'
     + f'<div class="note" data-t="{t(86.78)}">{ICi("clock", 32)}その分を <span class="k">考える時間</span> に</div>'],
    ]
_PILL = '<div class="pill" style="background:#CF6A8A;font-size:58px;padding:8px 30px 12px;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(120,20,60,.25)">在宅歴6年</div>'
NOTES = []   # v3：「在宅歴6年」は外す   # 権威づけ：冒頭だけ胸元に「在宅歴6年」（控えめに）
BROLL = [
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 2.98, 'to': 6.22, 'dark': 0.45},       # v3 今からデザインを学んでも遅いと思ってませんか → 悩む（口元に手）。マイナスを伝える
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 9.82, 'to': 14.30},                    # 言われた通りにやるだけの作業 → PC作業
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 7.5, 'from': 18.36, 'to': 22.26, 'dark': 0.45},      # v9 私もデザインで迷うと → 悩む（口元に手）
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0, 'from': 22.26, 'to': 24.60, 'dark': 0.3},     # v10 30分以上悩むタイプ → ソファでPCの画面をじっと見る（イラスト→実写のイメージ動画に）
    {'clip': B + '/1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS.MOV', 'ss': 0, 'from': 24.60, 'to': 26.44},                    # v9 AIに相談するようになって → ソファでPC＋紅茶
    {'clip': B + '/1hbyfXE5IfhN1FM0tWtU4LxcPLRuzCZQK.MOV', 'ss': 0, 'from': 26.44, 'to': 30.04, 'dark': 0.3},     # v9 その30分が消えました → 紅茶を注ぐ（空いた時間・別の動画に切り替え）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 2.0, 'from': 38.16, 'to': 43.68, 'dark': 0.3},     # 誰に何をどう伝えるか（考える）→ ノートに書く（窓の中）
    {'clip': B + '/upload_advice_notebook.MOV', 'ss': 0, 'from': 52.10, 'to': 55.67, 'dark': 0.3},                  # v2 本当に困っていることまでは聞き出せない → ソファでノートに書き込む（窓の中）
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0.3, 'from': 79.61, 'to': 86.78, 'dark': 0.3},     # アイデア出しや考えをまとめるのに使えば → ソファでPC（窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 6.0, 'from': 86.78, 'to': 95.50, 'dark': 0.3},     # v3 その分を考える時間に回せる → ノートにメモ（窓の中）
]
BUBBLES = []
SFX_SKIP = []
SFX_EXTRA = []
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

CAP_ANIM = 'C'  # 横書き字幕のアニメーションを C 案（行ごとに左からスッと＋ぼかし）に

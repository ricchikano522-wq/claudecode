# 「副業を探す前に決める3つの基準」（元動画 f.mp4 の秒）
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
CAPS = [
(2.95,'j',f"おすすめの{K('副業')}を<br>調べて","","","n vt vtr"),
(4.69,'j',"また次の<br>動画を開く","","","n vt vtr"),
(6.15,'j',f"そんな{K('毎日')}に<br>なっていませんか？","","","n vt vtr"),
(7.81,'j',"実は探す前に","決めておくべき<br>ことがある","","n mid mc"),
(11.17,'j',f"副業の{K('情報')}は<br>たくさんあります","","","n vt vtr"),
(13.03,'j',f"でも決める{K('基準')}が<br>ないまま探すと","","","n vt vtr"),
(15.53,'j',"","","","n"),                                   # 心の声（イラスト＋吹き出し）
(18.67,'j',f"しかも今は<br>{K('未経験')}の方が<br>選びがちなお仕事から","","","n vt vtr"),
(23.88,'j',f"{K('AI')}に置き換わり<br>始めてるんです","","","n vt vtr"),
(30.85,'s',"私も去年まで<br><em>YouTubeの動画編集</em>を外注してました",""),
(34.59,'s',"今は<em>AIで自分用のツール</em>を作って<br>自分で編集してます",""),
(39.11,'j',"だから探す前に","","","n vt vtr"),
(40.41,'j',f"選ぶ{K('基準')}を<br>持ってほしいんです","","","n vt vtr"),
(42.33,'s',"<em>地図を持たずに</em>歩くと",""),
(43.97,'s',"同じ道を<em>ぐるぐる</em>回ってしまいますよね",""),
(46.31,'s',"副業選びも<em>同じ</em>なんです",""),
(48.41,'j',"もし私が今<br>副業を選ぶなら","","","n vt vtr"),
(51.03,'j',f"この{K('3つ')}の<br>基準で決めます","","","n vt vtr"),
(54.05,'j',"01","考える力が身につく仕事か","","n head"),
(57.55,'s',"<em>言われた通り</em>に作業する仕事は",""),
(59.85,'s',"簡単に<em>AIに置き換わります</em>",""),
(61.75,'s',"<em>提案する力</em>が残る仕事を選んでいきます",""),
(65.41,'j',"02","件数を追わなくても続けられるか","","n head"),
(77.71,'s',"同じ<em>月10万</em>の収入を稼ぐのでも",""),
(85.74,'s',"<em>単価5,000円</em>で<br>20件の案件を取り続けるのと",""),
(88.90,'s',"<em>単価10万円</em>で<br>2件だけを取り続けるのでは",""),
(91.74,'s',"毎日の<em>余裕</em>が全く違うんです",""),
(94.62,'j',"03","自分を知ってもらう手段があるか","","n head"),
(97.72,'s',"スキルがあっても<br><em>知ってもらえなければ</em>",""),
(100.12,'s',"お仕事には<em>つながりません</em>",""),
(101.64,'s',"<em>発信と組み合わせられるか</em>も<br>大事な基準なんです",""),
(115.28,'s',"公式LINEでは",""),
(116.22,'s',"<em>月10万の在宅ワーク</em>を叶える",""),
(119.96,'s',"「<em>ロードマップ教材</em>」を含めた",""),
(121.30,'s',"<em>16大特典</em>をプレゼントしています",""),
(123.26,'s',"配布が終了する前に",""),
(124.94,'s',"今のうちに<br>プロフィールのリンクから",""),
(126.90,'s',"お受け取りください",""),
]
_box='background:#fff;border:3px solid #CFC4B8;border-radius:24px;padding:16px 20px;text-align:center;position:relative;flex:1'
# イラスト（線画・ブランドの落ち着いた色）
_MAP=('<svg viewBox="0 0 120 120" width="150" height="150"><path d="M14 26 L44 16 L76 26 L106 16 V94 L76 104 L44 94 L14 104Z" fill="#F3EEE7" stroke="#9A8A7A" stroke-width="3" stroke-linejoin="round"/>'
 '<path d="M44 16V94M76 26V104" stroke="#CFC4B8" stroke-width="3"/>'
 '<path d="M24 82 Q40 60 58 66 T92 40" fill="none" stroke="#BA685C" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>'
 '<path d="M92 30 a8 8 0 1 1 0.1 0 M92 30 v18" fill="none" stroke="#BA685C" stroke-width="3"/><circle cx="92" cy="33" r="4" fill="#BA685C"/></svg>')
_LOOP=('<svg viewBox="0 0 120 120" width="150" height="150"><circle cx="60" cy="60" r="34" fill="none" stroke="#9AA8B4" stroke-width="6" stroke-dasharray="150 64" stroke-linecap="round"/>'
 '<path d="M86 22 L94 38 L76 40" fill="none" stroke="#9AA8B4" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
 '<text x="60" y="72" text-anchor="middle" font-size="34" font-weight="900" fill="#9AA8B4">?</text></svg>')
# 左右のビフォーアフター
_col='flex:1;background:#fff;border:3px solid {c};border-radius:22px;padding:0 0 22px;text-align:center;overflow:hidden'
_pill='background:{c};color:#fff;font-size:30px;font-weight:800;letter-spacing:.12em;padding:8px 0 10px'
_mk='width:84px;height:84px;margin:18px auto 10px;border-radius:50%;border:5px solid {c};color:{c};font-size:52px;font-weight:900;line-height:72px'
def _side(tm, c, label, mark, body):
    mk = f'<div style="{_mk.format(c=c)}">{mark}</div>' if mark else ''
    return (f'<div data-t="{tm}" style="{_col.format(c=c)}"><div style="{_pill.format(c=c)}">{label}</div>{mk}{body}</div>')
_ar='<div data-t="{}" style="align-self:center;font-size:44px;color:#BA685C;flex:none">▶</div>'
_bt='<div style="font-size:38px;font-weight:800;line-height:1.4;padding:0 10px">{}</div>'
_st='<div style="font-size:30px;font-weight:700;color:#9A8A7A;margin-top:10px">{}</div>'
def CARDS(t, nextj, lab, DUR):
    return [
    # 私の例：外注 → AIツールで自分で
    [t(30.85),t(39.11),lab('BEFORE / AFTER')+'<div class="hd">私の<em>動画編集</em>も変わった</div>'
     +'<div style="display:flex;gap:16px">'
     +_side(t(31.0),'#9AA8B4','去年まで','',_bt.format('動画編集を<br>外注')+_st.format('人にお願いする'))
     +_ar.format(t(34.4))
     +_side(t(34.59),'#BA685C','今','',_bt.format('<span class="k">AIで</span>ツールを作り<br>自分で編集')+_st.format('仕事の形が変わった'))
     +'</div>'],
    # 例え話：地図を持たずに歩く
    [t(42.33),t(48.41),lab('EXAMPLE')+'<div class="hd">副業選びは<em>地図</em>と同じ</div>'
     +'<div style="display:flex;gap:22px;margin-top:6px">'
     +f'<div data-t="{t(42.33)}" style="{_box}">{_LOOP}<div style="font-size:32px;font-weight:700;color:#9A8A7A">地図なし</div><div style="font-size:34px;font-weight:900;margin-top:8px">同じ道をぐるぐる</div></div>'
     +f'<div data-t="{t(46.31)}" style="{_box.replace("#CFC4B8","#BA685C")}">{_MAP}<div style="font-size:32px;font-weight:700;color:#9A8A7A">基準がある</div><div style="font-size:34px;font-weight:900;color:#BA685C;margin-top:8px">迷わず選べる</div></div>'
     +'</div>'],
    # 01 ビフォーアフター：言われた通り → 提案する力
    [t(57.55),t(65.41),lab('POINT 01')+'<div class="hd"><em>考える力</em>が身につくか</div>'
     +'<div style="display:flex;gap:16px">'
     +_side(t(57.7),'#9AA8B4','BEFORE','×',_bt.format('言われた通りの<br>作業')+_st.format('AIに置き換わる'))
     +_ar.format(t(61.6))
     +_side(t(61.75),'#BA685C','AFTER','○',_bt.format('<span class="k">提案する力</span><br>が残る仕事'))
     +'</div>'],
    # 02 同じ月10万でも
    [t(77.71),t(94.62),lab('POINT 02')+'<div class="hd">同じ<em>月10万</em>でも</div>'
     +'<div style="display:flex;gap:16px">'
     +_side(t(85.74),'#9AA8B4','単価5,000円','',_bt.format('<span style="font-size:64px">20</span>件')+_st.format('毎月取り続ける'))
     +_ar.format(t(88.8))
     +_side(t(88.90),'#BA685C','単価10万円','',_bt.format('<span style="font-size:64px;color:#BA685C">2</span>件')+_st.format('だけでいい'))
     +'</div>'
     +f'<div class="note" data-t="{t(91.74)}">→ 毎日の <em>余裕</em> が全く違う</div>'],
    # 03 知ってもらう手段
    [t(97.72),t(115.28),lab('POINT 03')+'<div class="hd"><em>知ってもらう</em>手段があるか</div>'
     +f'<div class="row" data-t="{t(97.72)}"><div class="mk c">×</div><div class="tag">スキルだけでは <span class="k">つながらない</span></div></div>'
     +f'<div class="row" data-t="{t(101.64)}"><div class="mk">○</div><div class="tag"><span class="k">発信</span>と組み合わせられる</div></div>'],
    # 特典
    [t(115.28),t(123.26),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="bonus.jpg" data-t="{t(115.28)}"></div>'],
    [t(123.26),DUR,'<div class="lab">—— ✦ HOW TO GET ✦ ——</div><div class="hd">プロフィールの<em>リンク</em>から</div>'
     +f'<div class="prof" data-t="{t(123.26)}"><img src="prof_top.jpg" style="border-radius:12px 12px 0 0"><img src="prof_bot.jpg" style="border-radius:0 0 12px 12px"><div class="hl" data-t="{t(125.8)}"></div></div>'],
    ]
BROLL = [
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 2.95, 'to': 4.69},      # おすすめの副業を調べて → パソコン作業
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0.3, 'from': 4.69, 'to': 6.15},    # また次の動画を開く → ソファでPC
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 6.15, 'to': 11.17, 'dark': 0.6, 'heavy': True},  # そんな毎日／決めておくべきこと → 悩む（暗く）
    {'clip': B + '/illust_worry.mp4', 'ss': 0, 'from': 15.53, 'to': 18.67, 'dark': 0, 'plain': True},  # どれも良さそうで選べない → 悩む女性のイラスト＋吹き出し
]
BUBBLES = [
    (15.53, 18.67, 'どれも良さそうで<br>選べない…', 80, 230, 'sq'),
]
SFX_SKIP = [30.85, 42.33, 57.55, 77.71]                     # ビフォーアフター・例え話の出だしはポピッ
SFX_EXTRA = [(30.85, 'pop'), (42.33, 'pop'), (57.55, 'pop'), (77.71, 'pop')]
SPEED_FROM = [(115.28, 1.18)]   # 特典案内（公式LINE〜）は 1.18倍（本編は 1.16倍）
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

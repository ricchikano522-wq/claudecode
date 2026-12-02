# 「学んでも仕事が来ない人の順番の直し方」（元動画 d.mp4 の秒）
B = 'broll'
LAG = 0.1
CAPS = [
(46.26,'j',"もし私が今 学び始めたばかりなら","この3つの順番","で進めます","p"),
(0.98,'j',"高額スクールで学んだ","","講座も受けた","n"),
(4.48,'j',"それなのにまだ","1件も受注","できていない","c"),
(6.98,'j',"実はそれ","学ぶ順番","に原因があるんです","y"),
(18.96,'j',"在宅ワークでは","学んでいる時間","が長い人ほど","n"),
(22.08,'j',"お仕事からは","遠ざかって","しまうんです","c"),
(24.34,'j',"「もっと上手くなってから」","","と思うほど","n"),
(27.98,'j',"初案件を受注するタイミングは","遠のいて","しまいます","c"),
(33.04,'s',"例えば車の免許は取ったのに",""),
(35.26,'s',"道路の走り方がわからない",""),
(42.10,'s',"そんな状態のまま<br><em>次の教習所</em>を探していませんか？",""),
(52.52,'s',"まず1つ目は<br><em>誰に届けたいかを先に決めること</em>",""),
(61.47,'s',"届ける相手が決まると<br>学ぶべきことが<em>自然に絞られて</em>いきます",""),
(67.39,'j',"2つ目は 学んだことを","その日のうちに","アウトプットすること","n"),
(79.90,'s',"<em>完璧じゃなくても</em>大丈夫です",""),
(81.70,'s',"学んでいる最中の姿も<br>応援してもらえるきっかけになりますし",""),
(85.38,'s',"受講生の中には<br>インスタで学んだことをアウトプットしているうちに",""),
(89.78,'s',"<em>案件を受注された方</em>もいます",""),
(112.74,'j',"3つ目は","足りないもの","だけを学び足すこと","n"),
(116.56,'s',"お仕事をしてみて初めて<br><em>本当に必要なスキル</em>が分かるんですよね",""),
(122.68,'s',"例えば学生時代の勉強って",""),
(125.16,'s',"正直 理科とか社会とか…",""),
(130.66,'s',"社会人になって<br>使ったことないなっていう知識",""),
(136.48,'s',"たくさんあると思います",""),
(138.46,'s',"でも社会人になってから改めて",""),
(141.10,'s',"「この分野はちゃんと<br>学んでおけばよかったな」",""),
(144.02,'s',"っていうこともあるはずです",""),
(145.52,'s',"本当に必要なことは<br><em>実務を通してしか分からない</em>ことが多いんです",""),
(152.12,'s',"だからこそ いろんな知識を<br>蓄えてから始めるんじゃなくて",""),
(157.54,'s',"案件を受注しながら<br>もしくはモニター募集をしながら",""),
(161.44,'s',"お客様に対応する中で<br>本当に必要なことを",""),
(164.68,'s',"<em>学んでいくこと</em>が大事なんです",""),
(179.46,'s',"公式LINEでは デザイナーが<br>個人の力で食べていくための",""),
(182.86,'s',"「<em>デザイン×SNS集客×AI</em><br>完全スターターパック」",""),
(186.54,'s',"<em>16大特典</em>をプレゼントしています",""),
(188.56,'s',"配布が終わる前に<br>プロフィールのリンクから",""),
(191.48,'s',"今のうちに受け取ってください",""),
]
_box='background:#fff;border:3px solid #CFC4B8;border-radius:24px;padding:16px 20px;text-align:center;position:relative;flex:1'
_X='<div style="position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font-size:150px;color:#7E9BB3;opacity:.55;font-weight:900">×</div>'
def CARDS(t, nextj, lab, DUR):
    return [
    # 例え：車の免許（流れ図）
    [t(33.04),t(45.8),lab('EXAMPLE')+'<div class="hd">車の<em>免許</em>でいうと</div><div class="flow">'
     +f'<div class="box" data-t="{t(33.3)}">免許は取った ✓</div><div class="ar" data-t="{t(35.2)}">▼</div>'
     +f'<div class="box" data-t="{t(35.3)}">道路の走り方がわからない</div><div class="ar" data-t="{t(42.0)}">▼</div>'
     +f'<div class="box hl" data-t="{t(42.1)}">次の教習所を探す…？</div></div>'],
    [t(52.52),t(65.7),lab('POINT 01')+'<div class="hd"><em>誰に届けたいか</em>を決める</div>'
     +f'<div class="row" data-t="{t(53.9)}"><div class="mk">1</div><div class="tag">届ける相手を先に決める</div></div>'
     +f'<div class="row" data-t="{t(63.0)}"><div class="mk">2</div><div class="tag">学ぶことが <span class="k">自然に絞られる</span></div></div>'],
    [t(79.90),t(91.8),lab('POINT 02')+'<div class="hd">その日のうちに<em>アウトプット</em></div>'
     +f'<div class="row" data-t="{t(79.9)}"><div class="mk">1</div><div class="tag">完璧じゃなくてOK</div></div>'
     +f'<div class="row" data-t="{t(81.7)}"><div class="mk">2</div><div class="tag">学ぶ途中の姿も <span class="k">応援される</span></div></div>'
     +f'<div class="note" data-t="{t(89.78)}">→ インスタで発信して受注した受講生も</div>'],
    [t(116.56),t(122.68),lab('POINT 03')+'<div class="hd">足りないものだけ<em>学び足す</em></div>'
     +f'<div class="row" data-t="{t(118.0)}"><div class="mk">1</div><div class="tag">お仕事をして分かる <span class="k">本当に必要なスキル</span></div></div>'],
    # 例え：学生時代の勉強（× と ○ の比較）
    [t(122.68),t(145.52),lab('EXAMPLE')+'<div class="hd">学生時代の<em>勉強</em></div>'
     +'<div style="display:flex;gap:22px;margin-top:6px">'
     +f'<div data-t="{t(130.66)}" style="{_box}"><div style="font-size:30px;font-weight:700;color:#9A8A7A">理科・社会…</div><div style="font-size:32px;font-weight:700;margin-top:10px">社会人になって<br>使っていない知識</div>{_X}</div>'
     +f'<div data-t="{t(141.10)}" style="{_box.replace("#CFC4B8","#BA685C")}"><div style="font-size:30px;font-weight:700;color:#9A8A7A">社会人になってから</div><div style="font-size:34px;font-weight:900;color:#BA685C;margin-top:10px">「学んでおけば<br>よかった！」</div></div>'
     +'</div>'],
    [t(145.52),t(179.46),lab('POINT 03')+'<div class="hd">必要なことは<em>実務</em>で分かる</div>'
     +f'<div class="row" data-t="{t(152.12)}"><div class="mk c">1</div><div class="tag">知識を蓄えてから始める</div></div>'
     +f'<div class="row" data-t="{t(157.54)}"><div class="mk">2</div><div class="tag">受注・モニター募集しながら <span class="k">学ぶ</span></div></div>'],
    [t(179.46),t(188.56),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="bonus.jpg" data-t="{t(179.46)}"></div>'],
    [t(188.56),DUR,'<div class="lab">—— ✦ HOW TO GET ✦ ——</div><div class="hd">プロフィールの<em>リンク</em>から</div>'
     +f'<div class="prof" data-t="{t(188.56)}"><img src="prof_top.jpg" style="border-radius:12px 12px 0 0"><img src="prof_bot.jpg" style="border-radius:0 0 12px 12px"><div class="hl" data-t="{t(190.3)}"></div></div>'],
    ]
BROLL = [
    {'clip': B + '/1ia-VXBkT3P17Vk-KEsLIXFKgtwbK8lxM.MOV', 'ss': 0, 'from': 0.98, 'to': 4.48},     # 高額スクールで学んだ 講座も受けた → 本を読む
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 4.48, 'to': 6.98, 'dark': 0.7},   # まだ1件も受注できていない → 口元に手を当てて悩む
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 1, 'from': 18.96, 'to': 22.08},   # 学んでいる時間が長い人ほど → ノートに書き込む
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 22.08, 'to': 24.34, 'dark': 1.0, 'heavy': True},   # お仕事からは遠ざかって → ベランダ（暗く）
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0.3, 'from': 24.34, 'to': 27.98},  # もっと上手くなってから → ソファでPC
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 6, 'from': 27.98, 'to': 33.04, 'dark': 0.7},   # タイミングは遠のいて → 考え込む
]
ZOOM = [{'from': 6.98, 'to': 10.5, 'scale': 1.15}]   # 「実はそれ 学ぶ順番 に原因があるんです」
SPEED_FROM = [(179.3, 1.16)]   # 特典案内（公式LINE〜）は 1.16倍

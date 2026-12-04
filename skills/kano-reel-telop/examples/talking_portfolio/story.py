# 「ポートフォリオを作り込む前にやること」（元動画 p.mp4 の秒）
B='broll'
LAG = 0.1
CAPS = [
(0.76,'j',"ポートフォリオを","完璧に仕上げてから","","n"),
(3.08,'j',"お仕事を","探そうと","していませんか？","n"),
(5.16,'j',"実は作り込む前に","これ","をやらないと","y"),
(8.24,'j',"","案件は来ません","","c"),
(9.80,'j',"多くの人が","勘違い","しているのは","n"),
(11.86,'j',"ポートフォリオを作り込めば","受注できる","ということ","c"),
(16.26,'j',"でも事業者の方は","","","n"),
(18.20,'j',"","デザインの良し悪し","が分からないことも多い","n"),
(21.00,'j',"作品の一覧を見ても","","誰がいいか判断しにくい","n"),
(25.64,'j',"この人に頼んで","本当に大丈夫？","という不安も","c"),
(31.70,'s',"実際に知り合いの<br><em>美容サロンのオーナー</em>も",""),
(34.70,'s',"SNSでデザイナーを募集した時",""),
(37.26,'s',"ポートフォリオを見ても<br><em>誰に頼めば成果が出るか</em>",""),
(41.02,'s',"分からなかったと<br>おっしゃっていました",""),
(43.84,'j',"お客さんが","本当に求めている","のは","n"),
(46.78,'j',"","クオリティの高いデザイン","ではなく","c"),
(49.16,'j',"自分の","課題を解決してくれる人","","y"),
(53.86,'s',"だからポートフォリオで<br>伝えるべきなのは",""),
(56.14,'s',"<em>デザインのクオリティだけ</em><br>ではないんです",""),
(58.96,'s',"あなたが<em>どんな強み</em>を持っていて",""),
(61.32,'s',"<em>どんな実績</em>があるのか",""),
(62.98,'s',"スクールの課題やサンプルを<br>並べるだけでは",""),
(66.08,'s',"なかなか<em>選ばれにくい</em>んです",""),
(68.86,'s',"信頼につながるのは<br><em>実際の案件の作品</em>",""),
(72.10,'s',"デザインのポイントや<br>どんな成果が出たのかまで",""),
(76.86,'s',"具体的に載せると",""),
(78.12,'s',"<em>グッと安心</em>してもらいやすくなります",""),
(89.40,'j',"でも案件をほとんど","受けていない","のに","c"),
(91.92,'j',"どうやって","実績を作るの？","と思った方もいると思います","n"),
(96.16,'j',"そこで大事なのが","モニター募集","","y"),
(98.94,'s',"身近な事業者の方に<br>声をかけたり",""),
(101.20,'s',"知り合いから事業者の方を<br>紹介してもらったりして",""),
(104.00,'s',"まずは<em>少額から</em>でいいので",""),
(105.98,'s',"<em>実績を積み上げて</em>みてください",""),
(115.40,'j',"ポートフォリオを","作り込む前に","","n"),
(117.48,'j',"まずは","材料を整えること","から始めましょう","p"),
(126.70,'s',"公式LINEでは デザイナーが<br>個人の力で食べていくための",""),
(129.94,'s',"「<em>デザイン×SNS集客×AI</em><br>完全スターターパック」",""),
(134.66,'s',"<em>16大特典</em>をプレゼントしています",""),
(137.16,'s',"配布が終わる前に<br>プロフィールのリンクから",""),
(139.82,'s',"受け取ってください",""),
]
_box='background:#fff;border:3px solid #CFC4B8;border-radius:24px;padding:16px 20px;text-align:center;position:relative;flex:1'
_X='<div style="position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font-size:150px;color:#7E9BB3;opacity:.55;font-weight:900">×</div>'
def CARDS(t, nextj, lab, DUR):
    return [
    # 例：知り合いの美容サロンのオーナー（流れ図）
    [t(31.70),t(43.84),lab('EXAMPLE')+'<div class="hd">美容サロンの<em>オーナー</em>の声</div><div class="flow">'
     +f'<div class="box" data-t="{t(34.70)}">SNSでデザイナーを募集</div><div class="ar" data-t="{t(37.2)}">▼</div>'
     +f'<div class="box" data-t="{t(37.26)}">ポートフォリオを見ても…</div><div class="ar" data-t="{t(39.0)}">▼</div>'
     +f'<div class="box hl" data-t="{t(39.08)}">誰に頼めば成果が出るか分からない</div></div>'],
    [t(53.86),t(62.98),lab('POINT')+'<div class="hd">伝えるべきは<em>強み</em>と<em>実績</em></div>'
     +f'<div class="row" data-t="{t(56.14)}"><div class="mk c">×</div><div class="tag">デザインのクオリティだけ</div></div>'
     +f'<div class="row" data-t="{t(58.96)}"><div class="mk">1</div><div class="tag">どんな <span class="k">強み</span> を持っているか</div></div>'
     +f'<div class="row" data-t="{t(61.32)}"><div class="mk">2</div><div class="tag">どんな <span class="k">実績</span> があるか</div></div>'],
    # 比較：スクールの課題・サンプル × ／ 実際の案件の作品 ○
    [t(62.98),t(89.40),lab('EXAMPLE')+'<div class="hd">載せる作品で<em>信頼</em>が変わる</div>'
     +'<div style="display:flex;gap:22px;margin-top:6px">'
     +f'<div data-t="{t(63.2)}" style="{_box}"><div style="font-size:30px;font-weight:700;color:#9A8A7A">スクールの課題<br>サンプル</div><div style="font-size:32px;font-weight:700;margin-top:10px">選ばれにくい</div>{_X}</div>'
     +f'<div data-t="{t(68.86)}" style="{_box.replace("#CFC4B8","#BA685C")}"><div style="font-size:30px;font-weight:700;color:#9A8A7A">実際の案件の作品</div><div style="font-size:30px;font-weight:900;color:#BA685C;margin-top:10px">＋ デザインのポイント<br>＋ 出た成果</div></div>'
     +'</div>'
     +f'<div class="note" data-t="{t(78.12)}">→ グッと安心してもらいやすくなる</div>'],
    [t(98.94),t(115.40),lab('POINT')+'<div class="hd"><em>モニター募集</em>で実績をつくる</div>'
     +f'<div class="row" data-t="{t(98.94)}"><div class="mk">1</div><div class="tag">身近な事業者に <span class="k">声をかける</span></div></div>'
     +f'<div class="row" data-t="{t(101.20)}"><div class="mk">2</div><div class="tag">知り合いに <span class="k">紹介してもらう</span></div></div>'
     +f'<div class="row" data-t="{t(104.00)}"><div class="mk">3</div><div class="tag">少額からでいいので <span class="k">実績を積む</span></div></div>'
     +f'<div class="note" data-t="{t(105.98)}">→ 信頼されるポートフォリオの材料に</div>'],
    [t(126.70),t(137.16),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="bonus.jpg" data-t="{t(126.70)}"></div>'],
    [t(137.16),DUR,'<div class="lab">—— ✦ HOW TO GET ✦ ——</div><div class="hd">プロフィールの<em>リンク</em>から</div>'
     +f'<div class="prof" data-t="{t(137.16)}"><img src="prof_top.jpg" style="border-radius:12px 12px 0 0"><img src="prof_bot.jpg" style="border-radius:0 0 12px 12px"><div class="hl" data-t="{t(138.9)}"></div></div>'],
    ]
BROLL = [
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0.3, 'from': None, 'to': 3.08},    # ポートフォリオを完璧に仕上げてから → ソファでPC（1コマ目から）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 3.08, 'to': 5.16},      # お仕事を探そうと → パソコン作業
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 8.24, 'to': 9.80, 'dark': 1.0, 'heavy': True},  # 案件は来ません → 口元に手を当てて悩む（暗く）
    {'clip': B + '/1ia-VXBkT3P17Vk-KEsLIXFKgtwbK8lxM.MOV', 'ss': 0, 'from': 21.00, 'to': 25.64},    # 作品の一覧を見ても判断しにくい → 資料を読む
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 25.64, 'to': 30.36, 'dark': 1.0, 'heavy': True},  # 本当に大丈夫？という不安 → ベランダ（暗く）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 1, 'from': 89.40, 'to': 96.16, 'dark': 0.7},  # どうやって実績を作るの？ → ノートに書き込んで考える
]
ZOOM = [{'from': 5.16, 'to': 9.30, 'scale': 1.15}]   # 「実は作り込む前に これ をやらないと 案件は来ません」
SPEED_FROM = [(126.70, 1.16)]   # 特典案内（公式LINE〜）は 1.16倍

# 「案件が取れない駆け出しデザイナーへ『初期装備』の3つ」（元動画 a.mp4 の秒）
B = 'broll'
LAG = 0.1
CAPS = [
(0.46,'j',"実績がないまま コンペや","クラウドワークス","に応募していませんか？","c"),
(4.46,'j',"実はその前に","やるべきこと","があるんです","y"),
(8.82,'j',"実績がない状態だと","","相手からは","n"),
(17.18,'j',"","見えない","んですよね","c"),   # 吹き出しの後の別の場面に
(18.16,'s',"例えば家を建てるとき<br>ハウスメーカーを選ぶ前に",""),
(21.68,'s',"モデルハウスに行ったり<br><em>施工事例</em>を見たりしますよね",""),
(25.18,'j',"金額が大きいお仕事ほど 当然","実績のある人","が選ばれますよね","n"),
(32.90,'j',"応募の数を増やす前に","","整えてほしいのが","n"),
(36.44,'j',"","初期装備","です","y box"),   # 次の場面で黄色の箱
(37.40,'s',"ゲームでもいきなり強い敵には挑まずに",""),
(39.9,'s',"まずは<em>装備</em>を整えますよね",""),
(42.08,'j',"もし私が今 初心者に戻るなら","この3つ","を整えます","p"),
(46.48,'s',"1つ目の装備は<br><em>モニター募集で実績を作る</em>こと",""),
(50.24,'s',"ただのサンプルより<br>「実際にお仕事として対応しました」",""),
(53.26,'s',"という経験のほうが<br><em>ずっと信頼につながります</em>",""),
(56.72,'j',"2つ目の装備は","お客様の声","や口コミです","n"),
(74.29,'s',"自分で「これができます」と<br>伝えるより",""),
(76.43,'s',"<em>第三者の声や口コミ</em>のほうが<br>説得力があるんです",""),
(80.65,'j',"3つ目の装備は","自分のSNS","アカウントを持つこと","n"),
(84.57,'s',"ポートフォリオだけだと<br><em>作品のクオリティ</em>でしか判断されません","c"),
(88.71,'s',"でも発信の土台があれば<br>あなたがどんな人で",""),
(91.81,'s',"どんな想いで制作していて<br><em>強み</em>は何なのかまで伝わるんです",""),
(95.81,'s',"さらにSNSを育てておけば<br>応募しなくても",""),
(98.89,'s',"<em>お問い合わせが届く</em>ようになります",""),
(100.63,'s',"実際に受講生の中には<br><em>看護師のお仕事</em>を続けながら",""),
(104.95,'s',"本業中に<em>案件を受注</em>された方も<br>いるんです",""),
(108.97,'s',"公式LINEでは<br>案件で失敗しないための",""),
(111.83,'s',"「<em>案件単価表</em>」を含む",""),
(113.41,'s',"「<em>デザイン×SNS集客×AI</em><br>完全スターターパック」",""),
(117.13,'s',"<em>16大特典</em>をプレゼントしています",""),
(119.09,'s',"配布が終わる前に今のうちに",""),
(121.35,'s',"プロフィールのURLから<br>受け取ってください",""),
]
def CARDS(t, nextj, lab, DUR):
    import json, re, os
    ex = json.load(open(os.path.join(os.path.dirname(__file__), 'extra.json'))) if os.path.exists(os.path.join(os.path.dirname(__file__), 'extra.json')) else []
    return [[t(a), t(b), re.sub(r'@@([0-9.]+)@@', lambda m: str(t(float(m.group(1)))), h)] for a, b, h in ex] + [
    [t(46.48),nextj(46.48),lab('POINT 01')+'<div class="hd">装備① <em>モニター募集</em></div>'
     +f'<div class="row" data-t="{t(47.8)}"><div class="mk">1</div><div class="tag">モニター募集で <span class="k">実績を作る</span></div></div>'
     +f'<div class="row" data-t="{t(50.24)}"><div class="mk">2</div><div class="tag">サンプルより <span class="k">実際のお仕事</span></div></div>'
     +f'<div class="note" data-t="{t(53.26)}">経験のほうが、ずっと信頼につながる</div>'],
    [t(74.29),nextj(74.29),lab('POINT 02')+'<div class="hd">装備② <em>お客様の声</em></div>'
     +f'<div class="row" data-t="{t(74.4)}"><div class="mk c">1</div><div class="tag">自分で「できます」と伝える</div></div>'
     +f'<div class="row" data-t="{t(76.43)}"><div class="mk">2</div><div class="tag"><span class="k">第三者の声・口コミ</span></div></div>'
     +f'<div class="note" data-t="{t(78.4)}">→ 第三者の言葉のほうが説得力がある</div>'],
    [t(84.57),t(100.63),lab('POINT 03')+'<div class="hd">装備③ <em>自分のSNS</em></div>'
     +f'<div class="row" data-t="{t(84.6)}"><div class="mk c">1</div><div class="tag">ポートフォリオ＝作品だけで判断</div></div>'
     +f'<div class="row" data-t="{t(88.71)}"><div class="mk">2</div><div class="tag">発信で <span class="k">人柄・想い・強み</span> まで</div></div>'
     +f'<div class="note" data-t="{t(99.04)}">応募しなくても <span class="k">お問い合わせ</span> が届く</div>'],
    [t(100.63),t(108.97),'<div style="margin:-12px -26px -16px">'+lab('VOICE')+f'<img class="full" src="review.jpg" data-t="{t(100.63)}"></div>'],   # 看護師の受講生の実績画像
    [t(108.97),t(113.41),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="tanka.jpg" data-t="{t(108.97)}"></div>'],   # 案件単価表（特典の1つ）の画像
    [t(113.41),t(119.09),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="bonus.jpg" data-t="{t(113.41)}"></div>'],
    [t(119.09),DUR,'<div class="lab">—— ✦ HOW TO GET ✦ ——</div><div class="hd">プロフィールの<em>リンク</em>から</div>'
     +f'<div class="prof" data-t="{t(119.09)}"><img src="prof_top.jpg" style="border-radius:12px 12px 0 0"><img src="prof_bot.jpg" style="border-radius:0 0 12px 12px"><div class="hl" data-t="{t(121.35)}"></div></div>'],
    ]
BROLL = [
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 8.82, 'to': 18.16},    # 実績がないと見えない → 口元に手・考え込む
]
BUBBLES = [   # 相手（クライアント）の心の声
    (11.1, 17.18, 'どんなものを<br>納品してくれるの？', 70, 360, 'l'),
    (15.46, 17.18, 'この人は<br>どんな案件をしてきたの？', 330, 555, 'r'),
]
# イラスト動画（本人が ChatGPT で作って共有予定）が届いたら BROLL に足す
#   {'clip': 'house.mp4', 'ss': 0, 'from': 18.16, 'to': 25.18, 'dark': 0.35},   # 家を建てる・モデルハウス・施工事例
#   {'clip': 'game.mp4',  'ss': 0, 'from': 37.40, 'to': 42.08, 'dark': 0.35},   # ゲームで装備を整える
ZOOM = [{'from': 4.46, 'to': 8.82, 'scale': 1.15}]   # 「実はその前に やるべきこと」
SPEED_FROM = [(108.8, 1.2)]   # 特典案内（公式LINE〜）は 1.2倍

# 「SNS発信を始める前に決める3つ」（元動画 c.mp4 の秒）
B = 'broll'
LAG = 0.1
CAPS = [
(5.79,'j',"SNSを始めたのに","いいねが数件","しかつかない","c"),
(9.01,'j',"もう","やめようかな","って思っていませんか？","c"),
(14.34,'j',"でも","ちょっと待って","ください","y"),
(17.32,'j',"SNSをやめる前に","試してほしいこと","が3つあります","p",23.12),   # 言い直しの後の「試して」で出す
(28.51,'j',"私も最初の1か月は","いいね数件","閲覧数は100未満でした","c"),
(33.87,'j',"伸びている人に","アドバイス","をもらって","n"),
(38.23,'j',"やり方を変えたことで","1万<i>人以上</i>","のフォロワーを実現できたんです","w"),
(46.50,'j',"もし私が今 ゼロから始めるなら","この3つ","を先に決めます","p"),
(51.86,'s',"まず1つ目は<br><em>誰のどんな悩みを解決するか</em>です",""),
(64.72,'s',"例えば電車の脱毛広告",""),
(71.86,'s',"車内にはいろんな客層の方が<br>乗り合わせるので",""),
(74.48,'s',"「18歳以下限定」のように",""),
(76.86,'s',"<em>年齢層でターゲット</em>が<br>しっかり決められていた方が",""),
(84.18,'s',"見られやすくなるんです",""),
(87.22,'s',"SNSも同じで<br>誰に届けるかが曖昧だと",""),
(90.42,'s',"事業者の方が自分ごととして<br>受け取れず",""),
(93.18,'s',"投稿が<em>スルー</em>されてしまうんですよね","c"),
(95.40,'s',"さらにどんな悩みを解決するかまで<br>明確にすると",""),
(98.76,'s',"発信で届ける<em>価値が伝わりやすく</em><br>なります",""),
(102.86,'j',"2つ目は","強み","を明確にすることです","n"),
(110.10,'s',"強みとして生かせるのは<br>この2つです",""),
(112.42,'s',"1つ目は<em>前職</em>",""),
(114.02,'s',"看護師なら<em>医療系のデザイン</em>",""),
(116.34,'s',"保育士なら<em>子ども向けのデザイン</em>に<br>生かせます",""),
(119.26,'s',"もう1つは<em>掛け合わせ</em>",""),
(120.9,'s',"デザイン×動画編集<br>デザイン×SNS集客のように",""),
(124.74,'s',"デザイン×〇〇の専門性の<br>掛け合わせが<em>強み</em>になります",""),
(128.96,'s',"まだ強みがない場合は",""),
(130.54,'s',"<em>これから特化したいこと</em>を決めて<br>アカウントを設計するのがおすすめです",""),
(135.30,'j',"3つ目は お客さんを誘導したい","ゴール","を決めることです","n"),
(140.90,'s',"よくあるのが発信を続けるうちに",""),
(143.62,'s',"<em>反応の数やフォロワー数</em>を追いかけて","c"),
(145.78,'s',"集客につながらない発信に<br>なってしまうこと",""),
(148.90,'s',"実は<em>売れる投稿と伸びる投稿</em>は<br>同じとは限らないんです",""),
(153.62,'s',"例えばインスタのDMで<br>お問い合わせをいただき",""),
(156.28,'s',"案件を依頼してもらうことが<br><em>ゴール</em>なら",""),
(167.32,'s',"投稿の最後のページで<br>デザインのご案内をして",""),
(169.88,'s',"「お問い合わせはDMへ」とつなげる",""),
(171.80,'s',"プロフィールに<em>予約状況</em>を<br>書いておくといったように",""),
(175.12,'s',"すべての行動が<br>そのゴールに結びつくように",""),
(178.20,'s',"設計することが大事です",""),
(189.32,'s',"このようにお客さんがどうしたら<br>お問い合わせしやすくなるのかを",""),
(192.62,'s',"<em>いつも考えて発信していく</em>ことが<br>大切です",""),
(195.24,'j',"公式LINEでは","インスタ集客<br>完全攻略ガイド","を含む","n"),
(199.54,'s',"「<em>デザイン×SNS集客×AI</em><br>完全スターターパック」",""),
(203.4,'s',"<em>16大特典</em>をプレゼントしています",""),
(205.30,'s',"配布が終わる前に<br>プロフィールのリンクから",""),
(208.28,'s',"今のうちに受け取ってください",""),
]
def CARDS(t, nextj, lab, DUR):
    return [
    [t(51.86),t(64.72),lab('POINT 01')+'<div class="hd"><em>誰の悩み</em>を解決するか</div>'
     +f'<div class="row" data-t="{t(52.9)}"><div class="mk">1</div><div class="tag">誰に届けるか</div></div>'
     +f'<div class="row" data-t="{t(53.3)}"><div class="mk">2</div><div class="tag">どんな悩みを解決するか</div></div>'],
    [t(64.72),t(87.22),lab('EXAMPLE')+'<div class="hd">電車の<em>脱毛広告</em></div>'+f'<div style="display:flex;gap:22px;margin-top:6px"><div data-t="{t(66.54)}" style="background:#fff;border:3px solid #CFC4B8;border-radius:24px;padding:16px 20px;text-align:center;position:relative;flex:1"><div><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#A9B4BC"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#A9B4BC"/></svg><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#A9B4BC"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#A9B4BC"/></svg><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#A9B4BC"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#A9B4BC"/></svg><br><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#C9B9A9"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#C9B9A9"/></svg><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#C9B9A9"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#C9B9A9"/></svg><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#C9B9A9"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#C9B9A9"/></svg></div><div style="font-size:32px;font-weight:700;margin-top:6px">みんなに向けた広告</div><div style="position:absolute;left:0;right:0;top:0;bottom:56px;display:flex;align-items:center;justify-content:center;font-size:150px;color:#7E9BB3;opacity:.7;font-weight:900">×</div></div><div data-t="{t(74.48)}" style="background:#fff;border:3px solid #BA685C;border-radius:24px;padding:16px 20px;text-align:center;position:relative;flex:1"><div><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#F3B892"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#F3B892"/></svg></div><div style="font-size:40px;font-weight:900;color:#BA685C;margin-top:6px">18歳以下限定</div><div style="font-size:28px;font-weight:700">年齢でターゲットを決める</div></div></div>'],   # 例え：電車の脱毛広告（× と ○ の比較）
    [t(87.22),t(102.86),lab('POINT 01')+'<div class="hd"><em>誰の悩み</em>を解決するか</div>'
     +f'<div class="row" data-t="{t(87.22)}"><div class="mk">1</div><div class="tag">SNSも <span class="k">届ける相手</span> を決める</div></div>'
     +f'<div class="row" data-t="{t(95.40)}"><div class="mk">2</div><div class="tag"><span class="k">どんな悩み</span>を解決するかまで</div></div>'
     +f'<div class="note" data-t="{t(98.76)}">→ 届ける価値が伝わりやすくなる</div>'],
    [t(110.10),t(135.30),lab('POINT 02')+'<div class="hd">強みを<em>明確に</em></div>'
     +f'<div class="row" data-t="{t(112.42)}"><div class="mk">1</div><div class="tag">前職：看護師 → <span class="k">医療系</span></div></div>'
     +f'<div class="row" data-t="{t(119.26)}"><div class="mk">2</div><div class="tag">掛け合わせ：<span class="k">デザイン×SNS</span></div></div>'
     +f'<div class="note" data-t="{t(128.96)}">まだなければ「特化したいこと」を決める</div>'],
    [t(140.90),t(195.24),lab('POINT 03')+'<div class="hd"><em>ゴール</em>から設計する</div>'
     +f'<div class="row" data-t="{t(143.62)}"><div class="mk c">1</div><div class="tag">反応やフォロワー数を追う</div></div>'
     +f'<div class="row" data-t="{t(156.28)}"><div class="mk">2</div><div class="tag">ゴール：<span class="k">DMでお問い合わせ</span></div></div>'
     +f'<div class="note" data-t="{t(167.32)}">投稿もプロフィールも、ゴールにつなげる</div>'],
    [t(199.54),t(205.30),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="bonus.jpg" data-t="{t(199.54)}"></div>'],
    [t(205.30),DUR,'<div class="lab">—— ✦ HOW TO GET ✦ ——</div><div class="hd">プロフィールの<em>リンク</em>から</div>'
     +f'<div class="prof" data-t="{t(205.30)}"><img src="prof_top.jpg" style="border-radius:12px 12px 0 0"><img src="prof_bot.jpg" style="border-radius:0 0 12px 12px"><div class="hl" data-t="{t(207.04)}"></div></div>'],
    ]
BROLL = [
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 2, 'from': 28.51, 'to': 33.87},    # 最初の1か月はいいね数件 → 考え込む
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 1, 'from': 33.87, 'to': 38.23},    # アドバイスをもらって → ノートに書き込む
    {'clip': B + '/1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS.MOV', 'ss': 0, 'from': 38.23, 'to': 46.50},    # フォロワー1万人 → 紅茶とPC（ひと息）
]
ZOOM = [{'from': 14.34, 'to': 17.32, 'scale': 1.15}]   # 「でもちょっと待ってください」
SPEED_FROM = [(195.1, 1.16)]   # 特典案内（公式LINE〜）は 1.16倍

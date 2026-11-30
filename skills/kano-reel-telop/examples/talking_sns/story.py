# 「SNS発信を始める前に決める3つ」（元動画 c.mp4 の秒）
B = 'broll'
LAG = 0.1
CAPS = [
(5.79,'j',"SNSを始めたのに","いいねが数件","しかつかない","c"),
(9.01,'j',"もう","やめようかな","って思っていませんか？","c vt"),   # 縦書きでマイナスを強調
(14.34,'j',"でも","ちょっと待って","ください","y"),
(17.32,'j',"SNSをやめる前に","試してほしいこと","が3つあります","p",23.12),   # 言い直しの後の「試して」で出す
(28.51,'j',"私も最初の1か月は","閲覧数100未満","でした","c"),
(33.87,'j',"そこで伸びている人に","アドバイス","をもらって","n"),
(38.23,'s',"やり方を変えたことで",""),
(41.28,'s',"フォロワーは<em>1万人以上</em>を<br>実現できたんです",""),
(46.50,'j',"もし私が今 ゼロから始めるなら","この3つ","を先に決めます","p"),
(51.86,'s',"まず1つ目は<br><em>誰のどんな悩みを解決するか</em>",""),
(64.72,'s',"例えば電車の脱毛広告",""),
(71.86,'s',"車内にはいろんな客層の方が<br>乗り合わせるので",""),
(74.48,'s',"「18歳以下限定」のように",""),
(80.96,'s',"<em>年齢層でターゲット</em>が<br>しっかり決められていた方が",""),
(84.18,'s',"見られやすくなるんです",""),
(87.22,'s',"SNSも同じで<br>誰に届けるかが曖昧だと",""),
(90.42,'s',"事業者の方が自分ごととして<br>受け取れず",""),
(93.18,'s',"投稿が<em>スルー</em>されてしまうんですよね","c"),
(95.40,'s',"さらにどんな悩みを解決するかまで<br>明確にすると",""),
(98.76,'s',"発信で届ける<em>価値が伝わりやすく</em><br>なります",""),
(102.86,'j',"2つ目は","強み","を明確にすること","n"),
(112.42,'s',"1つ目は<em>前職</em>",""),
(114.02,'s',"看護師なら<em>医療系のデザイン</em>",""),
(116.34,'s',"保育士なら<em>子ども向けのデザイン</em>に<br>生かせます",""),
(119.26,'s',"もう1つは<em>掛け合わせ</em>",""),
(124.74,'s',"デザイン×〇〇の専門性の<br>掛け合わせが<em>強み</em>になります",""),
(128.96,'s',"まだ強みがない場合は",""),
(130.54,'s',"<em>これから特化したいこと</em>を決めて<br>アカウントを設計するのがおすすめです",""),
(135.30,'j',"3つ目は お客さんを誘導したい","ゴール","を決めること","n"),
(148.90,'s',"実は<em>売れる投稿と伸びる投稿</em>は<br>同じとは限らないんです",""),
(153.62,'s',"例えばインスタのDMで<br>お問い合わせをいただき",""),
(156.28,'s',"案件を依頼してもらうことが<br><em>ゴール</em>なら",""),
(167.32,'s',"投稿の最後のページで<br>デザインのご案内をして",""),
(169.88,'s',"「お問い合わせはDMへ」とつなげる",""),
(171.80,'s',"プロフィールに<em>予約状況</em>を<br>書いておくといったように",""),
(175.12,'s',"すべての行動が<br>そのゴールに結びつくように",""),
(178.20,'s',"設計することが大事です",""),
(195.24,'s',"公式LINEでは",""),
(199.6,'s',"「<em>デザイン×SNS集客×AI</em><br>完全スターターパック」",""),
(203.4,'s',"<em>16大特典</em>をプレゼントしています",""),
(205.30,'s',"配布が終わる前に<br>プロフィールのリンクから",""),
(208.28,'s',"今のうちに受け取ってください",""),
]
def CARDS(t, nextj, lab, DUR):
    return [
    # フォロワー1万人以上：最後に案内するプロフィール画面と同じ画像で、フォロワー数を丸枠で強調
    [t(38.23),t(46.50),lab('FOLLOWER')+'<div class="hd">フォロワー<em>1万人以上</em></div>'
     +f'<div class="prof" data-t="{t(38.23)}" style="margin-top:10px"><img src="prof_top.jpg" style="border-radius:12px"><div class="hl" data-t="{t(41.28)}" style="left:42%;top:36%;width:27%;height:56%;right:auto;bottom:auto;border-radius:50%;border:6px solid #BA685C"></div></div>'],
    [t(51.86),t(64.72),lab('POINT 01')+'<div class="hd"><em>誰の悩み</em>を解決するか</div>'
     +f'<div class="row" data-t="{t(52.9)}"><div class="mk">1</div><div class="tag">誰に届けるか</div></div>'
     +f'<div class="row" data-t="{t(53.3)}"><div class="mk">2</div><div class="tag">どんな悩みを解決するか</div></div>'],
    [t(64.72),t(87.22),lab('EXAMPLE')+'<div class="hd">電車の<em>脱毛広告</em></div>'+f'<div style="display:flex;gap:22px;margin-top:6px"><div data-t="{t(66.54)}" style="background:#fff;border:3px solid #CFC4B8;border-radius:24px;padding:16px 20px;text-align:center;position:relative;flex:1"><div><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#A9B4BC"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#A9B4BC"/></svg><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#A9B4BC"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#A9B4BC"/></svg><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#A9B4BC"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#A9B4BC"/></svg><br><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#C9B9A9"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#C9B9A9"/></svg><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#C9B9A9"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#C9B9A9"/></svg><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#C9B9A9"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#C9B9A9"/></svg></div><div style="font-size:32px;font-weight:700;margin-top:6px">みんなに向けた広告</div><div style="position:absolute;left:0;right:0;top:0;bottom:56px;display:flex;align-items:center;justify-content:center;font-size:150px;color:#7E9BB3;opacity:.7;font-weight:900">×</div></div><div data-t="{t(74.48)}" style="background:#fff;border:3px solid #BA685C;border-radius:24px;padding:16px 20px;text-align:center;position:relative;flex:1"><div><svg width="34" viewBox="0 0 20 30" style="margin:0 2px"><circle cx="10" cy="7" r="6" fill="#F3B892"/><path d="M2 30 Q2 15 10 15 Q18 15 18 30Z" fill="#F3B892"/></svg></div><div style="font-size:40px;font-weight:900;color:#BA685C;margin-top:6px">18歳以下限定</div><div style="font-size:28px;font-weight:700">年齢でターゲットを決める</div></div></div>'],   # 例え：電車の脱毛広告（× と ○ の比較）
    [t(87.22),t(102.86),lab('POINT 01')+'<div class="hd"><em>誰の悩み</em>を解決するか</div>'
     +f'<div class="row" data-t="{t(87.22)}"><div class="mk">1</div><div class="tag">SNSも <span class="k">届ける相手</span> を決める</div></div>'
     +f'<div class="row" data-t="{t(95.40)}"><div class="mk">2</div><div class="tag"><span class="k">どんな悩み</span>を解決するかまで</div></div>'
     +f'<div class="note" data-t="{t(98.76)}">→ 届ける価値が伝わりやすくなる</div>'],
    [t(112.42),t(135.30),lab('POINT 02')+'<div class="hd">強みを<em>明確に</em></div>'
     +f'<div class="row" data-t="{t(112.42)}"><div class="mk">1</div><div class="tag">前職：看護師 → <span class="k">医療系</span></div></div>'
     +f'<div class="row" data-t="{t(119.26)}"><div class="mk">2</div><div class="tag">掛け合わせ：<span class="k">デザイン×SNS</span></div></div>'
     +f'<div class="note" data-t="{t(128.96)}">まだなければ「特化したいこと」を決める</div>'],
    [t(148.90),t(153.62),lab('POINT 03')+'<div class="hd"><em>ゴール</em>から設計する</div>'
     +f'<div class="row" data-t="{t(148.90)}"><div class="mk c">1</div><div class="tag">伸びる投稿 ≠ 売れる投稿</div></div>'
     +f'<div class="note" data-t="{t(151.32)}">→ 先にゴールを決めて、そこから逆算</div>'],
    # 例①：ゴール（DMでお問い合わせ→案件依頼）までの流れ
    [t(153.62),t(167.32),lab('EXAMPLE')+'<div class="hd">ゴールの<em>例</em></div><div class="flow">'
     +f'<div class="box" data-t="{t(153.9)}">インスタの投稿を見る</div><div class="ar" data-t="{t(154.9)}">▼</div>'
     +f'<div class="box" data-t="{t(155.0)}">DMでお問い合わせ</div><div class="ar" data-t="{t(156.2)}">▼</div>'
     +f'<div class="box hl" data-t="{t(156.28)}">案件を依頼してもらう ＝ ゴール</div></div>'],
    # 例②：投稿の最後のページでご案内
    [t(167.32),t(171.80),lab('EXAMPLE')+'<div class="hd">投稿の<em>最後のページ</em>で</div>'
     +'<div style="display:flex;gap:14px;justify-content:center;align-items:flex-end;margin-top:8px">'
     +''.join(f'<div data-t="{{t({167.4+k*0.25:.2f})}}" style="width:150px;height:190px;border-radius:14px;background:#EDE6DD;border:2px solid #CFC4B8;display:flex;align-items:center;justify-content:center;font-size:30px;color:#9A8A7A;font-weight:700">{k+1}</div>' for k in range(3))
     +f'<div data-t="{t(168.4)}" style="width:320px;height:250px;border-radius:18px;background:#fff;border:4px solid #BA685C;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;box-shadow:0 8px 20px rgba(60,40,30,.15)"><div style="font-size:30px;font-weight:900;color:#BA685C">デザインの<br>ご案内</div><div data-t="{t(169.88)}" style="background:#BA685C;color:#fff;border-radius:999px;padding:6px 20px;font-size:26px;font-weight:700;white-space:nowrap">お問い合わせはDMへ</div></div>'
     +'</div>'],
    # 例③：プロフィールに予約状況
    [t(171.80),t(175.12),lab('EXAMPLE')+'<div class="hd">プロフィールに<em>予約状況</em></div>'
     +'<div style="background:#fff;border:2px solid #CFC4B8;border-radius:22px;padding:22px 28px;margin-top:6px">'
     +'<div style="display:flex;align-items:center;gap:22px"><div style="width:96px;height:96px;border-radius:50%;background:linear-gradient(135deg,#F3B892,#BA685C)"></div><div style="flex:1"><div style="height:22px;width:60%;border-radius:11px;background:#E3DBD1"></div><div style="height:18px;width:85%;border-radius:9px;background:#EDE6DD;margin-top:12px"></div></div></div>'
     +f'<div data-t="{t(172.4)}" style="margin-top:18px;font-size:36px;font-weight:900"><span class="k">✦ 12月のご予約：残り2枠</span></div>'
     +'</div>'],
    # 例④：すべての行動をゴールへ
    [t(175.12),t(195.24),lab('EXAMPLE')+'<div class="hd">すべてを<em>ゴール</em>へ</div>'
     +'<div style="display:flex;gap:14px;justify-content:center;margin-top:4px">'
     +''.join(f'<div class="box" data-t="{{t({tt})}}" style="background:#fff;border:2px solid #CFC4B8;border-radius:16px;padding:12px 22px;font-size:34px;font-weight:700">{nm}</div>' for tt,nm in [(175.3,'投稿'),(175.9,'プロフィール'),(176.5,'ストーリー')])
     +'</div>'
     +f'<div data-t="{t(177.2)}" style="text-align:center;font-size:34px;color:#BA685C;line-height:1.2;margin:6px 0">▼</div>'
     +f'<div data-t="{t(177.4)}" style="margin:0 auto;width:70%;text-align:center;background:#BA685C;color:#fff;border-radius:16px;padding:12px;font-size:38px;font-weight:700">DMでお問い合わせ</div>'],
    [t(195.24),t(205.30),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="bonus.jpg" data-t="{t(195.24)}"></div>'],
    [t(205.30),DUR,'<div class="lab">—— ✦ HOW TO GET ✦ ——</div><div class="hd">プロフィールの<em>リンク</em>から</div>'
     +f'<div class="prof" data-t="{t(205.30)}"><img src="prof_top.jpg" style="border-radius:12px 12px 0 0"><img src="prof_bot.jpg" style="border-radius:0 0 12px 12px"><div class="hl" data-t="{t(207.04)}"></div></div>'],
    ]
BROLL = [
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': None, 'to': 9.01, 'dark': 0.65},    # 冒頭：いいねが数件 → 口元に手を当てて悩む（1コマ目から）
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 9.01, 'to': 14.34, 'dark': 1.0, 'heavy': True},   # もうやめようかな → ベランダで遠くを見つめる（黒フィルター濃いめ＋縦書き）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0.5, 'from': 28.51, 'to': 33.87},  # 最初の1か月は閲覧数100未満 → 机でPC作業
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 1, 'from': 33.87, 'to': 35.44},    # そこで伸びている人に → ノートに書き込む
    {'clip': B + '/upload_advice_notebook.MOV', 'ss': 0.5, 'from': 35.44, 'to': 38.23},    # 今回ご紹介するアドバイスをもらって → 本人から受け取った素材（ソファでノートに書き込む）
]
ZOOM = [{'from': 14.34, 'to': 17.32, 'scale': 1.15}]   # 「でもちょっと待ってください」
SPEED_FROM = [(195.1, 1.16)]   # 特典案内（公式LINE〜）は 1.16倍。この動画は本編も 1.16倍（本人指定。compose.py の引数 1.16）

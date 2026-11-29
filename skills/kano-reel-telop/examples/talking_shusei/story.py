# 「修正地獄を防ぐ契約前の3つの約束」の字幕・図解・イメージ動画（秒は元動画 b.mp4 の秒）
# 使い方は scripts/talking/timeline.py の説明を参照
B = 'broll'  # Drive のイメージ動画フォルダから落とした素材の置き場所（作業フォルダからの相対パス）

LAG = 0.1

CAPS=[
(2.15,'j',"時間や場所に","縛られない","働き方を実現するために","w"),
(5.6,'j',"在宅ワークを","実現したのに","","n"),
(7.4,"j","気づけば","深夜まで","パソコン作業をして","c vt"),
(11.6,"j","","<span class=\"tcy\">1</span>人ブラック企業","状態になっていませんか？","c vt"),
(20.5,"j","実はそれ","契約の前","に防げます","y"),
(23.6,"j","私は初案件のとき","<i>LP</i>1<i>件</i>1<i>万円</i>","で受けて","c"),
(26.7,'j',"修正が","20<i>回以上</i>","","c"),
(28.7,'j',"時給に直すと","100<i>円</i><i style='font-size:.53em'>以下</i>","でした","c"),
(35.05,'j',"今思えば、最初に","何も決めなかった","ことが原因だったんです","c"),
(49.42,'j',"もし私が今、","初めての案件","を受けるなら","n"),
(52.38,"j","契約前に","この3つ","を決めます","p"),
(56.0,'s',"1つ目は<em>修正の回数</em>",""),
(57.8,'s',"例えば「修正は2回まで、",""),
(59.3,'s',"それ以降は追加料金」と<br>先に伝えておくだけで",""),
(62.7,'s',"お互いに<em>迷わなくなります</em>",""),
(117.18,'j',"2つ目は","作業の範囲","です","n"),
(119.0,"s","文章の作成や写真の手配まで<br>含むのか",""),
(137.92,'s',"最初の取り決めとして",""),
(139.2,'s',"契約書に<em>デザイナーが対応する範囲</em>を<br>しっかり決めておくことが大切です",""),
(149.5,'j',"3つ目は","納期とやり取り","の方法です","n"),
(153.2,'s',"どのチャットで連絡を取るのか",""),
(174.6,'s',"「何時から何時までは<br>連絡が取りにくい」",""),
(177.9,'s',"と伝えておくことで",""),
(179.68,'s',"<em>クライアントの不安</em>を防げるので","c"),
(186.9,'s',"あらかじめ報告・相談<br>しておくことが重要です",""),
(205.75,'j',"公式LINEでは","デザイナーが<br>個人の力で","食べていくための","n"),
(208.7,'s',"「<em>デザイン×SNS集客×AI</em><br>完全スターターパック」",""),
(212.3,'s',"<em>16大特典</em>をプレゼントしています",""),
(215.0,'s',"配布が終わる前に、<br>プロフィールのリンクから",""),
(217.4,'s',"今のうちに受け取ってください",""),
]

def CARDS(t, nextj, lab, DUR):
    return [
    [t(56.0),nextj(56.0),lab('POINT 01')+'<div class="hd">約束① <em>修正の回数</em></div>'
     +f'<div class="row" data-t="{t(57.8)}"><div class="mk">1</div><div class="tag">修正は <span class="k">2回まで</span></div></div>'
     +f'<div class="row" data-t="{t(59.3)}"><div class="mk">2</div><div class="tag">3回目からは <span class="k">追加料金</span></div></div>'
     +f'<div class="note" data-t="{t(62.7)}">先に伝えるだけで、お互い迷わない</div>'],
    [t(119.0),nextj(119.0),lab('POINT 02')+'<div class="hd">約束② <em>作業の範囲</em></div>'
     +f'<div class="row" data-t="{t(119.2)}"><div class="mk">1</div><div class="tag">文章の作成</div></div>'
     +f'<div class="row" data-t="{t(120.4)}"><div class="mk">2</div><div class="tag">写真の手配</div></div>'
     +f'<div class="note" data-t="{t(139.2)}">→ 契約書に<span class="k">対応範囲</span>を明記</div>'],
    [t(153.2),nextj(153.2),lab('POINT 03')+'<div class="hd">約束③ <em>納期とやり取り</em></div>'
     +f'<div class="row" data-t="{t(153.3)}"><div class="mk">1</div><div class="tag">連絡に使うチャット</div></div>'
     +f'<div class="row" data-t="{t(174.6)}"><div class="mk">2</div><div class="tag">連絡が取りにくい時間</div></div>'
     +f'<div class="note" data-t="{t(179.68)}">クライアントの<span class="k">不安</span>を防げる</div>'],
    [t(208.7),t(215.0),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="bonus.jpg" data-t="{t(208.7)}"></div>'],
    [t(215.0),DUR,'<div class="lab">—— ✦ HOW TO GET ✦ ——</div><div class="hd">プロフィールの<em>リンク</em>から</div>'
     +f'<div class="prof" data-t="{t(215.0)}"><img src="prof_top.jpg" style="border-radius:12px 12px 0 0"><img src="prof_bot.jpg" style="border-radius:0 0 12px 12px"><div class="hl" data-t="{t(216.3)}"></div></div>'],
    ]

# イメージ動画：縦長の素材だけ使う。黒フィルター60%。from/to は字幕の元の秒
BROLL = [
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0.5, 'from': 7.4, 'to': 11.6},   # 気づけば深夜まで → ノートPCで作業
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 11.6, 'to': 20.5},    # 1人ブラック企業 → 口元に手
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0.3, 'from': 26.7, 'to': 28.7},  # 修正が20回以上 → ソファでPC
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 6, 'from': 28.7, 'to': 35.05},   # 時給100円以下 → 口元に手（6秒目から）
]
ZOOM = [{'from': 20.5, 'to': 23.6, 'scale': 1.15}]  # 「実はそれ 契約の前 に防げます」だけ少し拡大

SPEED_FROM = [(205.6, 1.16)]  # 「公式LINEでは…」の特典案内は 1.16倍（本編は compose.py の引数 1.14）

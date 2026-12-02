# 「メロジョイが人気の理由をデザイナー目線で解説」（元動画 m.mp4 の秒）
# 商品を見せる動画なので、ほとんど通常モード（顔と商品が大きく見える）。デザインに活かす例の所だけ図解カード
B = 'broll'
LAG = 0.1
CAPS = [
(0.46,'j',"今話題のスクイーズブランド","メロジョイ","ついに手に入りました","w vt"),
(4.70,'j',"実はこのメロジョイのスクイーズ","","毎日入荷しているのに","n vt"),
(9.92,'j',"","なかなか買えない","ほど人気なんです","w vt"),
(12.24,'j',"今日はその人気の理由を","デザイナー目線","で4つ解説します","p vt"),
(21.12,'j',"1つ目は つい集めたくなる","パッケージ","","n vt"),
(25.54,'j',"商品ごとにパッケージが違うので","","つい全部集めたくなっちゃうんですよね","n vt"),
(38.54,'j',"注意書きの紙まで","デザインや質感","にこだわっていて","w vt"),
(43.12,'j',"","","めちゃくちゃ可愛いんです","n vt"),
(49.80,'j',"注意書きの紙はラメが施されていて","思わず保存したくなる","色紙になってます","w vt"),
(68.20,'j',"街中でスクイーズは","","たくさん見かけますが","n vt"),
(70.96,'j',"中身が同じでも","見た目","で手に取ってもらえるかが変わります","n vt"),
(74.10,'j',"パッケージは","商品の第一印象","なんです","y vt"),
(82.22,'j',"2つ目は 触りたくなるまでの","体験設計","","n vt"),
(85.92,'j',"触っている動画が流れてくるだけで","","思わず触りたくなりますよね","n vt"),
(91.24,'j',"物があふれている今だからこそ","どう体験してもらうか","が大事なんです","y vt"),
(98.30,'s',"デザインでも 手に取った時に<br><em>心地いい質感の名刺</em>",""),
(102.18,'s',"動きで引き付ける<br><em>アニメーション付きのスライド</em>といったように",""),
(106.32,'s',"<em>体験まで</em>デザインに<br>取り入れることができます",""),
(111.26,'j',"3つ目は すぐには手に入らない","希少性","","n vt"),
(115.30,'j',"毎日12時に入荷されますが","","1つずつ手作業で仕上げているため","n vt"),
(120.38,'j',"","","入荷は少しずつなんです","n vt"),
(122.52,'j',"需要に生産が","追いついていない","んですよね","c vt"),
(125.42,'j',"この希少性は","デザインの仕事","にも活かせます","y vt"),
(128.42,'s',"例えばプロフィールやストーリーで",""),
(130.12,'s',"「11月 満枠」「12月 残り1枠」と<br>伝えるだけで",""),
(134.88,'s',"<em>依頼が来やすくなった</em><br>デザイナーもいます",""),
(137.84,'j',"4つ目の理由は","キャプション","に記載しています","p vt"),
]
def CARDS(t, nextj, lab, DUR):
    return [
    # 例：デザインでも「体験」を設計
    [t(98.30),t(111.26),lab('EXAMPLE')+'<div class="hd">デザインでも<em>体験</em>を設計</div>'
     +f'<div class="row" data-t="{t(99.6)}"><div class="mk">1</div><div class="tag">心地いい質感の <span class="k">名刺</span></div></div>'
     +f'<div class="row" data-t="{t(102.7)}"><div class="mk">2</div><div class="tag">アニメーション付きの <span class="k">スライド</span></div></div>'
     +f'<div class="note" data-t="{t(106.32)}">→ 見た目だけでなく、体験までデザインする</div>'],
    # 例：プロフィールで受ける枠を伝える（模型）
    [t(128.42),t(137.84),lab('EXAMPLE')+'<div class="hd">プロフィールで<em>枠</em>を伝える</div>'
     +'<div style="background:#fff;border:2px solid #CFC4B8;border-radius:22px;padding:20px 28px;margin-top:4px">'
     +'<div style="display:flex;align-items:center;gap:22px"><div style="width:90px;height:90px;border-radius:50%;background:linear-gradient(135deg,#F3B892,#BA685C)"></div><div style="flex:1"><div style="height:22px;width:60%;border-radius:11px;background:#E3DBD1"></div><div style="height:18px;width:85%;border-radius:9px;background:#EDE6DD;margin-top:12px"></div></div></div>'
     +f'<div data-t="{t(130.12)}" style="margin-top:16px;font-size:34px;font-weight:700;color:#7A746E">✦ 11月：満枠</div>'
     +f'<div data-t="{t(132.06)}" style="margin-top:6px;font-size:38px;font-weight:900"><span class="k">✦ 12月：残り1枠</span></div>'
     +'</div>'],
    ]
# 公式サイト（mellojoyjapan.com）の動画をイメージ動画に。横長は中央を縦に切り抜く
BROLL = [
    {'clip': B + '/mellojoy_official_1.mp4', 'ss': 0, 'from': 4.70, 'to': 9.92, 'dark': 0.3},     # 実はこのメロジョイのスクイーズ 毎日入荷 → 商品が並ぶ公式動画
    {'clip': B + '/mellojoy_official_4.mp4', 'ss': 30, 'from': 9.92, 'to': 12.24, 'dark': 0.3},   # なかなか買えないほど人気 → 棚に並ぶスクイーズ
    {'clip': B + '/mellojoy_official_1.mp4', 'ss': 7.5, 'from': 85.92, 'to': 91.24, 'dark': 0.3}, # 触っている動画が流れてくるだけで → スクイーズを握る手
    {'clip': B + '/mellojoy_official_3.mp4', 'ss': 18, 'from': 91.24, 'to': 96.7, 'dark': 0.3},   # 物があふれている今だからこそ どう体験 → 公式のアニメーション
    {'clip': B + '/mellojoy_official_2.mp4', 'ss': 10, 'from': 115.30, 'to': 122.52, 'dark': 0.3}, # 1つずつ手作業で仕上げている → 職人のキャラクターが手作業
    {'clip': B + '/mellojoy_official_4.mp4', 'ss': 30, 'from': 122.52, 'to': 125.42, 'dark': 0.3}, # 需要に生産が追いついていない → 棚
]
ZOOM = [{'from': 74.10, 'to': 76.95, 'scale': 1.15},   # 「パッケージは 商品の第一印象 なんです」
        ]

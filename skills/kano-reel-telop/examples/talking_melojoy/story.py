# 「メロジョイが人気の理由をデザイナー目線で解説」（元動画 m.mp4 の秒）
# 商品を見せる動画なので、ほとんど通常モード（顔と商品が大きく見える）。デザインに活かす例の所だけ図解カード
B = 'broll'
LAG = 0.1
CAPS = [
# v4：1シーンの文字数を少なく（長い所は言葉を省くか次のシーンへ）。強調語の箱はすべてメロジョイのピンク（ACCENT）。効果音 kiran は決め言葉（p）だけ
(0.46,'j',"今話題の","スクイーズブランド","",'n vt vtr bk'),
(2.64,'j',"","メロジョイ","ついに<br>手に入りました",'p vt vtr bk'),
(4.70,'j',"実はこの<br>スクイーズ","","",'n vt vtr'),
(8.50,'j',"毎日入荷<br>しているのに","","",'n vt vtr'),
(9.92,'j',"","なかなか買えない","ほど人気",'n vt vtr bk'),
(12.24,'j',"その人気の<br>理由を","","",'n vt vtr'),
(13.70,'j',"","デザイナー目線","で4つ解説",'p vt vtr bk'),
(21.12,'j',"01","集めたくなるパッケージ","","n head"),
(25.54,'j',"商品ごとに","パッケージが違う","",'n vt vtr bk'),
(30.14,'j',"つい全部","集めたくなる","",'n vt vtr bk'),
(38.54,'j',"注意書きの<br>紙まで","","",'n vt vtr'),
(41.02,'j',"","デザインや質感","にこだわり",'n vt vtr bk'),
(49.80,'j',"注意書きの<br>紙は","ラメ入り","",'n vt vtr bk'),
(54.02,'j',"思わず","保存したくなる","",'n vt vtr bk'),
(55.96,'j',"色紙に<br>なってます","","",'n vt vtr'),
(68.20,'j',"街中にあふれる<br>スクイーズ","","",'n vt vtr'),
(70.96,'j',"中身が同じでも","","",'n vt vtr'),
(71.98,'j',"","見た目","で手に取るかが<br>変わる",'n vt vtr bk'),
(74.10,'s',"パッケージは<em>商品の第一印象</em>",""),
(82.22,'j',"02","触りたくなる体験設計","","n head"),
(85.92,'j',"触る動画を<br>見るだけで","","",'n vt vtr'),
(88.98,'j',"思わず","触りたくなる","",'n vt vtr bk'),
(91.24,'j',"物があふれる<br>今だからこそ","","",'n vt vtr'),
(94.36,'j',"","どう体験してもらうか","が大事",'p vt vtr bk'),
(98.15,'s',"デザインでも<br><em>心地いい質感の名刺</em>",""),
(102.18,'s',"<em>アニメーション付きのスライド</em>など",""),
(107.9,'s',"<em>体験まで</em>デザインできる",""),
(111.26,'j',"03","手に入らない希少性","","n head"),
(115.30,'j',"毎日12時に入荷","","",'n vt vtr'),
(118.42,'j',"","1つずつ手作業","で仕上げるため",'n vt vtr bk'),
(120.38,'j',"入荷は少しずつ","","",'n vt vtr'),
(125.42,'j',"この希少性は","デザインの仕事","にも活かせる",'p vt vtr bk'),
(128.42,'s',"例えばプロフィールで",""),
(130.12,'s',"「12月 残り1枠」と<br>伝えるだけで",""),
(134.88,'s',"<em>依頼が来やすくなった</em><br>デザイナーも",""),
(137.84,'j',"4つ目の理由は","キャプション","に記載",'p vt vtr bk'),
]
def CARDS(t, nextj, lab, DUR):
    return [
    # 例：デザインでも「体験」を設計（名刺・スライドはイメージ素材で見せる）
    [t(98.15)-0.1,t(111.26),lab('EXAMPLE')+'<div class="hd">デザインでも<em>体験</em>を設計</div><div class="tiles">'
     +f'<div class="tile" data-t="{t(99.6)}"><div class="pic" style="background:radial-gradient(circle at 30% 20%,#FBE3EA,#F2C3D1)">'
     +'<div style="position:absolute;left:42px;top:22px;width:262px;height:156px;border-radius:10px;transform:rotate(-7deg);background:#FBF7F1;'
     +'background-image:repeating-linear-gradient(35deg,rgba(150,120,100,.05) 0 2px,transparent 2px 5px),repeating-linear-gradient(-55deg,rgba(150,120,100,.04) 0 1px,transparent 1px 4px);'
     +'box-shadow:0 14px 26px rgba(120,40,70,.28),0 2px 0 #fff inset">'
     +'<div style="position:absolute;left:26px;top:30px;font-family:Shippori Mincho B1;font-size:30px;font-weight:800;color:#E8336F;text-shadow:0 1px 0 #fff,0 -1px 0 rgba(120,30,60,.35)">Coco Design</div>'
     +'<div style="position:absolute;left:26px;top:80px;width:120px;height:8px;border-radius:4px;background:rgba(232,51,111,.35)"></div>'
     +'<div style="position:absolute;left:26px;top:100px;width:170px;height:8px;border-radius:4px;background:rgba(120,100,90,.25)"></div>'
     +'<div style="position:absolute;right:22px;bottom:20px;width:46px;height:46px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#F6C2D3 45%,#E8336F)"></div></div>'
     +'<div style="position:absolute;right:20px;bottom:10px;font-size:22px;font-weight:700;color:#C2386A">✦ 箔押し・厚紙</div></div>'
     +'<div class="cap">心地いい質感の<span class="k">名刺</span></div></div>'
     +f'<div class="tile" data-t="{t(102.7)}"><div class="pic" style="background:#2B2D33">'
     +'<div style="position:absolute;left:26px;top:16px;right:26px;height:176px;border-radius:8px;background:#fff;overflow:hidden">'
     +'<div style="height:40px;background:#E8336F;color:#fff;font-size:20px;font-weight:800;line-height:40px;padding-left:16px">SERVICE</div>'
     +''.join(f'<div data-t="{t(103.2)+0.35*k}" style="position:absolute;left:24px;bottom:22px;margin-left:{k*58}px;width:44px;height:{36+k*24}px;border-radius:6px 6px 0 0;background:{c}"></div>' for k,c in enumerate(['#F6C2D3','#F08BAE','#E8336F','#C2185B']))
     +f'<div data-t="{t(104.4)}" style="position:absolute;right:18px;top:62px;font-size:44px;color:#E8336F">✦</div>'
     +f'<div data-t="{t(104.6)}" style="position:absolute;right:22px;bottom:30px;width:130px;height:12px;border-radius:6px;background:#EDE3DB"></div></div>'
     +'<div style="position:absolute;left:0;right:0;bottom:6px;text-align:center;font-size:20px;color:#fff;opacity:.8">▶ 動きで引き付ける</div></div>'
     +'<div class="cap">アニメーション付きの<span class="k">スライド</span></div></div></div>'
     +f'<div class="note" data-t="{t(107.9)}">→ 見た目だけでなく、体験までデザインする</div>'],
    # パッケージは商品の第一印象 → メロジョイのパッケージを一覧（公式サイトが公開しているパッケージ画像）
    [t(74.10)-0.1,t(82.22),lab('PACKAGE')+'<div class="hd">メロジョイの<em>パッケージ</em></div>'
     +'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:18px">'
     +''.join(f'<div data-t="{t(74.10)+0.12*k}" style="aspect-ratio:1;border-radius:16px;overflow:hidden;background:#fff;box-shadow:0 6px 16px rgba(120,30,60,.18)"><img src="pko_{n}.png" style="width:100%;height:100%;object-fit:contain;display:block"></div>' for k,n in enumerate([1,2,3,4,5,6]))
     +'</div>'],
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
    {'clip': B + '/mellojoy_official_5.mp4', 'ss': 56.0, 'from': 68.20, 'to': 70.96, 'dark': 0.3},  # 街中にあふれるスクイーズ → たくさんのスクイーズが並ぶ
    {'clip': B + '/mellojoy_official_1.mp4', 'ss': 3.0, 'from': 70.96, 'to': 71.98, 'dark': 0.3},   # 中身が同じでも → 同じドーナツが2つ
    {'clip': B + '/mellojoy_official_1.mp4', 'ss': 5.8, 'from': 71.98, 'to': 74.10, 'dark': 0.3},   # 見た目で手に取るかが変わる → 見た目の可愛いスクイーズ
    {'clip': B + '/mellojoy_official_4.mp4', 'ss': 33.0, 'from': 91.24, 'to': 94.36, 'dark': 0.3},  # 物があふれる今だからこそ → 商品がぎっしり並ぶ売り場
    {'clip': B + '/mellojoy_official_1.mp4', 'ss': 10.3, 'from': 94.36, 'to': 96.7, 'dark': 0.3},   # どう体験してもらうか → スクイーズを手に取って握る
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 2.0, 'from': 125.42, 'to': 128.42},    # この希少性はデザインの仕事にも活かせる → パソコンで作業する本人
    {'clip': B + '/mellojoy_official_1.mp4', 'ss': 13.0, 'from': 25.54, 'to': 28.55, 'dark': 0.25},  # 商品ごとにパッケージが異なる → 公式動画のパッケージ
    {'clip': B + '/mellojoy_package_art.mp4', 'ss': 0, 'from': 28.55, 'to': 32.2, 'dark': 0.2},     # つい全部集めたくなる → 公式のパッケージ画像（ゆっくり拡大）
    {'clip': B + '/mellojoy_official_1.mp4', 'ss': 0, 'from': 4.70, 'to': 9.92, 'dark': 0.3},     # 実はこのメロジョイのスクイーズ 毎日入荷 → 商品が並ぶ公式動画
    {'clip': B + '/mellojoy_official_4.mp4', 'ss': 30, 'from': 9.92, 'to': 12.24, 'dark': 0.3},   # なかなか買えないほど人気 → 棚に並ぶスクイーズ
    {'clip': B + '/mellojoy_official_1.mp4', 'ss': 7.5, 'from': 85.92, 'to': 91.24, 'dark': 0.3}, # 触っている動画が流れてくるだけで → スクイーズを握る手
    {'clip': B + '/mellojoy_official_2.mp4', 'ss': 10, 'from': 115.30, 'to': 122.52, 'dark': 0.3}, # 1つずつ手作業で仕上げている → 職人のキャラクターが手作業
]
CAP_SCALE = 1.15  # v6：テロップを一回り大きく
VT_SCALE = 1.3    # v10：縦書きをさらに大きく（人物とテロップの間の余白が気になる）。小さい文字の長い文は <br> で2列に
VT_L_MAX = 145    # v12：「ラメ入り」「見た目」など短い強調文字を一回り小さく
VT_L_ADJ = -3     # v11：強調文字だけ 3px 小さく。強調文字は箱の中で2列にしない（1行）
ACCENT = '#E8336F'  # メロジョイのイメージカラー（このリールだけ）
SPOTS = [(38.54, 42.9, 463, 1300, 480),   # 注意書きの紙：丸枠で紙を見せ、ほかは淡いピンクで隠す
         (49.80, 56.9, 430, 1270, 470)]
ZOOM = []  # 拡大はしない（v6：肝心のスクイーズや紙が見切れると言われた）

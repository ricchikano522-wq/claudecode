# 「ちいかわが愛される理由」（元動画 k.mp4 の秒）。うさぎのスクイーズを持って話す → 拡大しない・顔と商品を見せる
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
def KC(w, bg, fg="#fff"): return f"<span class='kb' style='background:{bg};color:{fg}'>{w}</span>"   # 色を指定した強調の箱
CAPS = [
(0.86,'j',"あの映画化も<br>されて","","","n vt vtr"),
(2.60,'j',f"今世間を最も<br>{K('賑わせている')}","","","n vt vtr"),
(4.80,'j',f"{K('ちいかわ')}","","","n vt vtr"),
(6.98,'j',f"私も{K('うさぎ')}が<br>大好きなんですが","","","n vt vtr"),
(12.21,'j',"実はこの<br>ちいかわ","","","n vt vtr"),   # 無音を詰めた所に置くと消えるので声の頭に
(13.70,'j',"アンパンマン<br>クレヨンしんちゃん","","","n vt vtr"),   # 同列のキャラクター名は箱なし
(15.56,'j',"ドラえもん<br>ハローキティなど","","","n vt vtr"),
(18.16,'j',f"長く愛され続けてきた<br>{K('人気キャラクター')}と","","","n vt vtr"),
(22.34,'j',f"{K('共通点')}が<br>あるんです","","","n vt vtr"),
(24.84,'j',"それが","丸みのあるフォルム","","n head"),
(30.50,'j',f"ちいかわでおなじみの<br>{KC('ちいかわ','#F07AA0')}{KC('ハチワレ','#4F94D4')}{KC('うさぎ','#EDBF1F')}","","","n vt vtr"),
(33.35,'j',f"{K('人気キャラクター')}の<br>ほとんどが","","","n vt vtr"),
(35.41,'j',f"{K('丸み')}のあるフォルムで<br>描かれています","","","n vt vtr"),
(40.06,'s',"なぜ<em>丸みのあるデザイン</em>が<br>愛されるのかというと",""),
(43.28,'s',"丸いシルエットは<br><em>柔らかさ</em>や<em>温かみ</em>を感じられる形",""),
(48.58,'s',"<em>赤ちゃん</em>にも自然と好まれる形で",""),
(51.04,'s',"丸いパーツがたくさん使われている<br><em>アンパンマン</em>を",""),
(54.08,'s',"赤ちゃんが<em>好きになりやすい</em>のも<br>そのためだと言われています",""),
(59.30,'s',"これを<em>デザイン</em>に活かすと",""),
(63.85,'s',"子ども向けのデザインや<br><em>温かみ・親しみやすさ</em>を伝えたいときは",""),
(69.18,'s',"<em>丸みのあるシルエット</em>や<em>フォント</em>を使う",""),
(71.70,'s',"<em>角を丸くする</em>",""),
(72.94,'s',"<em>ウェーブ</em>を取り入れる",""),
(74.24,'s',"これだけで一気に<br><em>温かみのある親しみやすいデザイン</em>に",""),
(79.02,'s',"もっと<em>デザイン</em>について<br>深く学びたい方は",""),
(83.87,'s',"公式LINEで配布している",""),
(85.55,'s',"「<em>デザインセンスの教科書</em>」を含む",""),
(88.11,'s',"<em>16大特典</em>を",""),
(92.58,'s',"配布が終了する前に",""),
(90.89,'s',"プロフィールのリンクから",""),
(93.88,'s',"受け取ってみてください",""),
]
_box='background:#fff;border:3px solid #CFC4B8;border-radius:24px;padding:16px 20px;text-align:center;position:relative;flex:1'
_CIR='<svg viewBox="0 0 120 120" width="130" height="130"><circle cx="60" cy="60" r="44" fill="#FBE3EA" stroke="#BA685C" stroke-width="4"/><circle cx="46" cy="56" r="4" fill="#BA685C"/><circle cx="74" cy="56" r="4" fill="#BA685C"/><path d="M50 72 Q60 80 70 72" fill="none" stroke="#BA685C" stroke-width="4" stroke-linecap="round"/></svg>'
_SQ='<svg viewBox="0 0 120 120" width="130" height="130"><path d="M60 14 L106 60 L60 106 L14 60Z" fill="#E9EEF2" stroke="#9AA8B4" stroke-width="4" stroke-linejoin="miter"/></svg>'
_I1='<svg viewBox="0 0 90 70" width="124" height="96"><text x="45" y="54" text-anchor="middle" font-size="52" font-weight="900" fill="#BA685C" font-family="Zen Kaku Gothic New">あ</text><circle cx="45" cy="35" r="32" fill="none" stroke="#F0C9D3" stroke-width="3"/></svg>'
_I2='<svg viewBox="0 0 90 70" width="124" height="96"><rect x="8" y="10" width="74" height="50" rx="20" fill="#FBE3EA" stroke="#BA685C" stroke-width="4"/></svg>'
_I3='<svg viewBox="0 0 90 70" width="124" height="96"><path d="M6 40 Q18 18 30 40 T54 40 T78 40" fill="none" stroke="#BA685C" stroke-width="6" stroke-linecap="round"/></svg>'
_row='<div class="row" data-t="{t}" style="align-items:center"><div style="flex:none;margin-right:14px">{i}</div><div class="tag">{x}</div></div>'
def CARDS(t, nextj, lab, DUR):
    return [
    # なぜ丸みが愛されるのか（丸＝やわらかい・温かい／角＝かたい）
    [t(40.06),t(59.30),lab('WHY')+'<div class="hd">なぜ<em>丸み</em>が愛される？</div>'
     +'<div style="display:flex;gap:22px;margin-top:6px">'
     +f'<div data-t="{t(43.28)}" style="{_box.replace("#CFC4B8","#BA685C")}">{_CIR}<div style="font-size:32px;font-weight:700;color:#9A8A7A">丸い形</div><div style="font-size:36px;font-weight:900;color:#BA685C;margin-top:6px">やわらかい・温かい</div></div>'
     +f'<div data-t="{t(43.9)}" style="{_box}">{_SQ}<div style="font-size:32px;font-weight:700;color:#9A8A7A">角ばった形</div><div style="font-size:36px;font-weight:900;margin-top:6px">かたい・クール</div></div>'
     +'</div>'
     +f'<div class="note" data-t="{t(48.58)}">→ <em>赤ちゃん</em>にも自然と好まれる形</div>'],
    # デザインに活かすなら
    [t(59.30),t(79.02),lab('DESIGN TIPS')+'<div class="hd"><em>温かみ</em>を出すデザイン</div>'
     +_row.format(t=t(69.18),i=_I1,x='<span class="k">丸い</span>形・フォント')
     +_row.format(t=t(71.70),i=_I2,x='<span class="k">角を丸く</span>する')
     +_row.format(t=t(72.94),i=_I3,x='<span class="k">ウェーブ</span>を取り入れる')],
    # 特典
    [t(79.02),t(92.58),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="bonus.jpg" data-t="{t(79.02)}"></div>'],
    [t(92.58),DUR,'<div class="lab">—— ✦ HOW TO GET ✦ ——</div><div class="hd">プロフィールの<em>リンク</em>から</div>'
     +f'<div class="prof" data-t="{t(92.58)}"><img src="prof_top.jpg" style="border-radius:12px 12px 0 0"><img src="prof_bot.jpg" style="border-radius:0 0 12px 12px"><div class="hl" data-t="{t(90.89)}"></div></div>'],
    ]
# キャラクターの公式画像（本人が Drive に用意・出典は Drive の 出典.txt）。頭上の左上の空きに、テロップ1枚ごとに2体ずつ順に出す
_ROUND=('<svg viewBox="0 0 300 260" width="420" height="364">'
 '<ellipse cx="150" cy="150" rx="118" ry="100" fill="rgba(255,255,255,.92)"/>'
 '<ellipse cx="72" cy="62" rx="34" ry="30" fill="rgba(255,255,255,.92)"/><ellipse cx="228" cy="62" rx="34" ry="30" fill="rgba(255,255,255,.92)"/>'
 '<ellipse cx="108" cy="146" rx="9" ry="11" fill="#C92662"/><ellipse cx="192" cy="146" rx="9" ry="11" fill="#C92662"/>'
 '<path d="M136 172 Q150 184 164 172" fill="none" stroke="#C92662" stroke-width="7" stroke-linecap="round"/>'
 '<ellipse cx="86" cy="176" rx="18" ry="10" fill="#F6B5C8"/><ellipse cx="214" cy="176" rx="18" ry="10" fill="#F6B5C8"/></svg>')
NOTES = [(25.20, 30.50, _ROUND, 330, 760)]   # 「それが丸みのあるフォルム」の見出しの下に丸いシルエットのイラスト
C = 'chara/c_'
IMAGES = [
    (None, 6.98, 'chara/poster_r.png', 540, 1400, 700),   # 冒頭「あの映画化もされて…ちいかわ」→ 映画ちいかわのポスター（本人が用意）。顔の下に、周りの余白を残してさりげなく（角丸）
    (13.70, 15.56, C+'anpanman.png',   190, 430, 230),
    (14.60, 15.56, C+'shinchan.png',   430, 430, 220),
    (15.56, 18.16, C+'doraemon.png',   190, 430, 200),
    (16.42, 18.16, C+'hellokitty.png', 430, 430, 220),
    (31.64, 37.58, C+'chiikawa.png',   170, 430, 190),
    (32.32, 37.58, C+'hachiware.png',  355, 430, 190),
    (33.00, 37.58, C+'usagi.png',      540, 410, 170),
    (51.04, 57.80, C+'anpanman.png',   905, 1170, 230),   # 丸いパーツがたくさん使われているアンパンマン（下の窓の右上）
]
BROLL = [
    {'clip': B + '/baby_v.mp4', 'ss': 0, 'from': 51.04, 'to': 57.80, 'dark': 0},   # 丸いパーツがたくさん〜赤ちゃんが好きになりやすい〜と言われています → 赤ちゃんのフリー素材（解説の窓の中・アンパンマンの画像と一緒に）
]
SFX_SKIP = [40.06, 59.30]
SFX_EXTRA = [(40.06, 'pop'), (59.30, 'pop')]
SPEED_FROM = [(79.02, 1.18)]   # 特典案内（もっとデザインについて〜）も 1.18倍（v8 で本編も 1.18倍に。YouTube 版の切り落とし位置にも使う）
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

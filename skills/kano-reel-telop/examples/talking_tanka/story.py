# 「値下げしてしまう人が単価を上げる3つ」（元動画 u.mp4 の秒）
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
CAPS = [
(0.91,'j',f"{K('単価')}は<br>上げたいけど","","","n vt vtr"),
(2.50,'j',"","","","n"),                                   # 心の声（イラスト＋吹き出し）
(5.40,'j',f"値段を<br>{K('下げて')}しまっていませんか？","","","n vt vtr"),
(7.10,'j',"実は単価は","勇気だけでは<br>上がりません","","n mid mc"),
(10.61,'j',f"私もデザイナー<br>{K('1年目')}の頃に","","","n vt vtr"),
(12.80,'j',f"{K('単価15万')}で受けた<br>サイト案件を","","","n vt vtr"),
(14.90,'j',f"後から<br>依頼してくださった<br>{K('ディレクター')}の方に","","","n vt vtr"),
(19.93,'j',f"このクオリティ<br>だったら<br>{K('50万以上')}でも売れるよ","","","n vt vtr"),
(22.70,'j',f"と{K('言われた')}<br>ことがあります","","","n vt vtr"),
(24.30,'j',"実は値段を<br>決めていたのは","","","n vt vtr"),
(25.90,'j',f"スキルではなく<br>私の{K('自信のなさ')}","","","n vt vtr"),
(29.51,'s',"例えば<em>砂漠で売る水</em>と<br><em>コンビニで売る水</em>",""),
(32.30,'s',"同じ水でも<br>値段は変わりますよね",""),
(34.81,'s',"デザインも<br><em>誰にどう届けるか</em>で価値は変わります",""),
(38.30,'j',"もし私が今<br>単価を上げるなら","","","n vt vtr"),
(40.70,'j',f"この{K('3つ')}を<br>整えます","","","n vt vtr"),
(42.60,'j',"01","受ける基準を設けること","","n head"),
(45.96,'s',"私は<em>単価5万以下</em>の商品は",""),
(51.20,'s',"<em>単発では受けない</em>と決めてから",""),
(52.80,'s',"単価が<em>右肩上がり</em>になっていきました",""),
(56.00,'j',"02","その先の変化を伝えること","","n head"),
(59.30,'s',"クライアントが求めているのは",""),
(61.20,'s',"<em>デザインそのもの</em>ではなく",""),
(62.80,'s',"<em>予約が増える</em>・<em>リピーターが増える</em><br>といった具体的な変化",""),
(69.60,'j',"03","届ける相手を決めること","","n head"),
(91.73,'s',"<em>誰でもいい</em>から<br><em>この人にお願いしたい</em>に変わると",""),
(94.50,'s',"他の人と<em>比べられにくく</em>なります",""),
(97.50,'s',"「<em>検討します</em>」と<br>言われる機会が減ったり",""),
(102.50,'s',"見積もりを出した瞬間に<br><em>成約</em>する機会が増えていきます",""),
(79.70,'j',f"あなたがどんな<br>{K('見積もり')}を出しても","","","n vt vtr"),
(81.60,'j',f"その価格が<br>{K('価値')}に見合った<br>ものであれば","","","n vt vtr"),
(84.70,'j',f"お客様に<br>{K('選んで')}いただけるように","","","n vt vtr"),
(112.50,'j',f"{K('価値')}で<br>選ばれる方が","","","n vt vtr"),
(113.70,'j',f"ずっと{K('気持ちよく')}<br>働けます","","","n vt vtr"),
(118.10,'s',"公式LINEでは<br>案件で失敗しないための",""),
(120.80,'s',"「<em>案件単価表</em>」を含む",""),
(122.10,'s',"「<em>デザイン×SNS集客×AI</em><br>完全スターターパック」",""),
(125.80,'s',"<em>16大特典</em>をプレゼントしています",""),
(127.70,'s',"配布が終了する前に",""),
(131.50,'s',"今のうちに<br>プロフィールのリンクから",""),
(133.80,'s',"お受け取りください",""),
]
_box='background:#fff;border:3px solid #CFC4B8;border-radius:24px;padding:16px 20px;text-align:center;position:relative;flex:1'
# イラスト（線画・ブランドの落ち着いた色）
_DESERT=('<svg viewBox="0 0 120 120" width="150" height="150"><circle cx="88" cy="28" r="14" fill="#F3D9A8" stroke="#E9AE2E" stroke-width="3"/>'
 '<path d="M8 92 Q38 64 66 86 T116 82 V104 H8z" fill="#F3E3C8" stroke="#C9A97A" stroke-width="3"/>'
 '<rect x="44" y="42" width="20" height="40" rx="6" fill="#DCEBF2" stroke="#7E9BB3" stroke-width="3"/><rect x="49" y="34" width="10" height="9" rx="2" fill="#7E9BB3"/></svg>')
_STORE=('<svg viewBox="0 0 120 120" width="150" height="150"><rect x="16" y="40" width="88" height="62" rx="4" fill="#fff" stroke="#9A8A7A" stroke-width="3"/>'
 '<rect x="16" y="30" width="88" height="14" rx="3" fill="#E3D6CC" stroke="#9A8A7A" stroke-width="3"/>'
 '<path d="M26 58h68M26 74h68" stroke="#CFC4B8" stroke-width="3"/>'
 '<g fill="#DCEBF2" stroke="#7E9BB3" stroke-width="2.5"><rect x="30" y="47" width="8" height="11" rx="2"/><rect x="44" y="47" width="8" height="11" rx="2"/><rect x="58" y="47" width="8" height="11" rx="2"/><rect x="72" y="47" width="8" height="11" rx="2"/><rect x="30" y="63" width="8" height="11" rx="2"/><rect x="44" y="63" width="8" height="11" rx="2"/><rect x="58" y="63" width="8" height="11" rx="2"/></g>'
 '<rect x="50" y="80" width="20" height="22" fill="#F3EEE7" stroke="#9A8A7A" stroke-width="3"/></svg>')
_UP=('<svg viewBox="0 0 200 90" width="300" height="130"><path d="M10 80H190" stroke="#CFC4B8" stroke-width="3"/>'
 '<path d="M18 72 L60 60 L100 44 L140 30 L180 10" fill="none" stroke="#BA685C" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
 '<path d="M166 8 L182 9 L178 24" fill="none" stroke="#BA685C" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
# 左右のビフォーアフター（上が図解の資料デザイン）
_col='flex:1;background:#fff;border:3px solid {c};border-radius:22px;padding:0 0 22px;text-align:center;overflow:hidden'
_pill='background:{c};color:#fff;font-size:30px;font-weight:800;letter-spacing:.12em;padding:8px 0 10px'
_mk='width:84px;height:84px;margin:18px auto 10px;border-radius:50%;border:5px solid {c};color:{c};font-size:52px;font-weight:900;line-height:72px'
def _side(tm, c, label, mark, body):
    mk = f'<div style="{_mk.format(c=c)}">{mark}</div>' if mark else ''
    return (f'<div data-t="{tm}" style="{_col.format(c=c)}"><div style="{_pill.format(c=c)}">{label}</div>{mk}{body}</div>')
_ar='<div data-t="{}" style="align-self:center;font-size:44px;color:#BA685C;flex:none">▶</div>'
_bt='<div style="font-size:38px;font-weight:800;line-height:1.4;padding:0 10px">{}</div>'
def CARDS(t, nextj, lab, DUR):
    return [
    # 例え話：砂漠の水とコンビニの水
    [t(29.51),t(38.30),lab('EXAMPLE')+'<div class="hd">同じ水でも<em>値段</em>が変わる</div>'
     +'<div style="display:flex;gap:22px;margin-top:6px">'
     +f'<div data-t="{t(29.9)}" style="{_box.replace("#CFC4B8","#BA685C")}">{_DESERT}<div style="font-size:32px;font-weight:700;color:#9A8A7A">砂漠で売る水</div><div style="font-size:34px;font-weight:900;color:#BA685C;margin-top:8px">高くても売れる</div></div>'
     +f'<div data-t="{t(31.2)}" style="{_box}">{_STORE}<div style="font-size:32px;font-weight:700;color:#9A8A7A">コンビニで売る水</div><div style="font-size:34px;font-weight:900;margin-top:8px">いつもの値段</div></div>'
     +'</div>'
     +f'<div class="note" data-t="{t(34.81)}">→ デザインも <em>誰にどう届けるか</em> で価値が変わる</div>'],
    # 01 受ける基準
    [t(45.96),t(56.00),lab('POINT 01')+'<div class="hd"><em>受ける基準</em>を決める</div>'
     +f'<div class="row" data-t="{t(45.96)}"><div class="mk">1</div><div class="tag">単価5万円以下は <span class="k">単発では受けない</span></div></div>'
     +f'<div data-t="{t(52.80)}" style="text-align:center;margin-top:10px">{_UP}<div style="font-size:38px;font-weight:800;color:#BA685C">単価が右肩上がりに</div></div>'],
    # 02 ビフォーアフター：デザインそのもの → 具体的な変化
    [t(59.30),t(69.60),lab('BEFORE / AFTER')+'<div class="hd">お客さんが<em>求めている</em>もの</div>'
     +'<div style="display:flex;gap:16px">'
     +_side(t(61.20),'#9AA8B4','BEFORE','×',_bt.format('デザイン<br>そのもの'))
     +_ar.format(t(62.6))
     +_side(t(62.80),'#BA685C','AFTER','○',_bt.format('<span class="k">予約</span>が増える<br><span class="k">リピーター</span>が増える'))
     +'</div>'],
    # 03 ビフォーアフター：誰でもいい → この人にお願いしたい
    [t(91.73),t(97.50),lab('BEFORE / AFTER')+'<div class="hd">届ける相手を<em>決める</em>と</div>'
     +'<div style="display:flex;gap:16px">'
     +_side(t(91.9),'#9AA8B4','BEFORE','×',_bt.format('誰でもいい'))
     +_ar.format(t(92.7))
     +_side(t(92.8),'#BA685C','AFTER','○',_bt.format('この人に<br><span class="k">お願いしたい</span>'))
     +'</div>'
     +f'<div class="note" data-t="{t(94.50)}">→ 他の人と比べられにくくなる</div>'],
    [t(97.50),t(79.70),lab('POINT 03')+'<div class="hd">比べられないと<em>決まる</em></div>'
     +f'<div class="row" data-t="{t(97.50)}"><div class="mk c">↓</div><div class="tag">「検討します」が <span class="k">減る</span></div></div>'
     +f'<div class="row" data-t="{t(102.50)}"><div class="mk">↑</div><div class="tag">見積もりを出した瞬間に <span class="k">成約</span></div></div>'],
    # 特典（案件単価表の画像が届いたら、先に tanka.jpg を出す）
    [t(118.10),t(127.70),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="bonus.jpg" data-t="{t(118.10)}"></div>'],
    [t(127.70),DUR,'<div class="lab">—— ✦ HOW TO GET ✦ ——</div><div class="hd">プロフィールの<em>リンク</em>から</div>'
     +f'<div class="prof" data-t="{t(127.70)}"><img src="prof_top.jpg" style="border-radius:12px 12px 0 0"><img src="prof_bot.jpg" style="border-radius:0 0 12px 12px"><div class="hl" data-t="{t(132.5)}"></div></div>'],
    ]
BROLL = [
    {'clip': B + '/illust_worry.mp4', 'ss': 0, 'from': 2.50, 'to': 5.40, 'dark': 0, 'plain': True},   # 高いって思われたらどうしよう → 悩む女性のイラスト＋吹き出し
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 2.0, 'from': 5.40, 'to': 7.10},    # 値段を下げてしまっていませんか → ノートに書き込む
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 7.10, 'to': 10.61, 'dark': 0.6, 'heavy': True},  # 勇気だけでは上がりません → 口元に手を当てて悩む（暗く）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 10.61, 'to': 12.80},    # デザイナー1年目の頃 → パソコン作業
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0.3, 'from': 12.80, 'to': 14.90},  # 単価15万で受けたサイト案件 → ソファでPC
]
BUBBLES = [
    (2.50, 5.40, '高いって<br>思われたらどうしよう…', 80, 230, 'sq'),
]
SFX_SKIP = [29.51, 59.30, 91.73]                                  # 例え話・ビフォーアフターの出だしはドゥルルンではなく
SFX_EXTRA = [(29.51, 'pop'), (59.30, 'pop'), (91.73, 'pop')]      # ポピッ
SPEED_FROM = [(118.10, 1.18)]   # 特典案内（公式LINE〜）は 1.18倍（本編は 1.16倍）
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

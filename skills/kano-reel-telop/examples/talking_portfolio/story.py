# 「ポートフォリオを作り込む前にやること」（元動画 p.mp4 の秒）
B = 'broll'
LAG = 0.1
CAPS = [
(0.76,'j',"ポートフォリオを<br><span class='kb'>完璧に</span>仕上げてから","","","n vt vtr"),
(3.08,'j',"<span class='kb'>お仕事</span>を探そうと<br>していませんか？","","","n vt vtr"),
(5.16,'j',"実は<br>作り込む前に<br><span class='kb'>これ</span>をやらないと","","","n vt vtr"),
(8.24,'j',"","案件は<br>来ません","","n mid mc"),
(9.80,'j',"多くの人が<span class='kb'>勘違い</span><br>しているのは","","","n vt vtr"),
(11.86,'j',"ポートフォリオを<br>作り込めば<br><span class='kb'>受注できる</span>ということ","","","n vt vtr"),
(16.26,'j',"でも<span class='kb'>事業者</span>の方は","","","n vt vtr"),
(21.25,'j',"作品の一覧を見ても<br><span class='kb'>誰がいいか</span><br>判断しにくい","","","n vt vtr"),
(25.64,'j',"","","","n"),
(31.50,'s',"実際に知り合いの<br><em>美容サロンのオーナー</em>も",""),
(34.70,'s',"SNSでデザイナーを募集した時",""),
(37.26,'s',"ポートフォリオを見ても<br><em>誰に頼めば成果が出るか</em>",""),
(41.02,'s',"分からなかったと<br>おっしゃっていました",""),
(43.84,'s',"お客さんが<em>本当に求めている</em>のは",""),
(46.78,'s',"<em>クオリティの高いデザイン</em>ではなく",""),
(49.16,'s',"自分の<em>課題を解決してくれる人</em>なんです",""),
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
(89.40,'j',"","","","n"),
(96.16,'j',"そこで<br>大事なのが","モニター募集","","n vt vtr bk"),
(98.94,'s',"身近な事業者の方に<br>声をかけたり",""),
(101.20,'s',"知り合いから事業者の方を<br>紹介してもらったりして",""),
(104.00,'s',"まずは<em>少額から</em>でいいので",""),
(105.98,'s',"<em>実績を積み上げて</em>みてください",""),
(126.70,'s',"公式LINEでは デザイナーが<br>個人の力で食べていくための",""),
(129.94,'s',"「<em>デザイン×SNS集客×AI</em><br>完全スターターパック」",""),
(134.66,'s',"<em>16大特典</em>をプレゼントしています",""),
(137.16,'s',"配布が終わる前に<br>プロフィールのリンクから",""),
(139.82,'s',"受け取ってください",""),
]
_box='background:#fff;border:3px solid #CFC4B8;border-radius:24px;padding:16px 20px;text-align:center;position:relative;flex:1'
_X='<div style="position:absolute;right:14px;top:12px;width:58px;height:58px;border-radius:50%;background:#7E9BB3;color:#fff;font-size:40px;font-weight:900;line-height:56px">×</div>'
# イラスト（線画・ブランドの落ち着いた色）
_SCHOOL=('<svg viewBox="0 0 120 120" width="150" height="150"><rect x="26" y="12" width="62" height="88" rx="6" fill="#FBF8F3" stroke="#9A8A7A" stroke-width="3"/>'
 '<rect x="40" y="6" width="34" height="14" rx="4" fill="#CFC4B8"/>'
 '<path d="M38 36h38M38 50h38M38 64h30M38 78h22" stroke="#CFC4B8" stroke-width="4" stroke-linecap="round"/>'
 '<g transform="rotate(35 92 70)"><rect x="86" y="40" width="12" height="52" rx="2" fill="#E9C98B" stroke="#9A8A7A" stroke-width="3"/><path d="M86 92l6 12 6-12z" fill="#9A8A7A"/></g></svg>')
_SHOP=('<svg viewBox="0 0 120 120" width="150" height="150"><rect x="20" y="48" width="80" height="56" rx="4" fill="#fff" stroke="#BA685C" stroke-width="3"/>'
 '<path d="M14 30h92l-6 18H20z" fill="#F3D9D3" stroke="#BA685C" stroke-width="3"/><path d="M34 30l-4 18M52 30l-2 18M70 30l2 18M88 30l4 18" stroke="#BA685C" stroke-width="3"/>'
 '<rect x="30" y="62" width="26" height="42" rx="2" fill="#F3D9D3" stroke="#BA685C" stroke-width="3"/><rect x="64" y="62" width="26" height="20" rx="2" fill="#FBF8F3" stroke="#BA685C" stroke-width="3"/>'
 '<path d="M66 18l10-10 8 6 14-12" fill="none" stroke="#E9AE2E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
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
    # 例：知り合いの美容サロンのオーナー（流れ図）
    [t(31.50),t(43.84),lab('EXAMPLE')+'<div class="hd">美容サロンの<em>オーナー</em>の声</div><div class="flow">'
     +f'<div class="box" data-t="{t(34.70)}">SNSでデザイナーを募集</div><div class="ar" data-t="{t(37.2)}">▼</div>'
     +f'<div class="box" data-t="{t(37.26)}">ポートフォリオを見ても…</div><div class="ar" data-t="{t(39.0)}">▼</div>'
     +f'<div class="box hl" data-t="{t(39.08)}">誰に頼めば成果が出るか分からない</div></div>'],
    # ビフォーアフター：クオリティの高いデザイン → 課題を解決してくれる人
    [t(43.84),t(53.86),lab('BEFORE / AFTER')+'<div class="hd">お客さんが<em>求めている</em>もの</div>'
     +'<div style="display:flex;gap:16px">'
     +_side(t(46.78),'#9AA8B4','BEFORE','×',_bt.format('クオリティの高い<br>デザイン'))
     +_ar.format(t(49.0))
     +_side(t(49.16),'#BA685C','AFTER','○',_bt.format('自分の<span class="k">課題</span>を<br>解決してくれる人'))
     +'</div>'],
    # ビフォーアフター：クオリティだけ → 強み・実績
    [t(53.86),t(62.98),lab('BEFORE / AFTER')+'<div class="hd">伝えるべきは<em>強み</em>と<em>実績</em></div>'
     +'<div style="display:flex;gap:16px">'
     +_side(t(56.14),'#9AA8B4','BEFORE ×','',_bt.format('デザインの<br>クオリティだけ').replace('padding:0 10px','padding:30px 10px 0'))
     +_ar.format(t(58.8))
     +_side(t(58.96),'#BA685C','AFTER ○','',_bt.format('どんな<span class="k">強み</span>を<br>持っているか').replace('padding:0 10px','padding:16px 10px 0')
            +f'<div data-t="{t(61.32)}" style="margin:12px 16px 0;border-top:2px dashed #E3D6CC;padding-top:10px">'+_bt.format('どんな<span class="k">実績</span>が<br>あるか')+'</div>')
     +'</div>'],
    # 比較：スクールの課題・サンプル × ／ 実際の案件の作品 ○（イラスト付き）
    [t(62.98),t(89.40),lab('EXAMPLE')+'<div class="hd">載せる作品で<em>信頼</em>が変わる</div>'
     +'<div style="display:flex;gap:22px;margin-top:6px">'
     +f'<div data-t="{t(63.2)}" style="{_box}">{_SCHOOL}<div style="font-size:30px;font-weight:700;color:#9A8A7A">スクールの課題<br>サンプル</div><div style="font-size:32px;font-weight:700;margin-top:10px">選ばれにくい</div>{_X}</div>'
     +f'<div data-t="{t(68.86)}" style="{_box.replace("#CFC4B8","#BA685C")}">{_SHOP}<div style="font-size:30px;font-weight:700;color:#9A8A7A">実際の案件の作品</div><div style="font-size:30px;font-weight:900;color:#BA685C;margin-top:10px">＋ デザインのポイント<br>＋ 出た成果</div></div>'
     +'</div>'
     +f'<div class="note" data-t="{t(78.12)}">→ グッと安心してもらいやすくなる</div>'],
    [t(98.94),t(126.70),lab('POINT')+'<div class="hd"><em>モニター募集</em>で実績をつくる</div>'
     +f'<div class="row" data-t="{t(98.94)}"><div class="mk">1</div><div class="tag">身近な事業者に <span class="k">声をかける</span></div></div>'
     +f'<div class="row" data-t="{t(101.20)}"><div class="mk">2</div><div class="tag">知り合いに <span class="k">紹介してもらう</span></div></div>'
     +f'<div class="row" data-t="{t(104.00)}"><div class="mk">3</div><div class="tag">少額からでいいので <span class="k">実績を積む</span></div></div>'
     +f'<div class="note" data-t="{t(105.98)}">→ 信頼されるポートフォリオの材料に</div>'],
    [t(126.70),t(137.16),'<div style="margin:-12px -26px -16px">'+lab('PRESENT')+f'<img class="full" src="bonus.jpg" data-t="{t(126.70)}"></div>'],
    [t(137.16),DUR,'<div class="lab">—— ✦ HOW TO GET ✦ ——</div><div class="hd">プロフィールの<em>リンク</em>から</div>'
     +f'<div class="prof" data-t="{t(137.16)}"><img src="prof_top.jpg" style="border-radius:12px 12px 0 0"><img src="prof_bot.jpg" style="border-radius:0 0 12px 12px"><div class="hl" data-t="{t(138.9)}"></div></div>'],
    ]
BROLL = [   # v8：同じ素材が1.5秒以上続かないように切り替える
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0.3, 'from': None, 'to': 1.70},    # ポートフォリオを完璧に → ソファでPC（1コマ目から）
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 1.70, 'to': 3.08},      # 仕上げてから → パソコン作業（v9：紅茶を飲む素材は優雅すぎるので外す）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 2.0, 'from': 3.08, 'to': 4.20},    # お仕事を探そうと → ノートに書き込む
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 3.0, 'from': 4.20, 'to': 5.16},    # していませんか？ → ソファでPC（後半）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 8.24, 'to': 9.80, 'dark': 0.6, 'heavy': True},  # 案件は来ません → 口元に手を当てて悩む（暗く）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 6.0, 'from': 21.25, 'to': 22.90},  # 作品の一覧を見ても → PCの前で考え込む
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 3.0, 'from': 22.90, 'to': 24.30},  # 誰がいいか → パソコンを見る
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 10.0, 'from': 24.30, 'to': 25.64}, # 判断しにくい → PCの前で口元に手を当てて悩む（v9：ベランダはくつろいで見えるので外す）
    {'clip': B + '/illust_worry.mp4', 'ss': 0, 'from': 25.64, 'to': 30.5, 'dark': 0, 'plain': True},              # 本当に大丈夫？という不安 → 悩む女性のイラスト＋吹き出し
    {'clip': B + '/illust_worry.mp4', 'ss': 0, 'from': 89.3, 'to': 96.16, 'dark': 0, 'plain': True},             # どうやって実績を作るの？ → 悩む女性のイラスト＋吹き出し
]
BUBBLES = [
    (25.64, 30.5, 'この人に頼んで<br>本当に大丈夫…？', 188, 230, 'sq'),
    (89.3, 96.16, 'どうやって案件を<br>作ったらいいの…？', 152, 230, 'sq'),
]
ZOOM = [{'from': 5.16, 'to': 9.55, 'scale': 1.15}]   # 「実は作り込む前に これ をやらないと 案件は来ません」
SPEED_FROM = [(126.70, 1.16)]   # 特典案内（公式LINE〜）は 1.16倍
VT_SCALE = 1.3   # v3：縦書き右上（頭上とテロップの間の余白をなくす）
VT_L_MAX = 110   # v4：強調文字の大きさを「モニター募集」にそろえる
VT_L_ADJ = -3
SFX_GAIN = -5   # v6：効果音を5ほど小さく
VT_MX = 1000   # v7：長い列も文字を縮めない（全体の大きさをそろえる）
SFX_SKIP = [31.50, 43.84, 62.98]   # v9：美容サロン・お客さんが求めている のドゥルルン（scene）を外す／スクールの課題 は効果音なし
SFX_EXTRA = [(31.50, 'pop'), (43.84, 'pop')]   # v9：代わりにポピッ

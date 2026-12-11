# 「YESマンをやめてウィンウィンの案件を選ぶ」（元動画 y.mp4 の秒）。特典案内なし → リール版のみ
B = 'broll'
LAG = 0.1
def K(w): return f"<span class='kb'>{w}</span>"
CAPS = [
(0.43,'j',f"気が乗らない案件でも<br>{K('全部')}受けてませんか？","","","n vt vtr"),
(4.37,'j',f"実は{K('YESマン')}に<br>なりすぎる人ほど","","","n vt vtr"),
(6.47,'j',f"自分の{K('成長')}を<br>妨げています","","","c vt vtr"),
(9.41,'j',f"駆け出しの頃は<br>{K('いろんな案件')}に挑戦も大事","","","n vt vtr"),
(15.07,'j',f"でも実績を増やすから<br>{K('単価を上げる')}フェーズなら","","","n vt vtr"),
(20.95,'j',f"{K('NO')}と言える<br>勇気が必要です","","","y vt vtr"),
(23.09,'s',"私も以前 <em>新規事業</em>を立ち上げるお客様から",""),
(26.17,'s',"「予算が足りないので<br><em>価格を下げてほしい</em>」と相談されたことがあります",""),
(30.35,'s',"応援したい一心で<em>初回のみ</em>の条件で<br>値下げして提案しました",""),
(35.53,'s',"デザインには<em>大満足</em>いただけて<br>次のご依頼にもつながったのですが",""),
(40.05,'s',"そのとき<em>また価格を下げられないか</em>と<br>交渉されてしまったんです",""),
(44.57,'s',"このまま続けたら<br><em>自分の価値を下げていくだけ</em>になる",""),
(48.33,'s',"そう気づいて<br><em>断る勇気</em>を持つようになりました",""),
(52.51,'j',f"お客様の{K('力になりたい')}<br>気持ちは大事です","","","n vt vtr"),
(56.87,'j',f"でも{K('見合わない金額')}で<br>受けたりするなら","","","n vt vtr"),
(62.07,'j',f"いつか{K('限界')}が<br>来ます","","","c vt vtr"),
(64.45,'s',"今の私が大事にしているのは",""),
(66.87,'s',"お客様と<em>ウィンウィン</em>の関係でいること",""),
(69.75,'s',"<em>お客様を勝たせて</em> <em>自分も勝つ</em>",""),
(71.95,'s',"どちらにとっても<br><em>公平な取引</em>にすることを心がけています",""),
(76.03,'s',"意識を変えてからは<br><em>安売り交渉</em>されることもなくなり",""),
(79.87,'s',"価格以上の価値をお届けした時には",""),
(83.03,'s',"「<em>もっとお金を払わせてほしい</em>」と<br>言っていただけるようになったんです",""),
(88.75,'j',f"自分の行動が変わると<br>お客さんの{K('言動')}も変わる","","","n vt vtr"),
(97.66,'j',f"だからこそ<br>{K('これからの成長')}のために","","","n vt vtr"),
(110.49,'j',f"自分もお客様も<br>{K('ウィンウィン')}になれるように","","","y vt vtr"),
(119.81,'j',f"{K('提案')}していく<br>ことなんです","","","n vt vtr"),
]
_step = ('<div data-t="{t}" style="display:flex;align-items:center;gap:16px;margin:10px 0">'
         '<div style="flex:none;width:150px;text-align:center;background:{c};color:#fff;font-size:28px;font-weight:800;border-radius:999px;padding:6px 0 8px">{lab}</div>'
         '<div style="flex:1;background:#fff;border:2px solid var(--line);border-radius:18px;padding:12px 22px 14px;font-size:38px;font-weight:700">{body}</div></div>')
def CARDS(t, nextj, lab, DUR):
    return [
    # 私の経験：値下げの流れ
    [t(23.09), nextj(23.09), lab('MY STORY') + '<div class="hd"><em>値下げ</em>を受けた結果</div>'
     + _step.format(t=t(26.17), c='#9AA8B4', lab='相談', body='予算が足りないので <span class="k">下げてほしい</span>')
     + _step.format(t=t(30.35), c='#9AA8B4', lab='提案', body='<span class="k">初回のみ</span> の条件で値下げ')
     + _step.format(t=t(35.53), c='#9AA8B4', lab='結果', body='大満足で <span class="k">次のご依頼</span> へ')
     + _step.format(t=t(40.05), c='#7E9BB3', lab='でも', body='<span class="k">また値下げ</span> を交渉された')
     + f'<div class="note" data-t="{t(48.33)}">→ <span class="k">断る勇気</span> を持つように</div>'],
    # ウィンウィン
    [t(64.45), nextj(64.45), lab('NOW') + '<div class="hd"><em>ウィンウィン</em>の関係</div>'
     + '<div style="display:flex;gap:16px">'
     + f'<div data-t="{t(69.75)}" style="flex:1;background:#fff;border:3px solid #BA685C;border-radius:22px;padding:18px 10px;text-align:center"><div style="font-size:30px;color:#9A8A7A;font-weight:700">お客様を</div><div style="font-size:52px;font-weight:900;color:#BA685C">勝たせる</div></div>'
     + f'<div data-t="{t(70.73)}" style="flex:1;background:#fff;border:3px solid #BA685C;border-radius:22px;padding:18px 10px;text-align:center"><div style="font-size:30px;color:#9A8A7A;font-weight:700">自分も</div><div style="font-size:52px;font-weight:900;color:#BA685C">勝つ</div></div>'
     + '</div>'
     + f'<div class="row" data-t="{t(76.03)}"><div class="mk c">×</div><div class="tag"><span class="k">安売り交渉</span> がなくなった</div></div>'
     + f'<div class="row" data-t="{t(83.03)}"><div class="mk">○</div><div class="tag">「<span class="k">もっと払わせて</span>」と言われる</div></div>'],
    ]
_PILL = '<div class="pill" style="background:#CF6A8A;font-size:58px;padding:8px 30px 12px;box-shadow:0 0 0 4px #fff,0 6px 14px rgba(120,20,60,.25)">在宅歴6年</div>'
NOTES = [(None, 9.41, _PILL, 50, 1010)]   # 権威づけ：冒頭だけ胸元に「在宅歴6年」（控えめに）
BROLL = [   # v2：顔のままが10秒以上続かないように（1.2倍で最長9.3秒）
    {'clip': B + '/upload_advice_notebook.MOV', 'ss': 0, 'from': 9.41, 'to': 15.07},                               # 駆け出しの頃はいろんな案件に挑戦 → ソファでノートに書き込む
    {'clip': B + '/1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw.MOV', 'ss': 0, 'from': 26.17, 'to': 30.35, 'dark': 0.3},    # 価格を下げてほしいと相談された → PC作業（窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 0, 'from': 30.35, 'to': 35.53, 'dark': 0.3},    # 応援したい一心で値下げして提案 → ノートに書き込む（窓の中）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 8.8, 'from': 40.05, 'to': 44.57, 'dark': 0.3},  # また価格を下げられないかと交渉された → 額に手を当てて悩む（窓の中）
    {'clip': B + '/1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1.MOV', 'ss': 0, 'from': 48.33, 'to': 52.51, 'dark': 0.3},    # そう気づいて断る勇気を持つように → ベランダで遠くを見つめる（窓の中）
    {'clip': B + '/1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF.MOV', 'ss': 0, 'from': 56.87, 'to': 62.07, 'dark': 0.45},   # 見合わない金額で受けたりするなら → 口元に手を当てて悩む
    {'clip': B + '/1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y.MOV', 'ss': 0, 'from': 71.95, 'to': 76.03, 'dark': 0.3},    # 公平な取引を心がけています → ソファでPC（窓の中）
    {'clip': B + '/1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS.MOV', 'ss': 0, 'from': 76.03, 'to': 79.87, 'dark': 0.3},    # 安売り交渉されることもなくなり → ソファでひと息（窓の中）
    {'clip': B + '/1hbyfXE5IfhN1FM0tWtU4LxcPLRuzCZQK.MOV', 'ss': 0, 'from': 83.03, 'to': 88.75, 'dark': 0.3},    # もっとお金を払わせてほしい → 紅茶を注ぐ（窓の中）
    {'clip': B + '/1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq.MOV', 'ss': 6.0, 'from': 97.66, 'to': 110.49},              # だからこそこれからの成長のために → ノートに書き込む（別の場面）
]
BUBBLES = []
SFX_SKIP = []
SFX_EXTRA = [(23.09, 'pop'), (64.45, 'pop')]
VT_SCALE = 1.3; VT_L_MAX = 110; VT_L_ADJ = -3; VT_MX = 1000

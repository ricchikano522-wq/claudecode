# 顔出しの撮りっぱなし動画からショートを作る

「修正地獄を防ぐ契約前の3つの約束」（2026-11・完成版 v19）で本人が OK を出した作り方。
新しい動画はこの手順と `examples/talking_shusei/` を出発点にする。
**始める前に `references/feedback-log.md` の §1 と §2 を必ず読む。**

## 目次
1. 全体の流れ
2. 素材を受け取る
3. 文字起こしと構成
4. カット（cut.py）
5. 字幕・図解・イメージ動画（story.py → timeline.py）
6. 静止画で確かめる（preview.py）
7. 書き出す（compose.py）
8. デザインの数値
9. つまずいたこと

---

## 1. 全体の流れ

```
元動画 b.mp4（縦 1080×1920・30fps）
 ├ asr.py      … 文字起こし（単語ごとの秒）
 ├ cut.json    … 使う区間を決める（言い直し・カット指示を外す）
 ├ cut.py      → raw.mov（無音を詰め、口と声がぴったり合った素材）
 ├ story.py    … 字幕・図解・イメージ動画・拡大を「元動画の秒」で書く
 ├ timeline.py → data.js / enable.txt / inserts.json（カット後の秒に自動で直す）
 ├ preview.py  → 静止画で確認（数秒）
 └ compose.py  → 完成 mp4（イメージ動画→2モードの配置→テロップ→効果音→倍速 1.14／告知 1.2）
```

秒はすべて**元動画の秒**で書く。カットをやり直しても、story.py は書き直さなくてよい。

作業フォルダはスクラッチパッドに作り、`assets/talking/template.html` をコピーする。図解で使う画像（特典画像・プロフィールのスクショ）も同じフォルダに置く。

## 2. 素材を受け取る

- 元動画・台本・特典画像などは Google Drive で受け取ることが多い。Drive MCP で探し、`drive.usercontent.google.com` から落とす（環境のネットワーク許可が要る）
- **イメージ動画の素材**：Drive フォルダ `1II8e4vcQfGtkH5bR62EyoiBX1HNsbI5C`（48本）。**縦長（1080×1920 など）だけ使う**。横長は使わない
  - 使ったことのある縦長素材：`1AYkeJOHmW2nnU4UVA4lO1ZRQXVJyDeaw`（ノートPCで作業）、`1ded6tkw_cB-1AZvJoxlWaef_vMj7ONxF`（口元に手・考え込む）、`1RvbP9rWPMK3IngDxVGlEE5ayhzn0_m4y`（ソファでPC）
  - ほかの縦長：`1f46ciET-3H9caN9rwD5E9mABpF7HMet8` `1vyMDFRU0kj6qd5wSQv5qYyeBijNjWNR1` `1hbyfXE5IfhN1FM0tWtU4LxcPLRuzCZQK` `1ichNK_5WPbWk9-AwV-o2OaRpiLKwvu3O` `1Lu_KTRiHwbLXNlCbzoNV_88MrDSfwNJq` `1YxKpli69wrJ437uYjTA8Vc9cJ-X-zfMz` `1c7TmVZLb3BzoAdl_VnPWybyKmun_iSgg`（回転メタデータあり） `1ia-VXBkT3P17Vk-KEsLIXFKgtwbK8lxM` `1PyImA1XBXPnTgUvysccqA3SqdU6a2TuS`
  - 選ぶ時は各素材の1コマを並べた一覧を作り、言葉の内容に合うものを選ぶ
- **本人の映像を含む動画は GitHub に上げない**（`.gitignore` 済み）

## 3. 文字起こしと構成

```bash
ffmpeg -i b.mp4 -vn -ac 1 -ar 16000 asr/b.wav
python3 -I scripts/talking/asr.py <モデルのフォルダ(faster-whisper small)> asr asr/b.wav
```

- モデル取得は huggingface.co などのネットワーク許可が要る。PyAV が古いので wav を numpy で読んで渡している
- 文字起こしと台本を突き合わせ、**言い直し・噛み・言い淀み**の位置を全部洗い出す。文字起こしは噛みを拾わないことがあるので、波形（音量の dB）も見る
- 長さ：台本どおり全部入れるのが基本。長すぎる時は「この行を削ると◯秒」という案を出して本人に選んでもらう（今回は 1分30秒以内に、と言われた）

## 4. カット（cut.py）

```bash
python3 scripts/talking/cut.py <作業フォルダ>/cut.json <作業フォルダ>
```

- `ranges` に使う区間を並べる。区切りは「最後の語の終わり＋少し」「次の語の始め−少し」。小さい子音（ク・シャなど）は無音と判定されやすいので、切りたくない端には `"A"` / `"B"` を付けて指定秒のまま使う
- 区間の中の無音は自動で詰める（0.16秒超 → 約0.12秒）
- 噛みや言葉の切れ端（「しゃ写真」の「しゃ」、「だからこそ」の「そ」）は、該当部分の dB を 20〜25ms 刻みで見て音節の境目を探し、`seg_fix` で切る
- 出力 `raw.mov` を必ず耳で確かめる。特にカットの前後と、最後の30秒の口と声のずれ

## 5. 字幕・図解・イメージ動画（story.py → timeline.py）

`examples/talking_shusei/story.py` をコピーして書き換える。書き方は `scripts/talking/timeline.py` の先頭の説明。

```bash
python3 scripts/talking/timeline.py <作業フォルダ>/story.py <作業フォルダ>
```

**通常モード（顔が大きく映る）**：`'j'` の字幕
- 1つの字幕に「前の小さい文字・大きいキーワード・後ろの小さい文字」。キーワードは意味の芯になる言葉
- トーン：`w` 暖色（プラスの話）／`c` 寒色（マイナスの話・お金の損）／`y` 黄（いちばん大事な一言）／`p` 濃いピンク（「この3つ」など数の予告）／`n` 白
- 数字と単位：`20<i>回以上</i>` のように単位を `<i>` で囲むと小さくなる（数字だけ大きく）
- 縦書き：トーンに ` vt` を足す（例 `'c vt'`）。イメージ動画の場面で、画面の右に縦に出す。キーワードは1文字ずつ上から落ちる。「1人」の数字は `<span class="tcy">1</span>` で縦中横
- 2行のキーワードは `<br>` で区切る（自動で 124px に下がる）

**解説モード（上に図解・下に動画の窓）**：`'s'` の字幕と `CARDS`
- 字幕は1行ずつ白い枠。意味の切れ目で `<br>` を入れる（自動の折り返しは変な所で切れることがある）
- 図解カードの中身：ラベル（POINT 01）→ 明朝の見出し → 番号マーカー付きの行（`data-t` で話に合わせて1行ずつ出る）→ まとめの一言（`.note`、キーワードは `.k` でマーカー）
- 図解の終わりは `nextj(...)`（次の通常字幕が出る瞬間）にする
- 告知：特典画像は `<img class="full" src="bonus.jpg">`、プロフィールは `.prof`（上下2枚のスクショ＋URL行の強調枠 `.hl`）

**イメージ動画・拡大**：`BROLL` と `ZOOM`
- 「状況を想像させたい所」（深夜まで作業・1人ブラック企業・修正20回・時給100円）に入れる。顔の場面が長く続く所の変化づけにもなる
- `from` / `to` はその字幕の元の秒をそのまま書く → 字幕の切り替わりとぴったり合う
- 黒フィルター 60% は自動でかかる（白い字幕が読める明るさ）
- 決めゼリフの場面だけ `ZOOM` で 1.15倍

timeline.py は「図解の外に解説字幕がある」「図解の中に通常字幕がある」時に注意を出す。出たら story.py を直す。

## 6. 静止画で確かめる（preview.py）

```bash
python3 scripts/talking/preview.py <作業フォルダ> 1.5,9,12.5,31,42.3,70,77
```

- 通常字幕・縦書き・拡大・各図解（字幕が2行の瞬間）・特典・プロフィールの場面を選ぶ
- 本人に大きさや色の案を見せる時も、これで2〜3案を並べて送る（`template.html` をコピーして数値だけ変える）

## 7. 書き出す（compose.py）

```bash
python3 scripts/talking/compose.py <作業フォルダ> <出力.mp4> 1.14
```

- 倍速：本編 1.14倍。特典案内（公式LINE〜）は story.py の `SPEED_FROM = [(元の秒, 1.2)]` で 1.2倍
- 効果音：timeline.py が自動で sfx.json を作り、compose.py が声に重ねる。素材は Drive「効果音」フォルダ（`assets/talking/se.json`、初回に作業フォルダの se/ へ自動で落とす）。足す・外すは story.py の `SFX_EXTRA` / `SFX_SKIP`、全部外すなら `--no-sfx`

- 80秒で15〜20分。裏で走らせて待つ
- テロップや倍速だけ直す時：`template.html` / `data.js` を直したら全部やり直し。倍速だけなら `--skip-render` で数分
- 出力は `/home/user/claudecode/reel-sample/kano_short_<名前>_v<番号>.mp4`（`.gitignore` 済み）。版ごとに番号を上げて、前の版と見比べられるようにする

## 8. デザインの数値（template.html）

| 部品 | 値 |
|---|---|
| 背景 | `#F6F0E7` に 60px の方眼（くすみローズの線）＋ノイズ。`assets/talking/bg.html` |
| 通常：動画カード | 60,90 に 960×1707、角丸、細い外枠、四隅に✦（`over_n.png`） |
| 解説：動画の窓 | 90,960 に 900×960、上だけ角丸（`over_e.png`）。元動画は 900×1600 に縮めて上から320pxを切る |
| 解説：図解カード | left 60 / top 110 / 幅 960 / 高さ 580 以上、アイボリー、角丸22 |
| 通常字幕 | 白・900、影つき。小 76px（キーワードなしの時 80px）、大 160px（2行なら 124px）、単位 .66em。top 150 |
| 縦書き字幕 | 右 96px、小 72px、大 132px |
| 解説字幕 | 51px・700・`#4A4642`、行間 2.0、top 736、left/right 40。1行ずつ白い枠（padding 6/18/8、薄い影） |
| 色 | 暖 `#FFD9BE`／寒 `#B4D4EE`／黄 `#FFE27A`／ピンク `#FFAA92`／ローズ `#BA685C` |
| 書体 | 見出し：しっぽり明朝 B1、本文：Zen Kaku Gothic New、英字：Cormorant Garamond |

## 9. つまずいたこと

| 症状 | 原因と直し方 |
|---|---|
| 後ろに行くほど口と声がずれる | 区間ごとに AAC で書き出すと、つなぐたびに無音が足される。cut.py の方式（映像だけコマ数・音声は PCM）で作る |
| 語尾が切れる | 完成動画を切り直した。必ず元動画から cut.py で作り直す |
| 「ク」などの小さい子音が消える | 無音と判定された。`"A"`/`"B"` で端を固定するか `seg_fix` |
| 切り替わりで図解と字幕が数コマ重なる | 図解の開始を `t()`（字幕と同じ LAG 込み）にする |
| イメージ動画の直後に元映像がチラッと映る | 素材が短い → tpad で最後のコマを延ばす。次の素材とは0.05秒重ねる（compose.py 済み） |
| 倍速の切り替わりで音が変 | 切り替え位置を無音の中に置く。今は全体1.08倍なので起きない |
| ffmpeg をループで回すと止まる | 標準入力を食う。`-nostdin` を付ける |
| ディスクがいっぱい | 古い版の parts / frames を消す（作業が終わった版の中間ファイルは消してよい） |

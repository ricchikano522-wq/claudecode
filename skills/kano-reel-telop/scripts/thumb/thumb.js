// YouTube ショートのサムネイル（1080×1920）を書き出す
// 使い方: node thumb.js <spec.json> <出力フォルダ>
// spec.json: {"tdir": "assets/thumb/t.html と背景画像を置いたフォルダ",
//             "items": [{"name": "A", "bg": "背景画像.png", "lines": [[100, "上の段"], [150, "キーワード", "y"], [94, "下の段"]]}]}
//   lines の3つ目は色（y＝黄 #FFE27A／r＝ピンク #F0B3B5／bk＝黒い箱に黄色の文字（注意喚起）／なし＝白）
// 決まった見た目（AI動画のサムネで本人と詰めた値）:
//   文字の縁取りなし・淡いシャドウだけ／上の黒いグラデーションは不透明度0.55／文字の開始 top 80px
//   3段で上100px・キーワード150px・下94px（はみ出す時は脇役の段だけ小さく）
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), O = process.argv[3];
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1920}});
  await p.goto('file://' + path.resolve(spec.tdir) + '/t.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  // c='bk'：黒い箱に黄色の文字（注意喚起。お任せ「修正地獄の文字は黒枠に黄色にして注意喚起を」）
  const l = (px, h, c = '') => c === 'bk'
    ? `<span style="display:block;font-size:${px}px;line-height:1.13;white-space:nowrap;letter-spacing:-.02em;margin:.08em 0"><span style="display:inline-block;background:#26211E;color:#FFE27A;padding:.02em .28em .1em;border-radius:.14em;box-shadow:0 8px 24px rgba(20,12,8,.35)">${h}</span></span>`
    : `<span class="${c}" style="display:block;font-size:${px}px;line-height:1.13;white-space:nowrap;letter-spacing:-.02em">${h}</span>`;
  for (const it of spec.items) {
    const h = it.lines.map(x => l(x[0], x[1], x[2] || '')).join('');
    await p.evaluate(([bg, h]) => setT(bg, h, ''), [it.bg, h]);
    await p.evaluate(() => {
      const sh = document.getElementById('shade'); sh.style.height = '1150px'; sh.style.opacity = '.55';
      const c = document.getElementById('cap'); c.style.top = '80px';
      for (const e of [c, ...c.querySelectorAll('*')]) { e.style.webkitTextStroke = '0'; e.style.textShadow = '0 4px 20px rgba(40,25,20,.55),0 2px 6px rgba(40,25,20,.35)'; }
    });
    await p.evaluate(src => new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = src; }), it.bg);  // 背景画像の読み込みを待つ（ツール：1枚目が背景なしで書き出された）
    await p.waitForTimeout(300); await p.screenshot({path: `${O}/thumb_${it.name}.png`});
  }
  await b.close();
})();

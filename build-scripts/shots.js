const { chromium } = require('playwright');
const fs = require('fs');
const pages = [
  ['1-registration', 'p-registration', 'Registration page (/masterclass)'],
  ['2-order-bump', 'p-orderbump', 'Order bump page (/challenge)'],
  ['3-confirmation-bought', 'p-confirmation-bought', 'Confirmation page, bought the challenge (/welcome)'],
  ['4-confirmation-no-thanks', 'p-confirmation-nothanks', 'Confirmation page, said no thanks (/registered)']
];
const NAMES = { bar: 'Top bar', hero: 'Hero', 'form-top': 'Form heading', 'form-after': 'Under the form', learn: 'Timeline', 'proof-one': 'Client result', 'seat-sec': 'Seat or order card', ba: 'Who it is for', host: 'Host or note', logi: 'Event details', faq: 'FAQ', access: 'Challenge access', 'cmp-sec': 'Comparison table', 'after-order': 'No thanks link' };
(async () => {
  const b = await chromium.launch();
  const out = '/home/user/webinar-screenshots';
  for (const [dir, file, title] of pages) {
    fs.mkdirSync(`${out}/${dir}`, { recursive: true });
    const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
    await p.goto('file:///home/user/ghl-kit/blocks/' + file + '.html');
    await p.addStyleTag({ content: '.is-page .sr{opacity:1!important;transform:none!important;transition:none!important}.is-page .bar{position:relative!important}.is-page .bar-spacer{display:none!important}' });
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 70)); } window.scrollTo(0, 0); });
    await p.waitForTimeout(2200);
    await p.screenshot({ path: `${out}/${dir}/00-full-page.png`, fullPage: true });
    const els = await p.$$('body > .is-page > *');
    let n = 1;
    const outline = [`# ${title}`, '', 'All text below is placeholder copy, in page order. Section names are in [brackets].', ''];
    for (const el of els) {
      const box = await el.boundingBox();
      if (!box || box.height < 30) continue;
      const info = await el.evaluate((e, NAMES) => {
        const cls = (e.className || '').toString().split(' ');
        let name = 'Section';
        for (const k in NAMES) if (cls.includes(k)) { name = NAMES[k]; break; }
        if (e.tagName === 'FOOTER') name = 'Footer';
        if (name === 'Section' && /GoHighLevel|stand-in/i.test(e.textContent)) name = 'GoHighLevel form (stand-in)';
        return { name, text: e.innerText.replace(/\n{3,}/g, '\n\n').trim() };
      }, NAMES);
      const slug = info.name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
      await el.screenshot({ path: `${out}/${dir}/${String(n).padStart(2, '0')}-${slug}.png` });
      outline.push(`## ${n}. [${info.name}]`, '', info.text, '');
      n++;
    }
    fs.writeFileSync(`${out}/${dir}/copy-outline.md`, outline.join('\n'));
    console.log(dir, n - 1, 'sections');
    await p.close();
  }
  await b.close();
})();

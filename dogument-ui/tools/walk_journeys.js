const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const D = 'file://' + require('path').resolve(__dirname, '..') + '/';
  const b = await chromium.launch(); const p = await b.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  // Read journeys as shown on the Workflows page (what readers see)
  await p.goto(D + 'workflows.html');
  const journeys = await p.$$eval('section.flow', secs => secs.map(s => ({
    title: s.querySelector('h2').textContent,
    m: [...s.querySelectorAll('.step')].map(st => { const a = st.querySelector('a.lk.m'); return a ? a.getAttribute('href').split('#')[1] : null; }),
    w: [...s.querySelectorAll('.step')].map(st => { const a = st.querySelector('a.lk.w'); return a ? a.getAttribute('href').split('#')[1] : null; }),
  })));
  const dedupe = arr => arr.filter(x => x).filter((x, i, a) => i === 0 || a[i - 1] !== x);
  const results = [];
  for (const [page, key, container] of [['mobile.html', 'm', '.frame'], ['web.html', 'w', '.shot']]) {
    await p.goto(D + page);
    for (const j of journeys) {
      const expected = dedupe(j[key]);
      if (expected.length < 2) { results.push([j.title, key, 'ok (single step)']); continue; }
      // walk: from each expected step, the panel row for this journey must link "next" to the following expected step
      let ok = true, detail = '';
      for (let i = 0; i < expected.length - 1; i++) {
        const nexts = await p.evaluate(([id, title, cont]) => {
          const el = document.getElementById(id); if (!el) return null;
          const box = el.closest(cont);
          return [...box.querySelectorAll('.jrow')].filter(r => r.querySelector('b').textContent.replace(' · any order', '') === title)
            .map(r => { const a = [...r.querySelectorAll('a')].find(x => x.textContent.trim().endsWith('→')); return a ? a.getAttribute('href').split('#')[1] : null; });
        }, [expected[i], j.title, container]);
        if (!nexts || !nexts.includes(expected[i + 1])) { ok = false; detail = `${expected[i]} does not link next to ${expected[i + 1]} (has ${JSON.stringify(nexts)})`; break; }
      }
      results.push([j.title, key, ok ? 'ok (' + expected.join(' → ') + ')' : 'BROKEN: ' + detail]);
    }
  }
  const broken = results.filter(r => r[2].startsWith('BROKEN'));
  console.log('journeys on Workflows page:', journeys.length);
  console.log('walks checked:', results.length, 'broken:', broken.length);
  broken.forEach(r => console.log('  ', r.join(' | ')));
  results.filter(r => ['Remembrance', 'Mobility & recovery', 'Report a concern about a carer'].includes(r[0])).forEach(r => console.log('  ', r.join(' | ')));
  console.log('errors', errs);
  await b.close();
})();

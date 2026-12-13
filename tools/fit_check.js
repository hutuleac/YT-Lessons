// Finds text that overflows or gets cut off, on every slide of every deck and on every page.
// Serve the repo, open index.html, then run in the page:
//   () => import('/tools/fit_check.js').then(m => m.default())
// Returns {slides, problems}; problems must be empty.
export default async function () {
  const index = await (await fetch('/index.html')).text();
  const ids = [...new Set([...index.matchAll(/href="([\w-]+)-deck\.html"/g)].map(m => m[1]))];
  const frame = document.body.appendChild(document.createElement('iframe'));
  const open = url => new Promise(done => { frame.onload = done; frame.src = `/${url}?${Math.random()}`; });
  const problems = [];
  let slides = 0;
  for (const [w, h] of [[1440, 810], [1440, 900], [2200, 1100], [390, 844]]) {
    frame.style.cssText = `position:fixed;left:0;top:0;border:0;width:${w}px;height:${h}px`;
    for (const id of ids) {
      await open(`${id}-deck.html`);
      const doc = frame.contentDocument;
      await doc.fonts.ready;
      doc.documentElement.classList.remove('reveal'); // show every step
      if (doc.documentElement.scrollWidth > w) problems.push(`${w}px ${id} deck scrolls sideways`);
      doc.querySelectorAll('.slide').forEach((slide, i) => {
        slides++;
        const box = slide.getBoundingClientRect(), floor = slide.querySelector('.folio').getBoundingClientRect().top;
        const bad = [...slide.querySelectorAll('h1,h2,p,li,q,b,i,span,.src a,svg text')].filter(x => {
          // On phones a diagram scrolls inside its own plate, so its labels may sit outside the slide.
          if (x.closest('.folio,.frame') || (w < 500 && x.closest('.plate'))) return false;
          const r = x.getBoundingClientRect();
          if (!r.width) return false;
          const block = x.closest('.side,.words,.nums>div')?.getBoundingClientRect();
          return r.bottom > floor + 14 || r.top < box.top + 4 || r.right > box.right + 1 || r.left < box.left - 1
            || (block && (r.right > block.right + 1 || r.top < block.top - 1));
        });
        if (bad.length) problems.push(`${w}x${h} ${id} slide ${i + 1}: "${bad[0].textContent.trim().slice(0, 50)}"`);
      });
    }
  }
  for (const page of [...ids.map(id => `${id}.html`), 'index.html']) {
    await open(page);
    if (frame.contentDocument.documentElement.scrollWidth > 390) problems.push(`390px ${page} scrolls sideways`);
  }
  frame.remove();
  return { slides, problems };
}

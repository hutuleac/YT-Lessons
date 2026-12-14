// Keyboard and touch access. Serve the repo, open /index.html, then:
//   () => import('/tools/a11y_check.js').then(m => m.default())
// `problems` must be empty.
export default async function () {
  const problems = [];
  const index = await (await fetch('/index.html')).text();
  const ids = [...new Set([...index.matchAll(/href="([\w-]+)-deck\.html"/g)].map(m => m[1]))];
  const frame = document.body.appendChild(document.createElement('iframe'));
  frame.style.cssText = 'position:fixed;left:0;top:0;border:0;width:390px;height:844px';
  const open = url => new Promise(ok => { frame.onload = () => setTimeout(ok, 150); frame.src = url; });
  const key = (el, k) => el.dispatchEvent(new frame.contentWindow.KeyboardEvent('keydown', { key: k, bubbles: true, cancelable: true }));
  for (const id of ids) {
    await open(`/${id}.html`);
    let d = frame.contentDocument;
    if (!d.querySelector('main')) problems.push(`${id}: page has no <main>`);
    for (const p of d.querySelectorAll('.plate'))
      if (p.scrollWidth > p.clientWidth + 1 && p.tabIndex !== 0) { problems.push(`${id}: scrolling diagram not focusable`); break; }

    await open(`/${id}-deck.html`);
    d = frame.contentDocument;
    const root = d.documentElement, slides = [...d.querySelectorAll('.slide')];
    const overview = d.querySelector('button[data-act=overview]'), theme = d.querySelector('button[data-act=theme]');
    if (!overview || !theme) { problems.push(`${id}-deck: no overview/theme buttons`); continue; }
    const before = root.getAttribute('data-theme');
    const saved = localStorage.getItem('deck-theme');
    theme.click();
    if (root.getAttribute('data-theme') === before) problems.push(`${id}-deck: theme button does nothing`);
    saved === null ? localStorage.removeItem('deck-theme') : localStorage.setItem('deck-theme', saved);
    overview.click();
    if (slides.some(s => s.tabIndex !== 0 || !s.getAttribute('aria-label'))) problems.push(`${id}-deck: overview slides not focusable and named`);
    slides[2].focus();
    key(slides[2], 'Enter');
    if (root.classList.contains('overview')) problems.push(`${id}-deck: Enter does not open a slide`);
    if (slides.some(s => s.hasAttribute('tabindex'))) problems.push(`${id}-deck: slides stay focusable outside overview`);
  }
  frame.remove();
  return { lessons: ids.length, problems };
}

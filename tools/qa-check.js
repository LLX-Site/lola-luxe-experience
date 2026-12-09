// Layout QA for one page. Paste into the browser console (or run it with a browser tool) on each built page,
// at desktop (1440 and 1600 wide), tablet (768) and phone (375) widths. It returns the problems it finds.
// It catches: content spilling out of its section (e.g. a form running into the footer), large empty gaps
// under a section heading, sideways scrolling and broken images. It also lists each visible primary button
// and where it goes, so you can check the calls to action. It does not replace looking at screenshots.
(async () => {
  await new Promise(r => setTimeout(r, 1500));
  // scroll through once so lazy images and reveal animations settle
  for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); }
  scrollTo(0, 0);
  await new Promise(r => setTimeout(r, location.pathname.includes('inquiry') ? 3500 : 800)); // the HoneyBook form loads late
  const out = [];
  for (const s of document.querySelectorAll('main > section, footer')) {
    const r = s.getBoundingClientRect();
    for (const el of s.querySelectorAll('*')) {
      const cs = getComputedStyle(el);
      if (cs.position === 'fixed' || cs.visibility === 'hidden' || cs.display === 'none') continue;
      if (el.closest('.hero') && (cs.position === 'absolute' || el.classList.contains('hero__bg'))) continue;
      const e = el.getBoundingClientRect();
      if (e.width && e.height && e.bottom > r.bottom + 2) {
        out.push(`${s.id || s.className.split(' ')[0]}: ${el.tagName.toLowerCase()}.${String(el.className).split(' ')[0]} ${Math.round(e.bottom - r.bottom)}px past its section`);
        break;
      }
    }
  }
  for (const h of document.querySelectorAll('main .section-head')) {
    let n = h.nextElementSibling;
    while (n && !n.offsetHeight) n = n.nextElementSibling;
    if (!n) continue;
    const gap = n.getBoundingClientRect().top - h.getBoundingClientRect().bottom;
    if (gap > 140) out.push(`${h.closest('section').id || '?'}: ${Math.round(gap)}px empty gap under the heading`);
  }
  if (document.documentElement.scrollWidth > innerWidth + 1) out.push('sideways scrolling');
  const broken = [...document.images].filter(i => i.getAttribute('src') && i.complete && i.naturalWidth === 0).map(i => i.src.split('/').pop());
  if (broken.length) out.push('broken images: ' + broken.join(', '));
  const bar = document.querySelector('.actionbar a');
  const ctas = [...document.querySelectorAll('a.btn--primary')].filter(a => a.offsetParent && !a.closest('.actionbar'))
    .map(a => `${a.textContent.trim()} -> ${a.getAttribute('href')}`);
  return { page: location.pathname, width: innerWidth, issues: out.length ? out : 'none', ctas,
           phoneBar: bar ? `${bar.textContent.trim()} -> ${bar.getAttribute('href')}` : null };
})();

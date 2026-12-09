// Photo viewer for the portfolio galleries. Clicking a photo (a .pf-open button) opens it large.
// Previous and next arrows, the arrow keys and a swipe on phones move through every photo on the page.
// Escape, the close button or a click outside the photo closes it, and focus goes back to the photo.
const buttons = [...document.querySelectorAll('.pf-open')];
if (buttons.length) {
  const largest = img => {
    const set = (img.getAttribute('srcset') || '').split(',').map(s => s.trim().split(/\s+/))
      .map(([url, w]) => ({ url, w: parseInt(w, 10) || 0 })).sort((a, b) => b.w - a.w);
    return set.length ? set[0].url : img.currentSrc || img.src;
  };
  const photos = buttons.map(b => { const i = b.querySelector('img'); return { src: largest(i), alt: i.alt }; });

  const box = document.createElement('dialog');
  box.className = 'lightbox';
  box.setAttribute('aria-label', 'Photo viewer');
  box.tabIndex = -1; // focus the viewer itself on open, so no button shows a focus ring until the keyboard is used
  box.innerHTML = `
    <figure class="lightbox__stage"><img class="lightbox__img" alt=""><figcaption class="lightbox__cap"></figcaption></figure>
    <button class="lightbox__btn lightbox__close" type="button" aria-label="Close">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
    <button class="lightbox__btn lightbox__prev" type="button" aria-label="Previous photo">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
    <button class="lightbox__btn lightbox__next" type="button" aria-label="Next photo">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>
    <p class="lightbox__count" aria-live="polite"></p>`;
  document.body.append(box);
  const pic = box.querySelector('.lightbox__img');
  const cap = box.querySelector('.lightbox__cap');
  const count = box.querySelector('.lightbox__count');
  let at = 0;

  const show = i => {
    at = (i + photos.length) % photos.length;
    const p = photos[at];
    pic.src = p.src; pic.alt = p.alt; cap.textContent = p.alt;
    count.textContent = `${at + 1} of ${photos.length}`;
    // load the neighbours so the arrows feel instant
    [at - 1, at + 1].forEach(n => { const q = photos[(n + photos.length) % photos.length]; new Image().src = q.src; });
  };
  const open = i => { show(i); box.showModal(); box.focus(); document.documentElement.classList.add('lightbox-open'); };
  const close = () => box.close();

  buttons.forEach((b, i) => b.addEventListener('click', () => open(i)));
  box.querySelector('.lightbox__prev').addEventListener('click', () => show(at - 1));
  box.querySelector('.lightbox__next').addEventListener('click', () => show(at + 1));
  box.querySelector('.lightbox__close').addEventListener('click', close);
  box.addEventListener('close', () => { document.documentElement.classList.remove('lightbox-open'); buttons[at].focus(); });
  // a click on the dark backdrop (not the photo or a button) closes
  box.addEventListener('click', e => { if (e.target === box || e.target.classList.contains('lightbox__stage')) close(); });
  box.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') { e.preventDefault(); show(at - 1); }
    if (e.key === 'ArrowRight') { e.preventDefault(); show(at + 1); }
  });
  // swipe left or right on touch screens
  let x0 = null;
  box.addEventListener('touchstart', e => { x0 = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  box.addEventListener('touchend', e => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 40) show(at + (dx < 0 ? 1 : -1));
  });
}

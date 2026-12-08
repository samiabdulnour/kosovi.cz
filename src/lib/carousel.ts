// A row that scrolls sideways, paged by its visible width with two arrows;
// each arrow stays hidden while the row has nothing more that way, and both
// while it all fits (the root gets `data-scrolls` while it does not). Used by
// the green bands of pieces and by a product's further photos below 60rem.
// The root holds `[data-track]`, `[data-prev]` and `[data-next]`.
export function carousel(root: HTMLElement) {
  const track = root.querySelector<HTMLElement>('[data-track]');
  const prev = root.querySelector<HTMLButtonElement>('[data-prev]');
  const next = root.querySelector<HTMLButtonElement>('[data-next]');
  if (!track || !prev || !next) return;
  const smooth = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  const page = () => track.clientWidth + (parseFloat(getComputedStyle(track).columnGap) || 0);
  const update = () => {
    const max = track.scrollWidth - track.clientWidth;
    root.toggleAttribute('data-scrolls', max > 1);
    prev.disabled = track.scrollLeft <= 1;
    next.disabled = track.scrollLeft >= max - 1;
  };
  prev.addEventListener('click', () => track.scrollBy({ left: -page(), behavior: smooth ? 'smooth' : 'auto' }));
  next.addEventListener('click', () => track.scrollBy({ left: page(), behavior: smooth ? 'smooth' : 'auto' }));
  track.addEventListener('scroll', update, { passive: true });
  addEventListener('resize', update);
  update();
}

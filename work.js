// Portfolio: tiles use assets/photos/work/<file> when it exists; filter chips; lightbox.
const tiles = [...document.querySelectorAll('.w')];
tiles.forEach((t) => {
  const img = new Image();
  img.onload = () => { t.style.backgroundImage = `url(${t.dataset.src})`; t.classList.add('has-photo'); t.tabIndex = 0; t.setAttribute('role', 'button'); };
  img.src = t.dataset.src;
});

const grid = document.getElementById('wgrid');
const empty = document.getElementById('wempty');
let cur = 'all';
document.querySelectorAll('.chip').forEach((c) => c.addEventListener('click', () => {
  document.querySelectorAll('.chip').forEach((x) => x.classList.remove('is-on'));
  c.classList.add('is-on');
  cur = c.dataset.filter;
  let n = 0;
  tiles.forEach((t) => { const show = cur === 'all' || t.dataset.cat === cur; t.hidden = !show; if (show) n++; });
  empty.hidden = n > 0;
}));

// Lightbox
const lb = document.getElementById('lb'), lbi = document.getElementById('lbi'), lbc = document.getElementById('lbc');
let list = [], idx = 0;
const show = () => { const t = list[idx]; lbi.src = t.dataset.src; lbi.alt = t.dataset.title; lbc.textContent = `${t.querySelector('b').textContent} · ${t.dataset.title}`; };
const open = (t) => { list = tiles.filter((x) => !x.hidden && x.classList.contains('has-photo')); idx = list.indexOf(t); lb.hidden = false; document.body.style.overflow = 'hidden'; show(); document.getElementById('lbx').focus(); };
const close = () => { lb.hidden = true; document.body.style.overflow = ''; };
const step = (d) => { idx = (idx + d + list.length) % list.length; show(); };
grid.addEventListener('click', (e) => { const t = e.target.closest('.w.has-photo'); if (t) open(t); });
grid.addEventListener('keydown', (e) => { if ((e.key === 'Enter' || e.key === ' ') && e.target.classList.contains('has-photo')) { e.preventDefault(); open(e.target); } });
document.getElementById('lbx').onclick = close;
document.getElementById('lbp').onclick = () => step(-1);
document.getElementById('lbn').onclick = () => step(1);
lb.addEventListener('click', (e) => { if (e.target === lb) close(); });
addEventListener('keydown', (e) => { if (lb.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') step(-1); if (e.key === 'ArrowRight') step(1); });

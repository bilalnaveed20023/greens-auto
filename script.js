// Sticky nav background
const nav = document.getElementById('nav');
const onScroll = () => nav.classList.toggle('is-solid', window.scrollY > 24);
onScroll();
addEventListener('scroll', onScroll, { passive: true });

// Reveal on scroll
const io = new IntersectionObserver((entries) => {
  entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
}, { threshold: 0.12 });
document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

// Photos: use real files from assets/photos/ if present, else keep the styled placeholder
document.querySelectorAll('[data-photo]').forEach((el) => {
  const src = 'assets/photos/' + el.dataset.photo;
  const img = new Image();
  img.onload = () => { el.style.backgroundImage = `url(${src})`; el.classList.add('has-photo'); };
  img.src = src;
});

// Open-now indicator (hours per the shop's contact page: daily 8am-9pm)
(function () {
  const el = document.getElementById('openNow');
  if (!el) return;
  const now = new Date();
  const detroit = new Date(now.toLocaleString('en-US', { timeZone: 'America/Detroit' }));
  const h = detroit.getHours() + detroit.getMinutes() / 60;
  el.textContent = (h >= 8 && h < 21) ? 'Open now · until 9pm · Garden City, MI' : 'Opens 8am daily · Garden City, MI';
})();

const yr = document.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();

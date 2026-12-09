// Nav: border once the page scrolls, and a mobile menu toggle.
const nav = document.querySelector('.nav');
const toggle = document.querySelector('.nav__toggle');
const links = document.getElementById('nav-links');

const onScroll = () => nav.classList.toggle('is-scrolled', window.scrollY > 10);
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

toggle.addEventListener('click', () => {
  const open = links.classList.toggle('is-open');
  toggle.setAttribute('aria-expanded', String(open));
  toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
});

links.addEventListener('click', (e) => {
  if (e.target.closest('a')) {
    links.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Open menu');
  }
});

document.getElementById('year').textContent = new Date().getFullYear();

// Easter egg: the Konami code.
const toast = document.querySelector('.toast');
const code = ['ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a'];
let pos = 0;

document.addEventListener('keydown', (e) => {
  const key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
  pos = key === code[pos] ? pos + 1 : (key === code[0] ? 1 : 0);
  if (pos === code.length) {
    pos = 0;
    toast.textContent = '+30 LIVES! Now hire this player 🎮';
    toast.classList.add('is-visible');
    document.body.classList.add('rainbow');
    setTimeout(() => {
      toast.classList.remove('is-visible');
      document.body.classList.remove('rainbow');
    }, 3500);
  }
});

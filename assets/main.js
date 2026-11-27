(() => {
  const nav = document.getElementById('nav');
  const toggle = nav.querySelector('.nav-toggle');
  const onScroll = () => nav.classList.toggle('solid', window.scrollY > window.innerHeight * 0.6);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
  });
  nav.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
  }));

  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -10% 0px' });
  document.querySelectorAll('.area, .project, .about, .mvv, .clients').forEach(el => io.observe(el));

  const lb = document.getElementById('lightbox');
  const img = lb.querySelector('img');
  const cap = lb.querySelector('figcaption');
  const shots = [...document.querySelectorAll('.shot')];
  let i = 0;
  const show = n => {
    i = (n + shots.length) % shots.length;
    img.src = shots[i].href;
    img.alt = shots[i].dataset.caption;
    cap.textContent = shots[i].dataset.caption;
  };
  const close = () => { lb.hidden = true; document.body.style.overflow = ''; };
  shots.forEach((s, n) => s.addEventListener('click', ev => {
    ev.preventDefault();
    show(n);
    lb.hidden = false;
    document.body.style.overflow = 'hidden';
  }));
  lb.querySelector('.lb-close').addEventListener('click', close);
  lb.querySelector('.lb-prev').addEventListener('click', () => show(i - 1));
  lb.querySelector('.lb-next').addEventListener('click', () => show(i + 1));
  lb.addEventListener('click', ev => { if (ev.target === lb) close(); });
  document.addEventListener('keydown', ev => {
    if (lb.hidden) return;
    if (ev.key === 'Escape') close();
    if (ev.key === 'ArrowLeft') show(i - 1);
    if (ev.key === 'ArrowRight') show(i + 1);
  });
})();

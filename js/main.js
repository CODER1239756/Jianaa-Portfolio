/* ══════════════════════════════════════
   main.js — Portfolio JS
══════════════════════════════════════ */

document.addEventListener('DOMContentLoaded', () => {
  initCursor();
  initScrollReveal();
  initActiveNav();
  initOrbs();
  initPageTransitions();
});

/* ─── CUSTOM CURSOR ─── */
function initCursor() {
  const dot  = document.createElement('div');
  const ring = document.createElement('div');
  dot.className  = 'cursor-dot';
  ring.className = 'cursor-ring';
  document.body.append(dot, ring);

  let mx = 0, my = 0, rx = 0, ry = 0;

  document.addEventListener('mousemove', e => {
    mx = e.clientX; my = e.clientY;
    dot.style.left  = mx + 'px';
    dot.style.top   = my + 'px';
  });

  (function lerp() {
    rx += (mx - rx) * 0.1;
    ry += (my - ry) * 0.1;
    ring.style.left = rx + 'px';
    ring.style.top  = ry + 'px';
    requestAnimationFrame(lerp);
  })();
}

/* ─── SCROLL REVEAL ─── */
function initScrollReveal() {
  const els = document.querySelectorAll('.reveal');
  const obs = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.classList.add('in');
        obs.unobserve(e.target);
      }
    });
  }, { threshold: 0.12 });
  els.forEach(el => obs.observe(el));
}

/* ─── ACTIVE NAV LINK ─── */
function initActiveNav() {
  const current = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-links a').forEach(a => {
    if (a.getAttribute('href').split('/').pop() === current) {
      a.classList.add('active');
    }
  });
}

/* ─── BACKGROUND ORBS ─── */
function initOrbs() {
  const configs = [
    { size:520, x:'10%', y:'15%', color:'rgba(201,168,76,.055)', dur:'22s', tx:'40px', ty:'-50px', delay:'0s' },
    { size:400, x:'75%', y:'5%',  color:'rgba(212,132,154,.04)', dur:'18s', tx:'-30px',ty:'40px',  delay:'4s' },
    { size:300, x:'55%', y:'60%', color:'rgba(127,166,136,.035)',dur:'26s', tx:'20px', ty:'-20px', delay:'8s' },
  ];
  const wrap = document.querySelector('.orb-layer');
  if (!wrap) return;
  configs.forEach(c => {
    const orb = document.createElement('div');
    orb.className = 'orb';
    orb.style.cssText = `
      width:${c.size}px; height:${c.size}px;
      left:${c.x}; top:${c.y};
      background:${c.color};
      --dur:${c.dur}; --tx:${c.tx}; --ty:${c.ty}; --delay:${c.delay};
    `;
    wrap.appendChild(orb);
  });
}

/* ─── PAGE TRANSITIONS ─── */
function initPageTransitions() {
  document.querySelectorAll('a[href]').forEach(a => {
    const href = a.getAttribute('href');
    if (!href || href.startsWith('#') || href.startsWith('http') || href.startsWith('mailto')) return;
    a.addEventListener('click', e => {
      e.preventDefault();
      document.body.style.opacity = '0';
      document.body.style.transition = 'opacity .3s ease';
      setTimeout(() => { window.location = href; }, 300);
    });
  });
  document.body.style.opacity = '1';
  document.body.style.transition = 'opacity .4s ease';
}

/* ─── COUNTER ANIMATION ─── */
function animateCounter(el, target, duration = 1200) {
  const start = performance.now();
  const update = (now) => {
    const elapsed = now - start;
    const progress = Math.min(elapsed / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3);
    el.textContent = Math.round(eased * target);
    if (progress < 1) requestAnimationFrame(update);
  };
  requestAnimationFrame(update);
}

// Trigger counters when visible
document.querySelectorAll('[data-count]').forEach(el => {
  const obs = new IntersectionObserver(([entry]) => {
    if (entry.isIntersecting) {
      animateCounter(el, parseInt(el.dataset.count));
      obs.unobserve(el);
    }
  }, { threshold: 0.5 });
  obs.observe(el);
});

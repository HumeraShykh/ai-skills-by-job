(() => {
  'use strict';

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let DATA = null;
  let skillsByKey = new Map();

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  // Toast feedback
  let toastTimer = null;
  function showToast(msg) {
    const el = $('#toast');
    if (!el) return;
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove('show'), 2200);
  }

  // Copy SKILL.md helper
  async function copySkill(category, slug, btn) {
    if (!DATA) return;
    const sk = skillsByKey.get(category + '/' + slug);
    if (!sk) return;
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(sk.skillMd);
      } else {
        const ta = document.createElement('textarea');
        ta.value = sk.skillMd;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        ta.remove();
      }
      if (btn) {
        const orig = btn.innerHTML;
        btn.dataset.copied = 'true';
        btn.textContent = 'Copied SKILL.md';
        setTimeout(() => { btn.innerHTML = orig; delete btn.dataset.copied; }, 1800);
      }
      showToast('Copied ' + sk.title + ' SKILL.md');
    } catch (e) {
      showToast('Copy failed — open on GitHub instead');
    }
  }

  // Delegate Copy SKILL.md clicks anywhere on the page
  document.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-copy-skill]');
    if (!btn) return;
    const [cat, slug] = btn.dataset.copySkill.split('/');
    copySkill(cat, slug, btn);
  });

  // 1. Hero count-up stats
  function animateStats() {
    const els = $$('[data-count-to]');
    if (reducedMotion) {
      els.forEach((el) => { el.textContent = el.dataset.countTo; });
      return;
    }
    els.forEach((el) => {
      const target = parseInt(el.dataset.countTo, 10);
      const duration = 900;
      const start = performance.now();
      function tick(now) {
        const p = Math.min(1, (now - start) / duration);
        const eased = 1 - Math.pow(1 - p, 3);
        el.textContent = String(Math.round(target * eased));
        if (p < 1) requestAnimationFrame(tick);
        else el.textContent = String(target);
      }
      requestAnimationFrame(tick);
    });
  }

  // 2. Scroll reveal with 80ms stagger for category cards
  function setupScrollReveal() {
    const folders = $$('.folder-btn');
    const reveals = $$('.reveal');
    if (reducedMotion || !('IntersectionObserver' in window)) {
      folders.forEach((el) => el.classList.add('is-visible'));
      reveals.forEach((el) => el.classList.add('is-visible'));
      return;
    }
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        const idx = parseInt(el.dataset.stagger || '0', 10);
        el.style.transitionDelay = (idx * 80) + 'ms';
        el.classList.add('is-visible');
        io.unobserve(el);
      });
    }, { threshold: 0.01, rootMargin: '120px 0px 120px 0px' });

    folders.forEach((el, i) => { el.dataset.stagger = String(i % 6); io.observe(el); });
    reveals.forEach((el) => io.observe(el));
  }

  // 3. Featured Slider (autoplay 4s, infinite loop, swipe, arrows, dots, pause on hover/focus, keyboard)
  function setupSlider() {
    const viewport = $('#slider-viewport');
    const track = $('#slider-track');
    const prevBtn = $('#slider-prev');
    const nextBtn = $('#slider-next');
    const dotsWrap = $('#slider-dots');
    if (!viewport || !track) return;

    const slides = $$('.slider-slide', track);
    const total = slides.length;
    if (!total) return;

    let index = 0;
    let timer = null;
    let paused = false;

    function perView() {
      if (window.innerWidth >= 1040) return 3;
      if (window.innerWidth >= 760) return 2;
      return 1;
    }

    function maxIndex() {
      return Math.max(0, total - perView());
    }

    function renderDots() {
      if (!dotsWrap) return;
      dotsWrap.innerHTML = '';
      for (let i = 0; i < total; i++) {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'slider-dot';
        b.setAttribute('role', 'tab');
        b.setAttribute('aria-label', 'Go to slide ' + (i + 1));
        b.setAttribute('aria-selected', String(i === index));
        b.addEventListener('click', () => { goTo(i); restartTimer(); });
        dotsWrap.appendChild(b);
      }
    }

    function updateDots() {
      if (!dotsWrap) return;
      $$('.slider-dot', dotsWrap).forEach((d, i) => {
        d.setAttribute('aria-selected', String(i === index));
      });
    }

    function goTo(next) {
      const m = maxIndex();
      if (next > m) index = 0;
      else if (next < 0) index = m;
      else index = next;
      const pct = (index * 100) / perView();
      track.style.transform = 'translateX(-' + pct + '%)';
      updateDots();
    }

    function step(dir) {
      const m = maxIndex();
      if (dir > 0) goTo(index >= m ? 0 : index + 1);
      else goTo(index <= 0 ? m : index - 1);
    }

    function startTimer() {
      if (reducedMotion || paused) return;
      clearInterval(timer);
      timer = setInterval(() => step(1), 4000);
    }
    function stopTimer() { clearInterval(timer); timer = null; }
    function restartTimer() { stopTimer(); startTimer(); }

    prevBtn && prevBtn.addEventListener('click', () => { step(-1); restartTimer(); });
    nextBtn && nextBtn.addEventListener('click', () => { step(1); restartTimer(); });

    // Pause on hover & focus
    const region = $('#popular');
    region.addEventListener('mouseenter', () => { paused = true; stopTimer(); });
    region.addEventListener('mouseleave', () => { paused = false; startTimer(); });
    region.addEventListener('focusin', () => { paused = true; stopTimer(); });
    region.addEventListener('focusout', (e) => {
      if (!region.contains(e.relatedTarget)) { paused = false; startTimer(); }
    });

    // Keyboard navigation
    viewport.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') { e.preventDefault(); step(1); restartTimer(); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); step(-1); restartTimer(); }
    });

    // Pointer swipe
    let downX = null;
    viewport.addEventListener('pointerdown', (e) => {
      if (e.target.closest('button, a')) return;
      downX = e.clientX;
      viewport.setPointerCapture(e.pointerId);
    });
    viewport.addEventListener('pointerup', (e) => {
      if (downX === null) return;
      const dx = e.clientX - downX;
      downX = null;
      if (Math.abs(dx) > 40) {
        step(dx < 0 ? 1 : -1);
        restartTimer();
      }
    });
    viewport.addEventListener('pointercancel', () => { downX = null; });

    window.addEventListener('resize', () => goTo(Math.min(index, maxIndex())));
    renderDots();
    goTo(0);
    startTimer();
  }

  // 4. Category Panel Modal
  let lastTrigger = null;
  function openCategoryModal(slug) {
    if (!DATA) return;
    const cat = DATA.categories.find((c) => c.slug === slug);
    if (!cat) return;
    const backdrop = $('#cat-modal');
    const titleEl = $('#modal-title');
    const subEl = $('#modal-sub');
    const iconEl = $('#modal-icon');
    const bodyEl = $('#modal-body');

    titleEl.textContent = cat.title;
    subEl.textContent = cat.count + ' skills — ' + cat.blurb;
    iconEl.innerHTML = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (DATA.icons[cat.icon] || '') + '</svg>';

    const catSkills = cat.skills.map((s) => skillsByKey.get(cat.slug + '/' + s)).filter(Boolean);
    bodyEl.innerHTML = catSkills.map((sk) => renderSkillCard(sk, false)).join('');

    backdrop.hidden = false;
    requestAnimationFrame(() => backdrop.classList.add('open'));
    document.body.style.overflow = 'hidden';
    $('#modal-close').focus();
  }

  function closeCategoryModal() {
    const backdrop = $('#cat-modal');
    if (!backdrop.classList.contains('open')) return;
    backdrop.classList.remove('open');
    backdrop.hidden = true;
    document.body.style.overflow = '';
    if (lastTrigger) { lastTrigger.focus(); lastTrigger = null; }
  }

  function escHtml(s) {
    return String(s).replace(/[&<>"']/g, (c) => ({ '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;' }[c]));
  }

  function renderSkillCard(sk, showCat) {
    return (
      '<article class="skill-card">' +
        '<div>' +
          (showCat ? '<div class="skill-card-top"><span class="pill">' + escHtml(sk.categoryTitle) + '</span></div>' : '') +
          '<h3>' + escHtml(sk.title) + '</h3>' +
          '<p>' + escHtml(sk.short) + '</p>' +
        '</div>' +
        '<div class="skill-actions">' +
          '<button type="button" class="btn btn-primary btn-sm" data-copy-skill="' + escHtml(sk.category + '/' + sk.slug) + '">Copy SKILL.md</button>' +
          '<a class="btn btn-secondary btn-sm" href="' + escHtml(sk.githubUrl) + '" target="_blank" rel="noopener">GitHub</a>' +
        '</div>' +
      '</article>'
    );
  }

  function setupModal() {
    $$('.folder-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        lastTrigger = btn;
        openCategoryModal(btn.dataset.category);
      });
    });
    const backdrop = $('#cat-modal');
    $('#modal-close').addEventListener('click', closeCategoryModal);
    backdrop.addEventListener('click', (e) => {
      if (e.target === backdrop) closeCategoryModal();
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') closeCategoryModal();
    });
  }

  // 5. Instant Search across all 100 skills
  function setupSearch() {
    const input = $('#skill-search');
    const clearBtn = $('#search-clear');
    const meta = $('#search-meta');
    const results = $('#search-results');
    if (!input) return;

    function runSearch() {
      const q = input.value.trim().toLowerCase();
      clearBtn.classList.toggle('visible', q.length > 0);
      if (!q) {
        meta.textContent = '';
        results.innerHTML = '';
        results.hidden = true;
        return;
      }
      if (!DATA) {
        meta.textContent = 'Loading skills...';
        return;
      }
      const matches = DATA.skills.filter((sk) =>
        sk.title.toLowerCase().includes(q) ||
        sk.description.toLowerCase().includes(q) ||
        sk.categoryTitle.toLowerCase().includes(q) ||
        sk.slug.toLowerCase().includes(q)
      );
      meta.textContent = matches.length + (matches.length === 1 ? ' matching skill' : ' matching skills');
      results.hidden = false;
      if (matches.length === 0) {
        results.innerHTML = '<p style="color:var(--sec);grid-column:1/-1;margin:4px 0;">No skills matched "' + escHtml(input.value.trim()) + '". Try another role or keyword.</p>';
      } else {
        results.innerHTML = matches.slice(0, 24).map((sk) => renderSkillCard(sk, true)).join('');
      }
    }

    input.addEventListener('input', runSearch);
    clearBtn.addEventListener('click', () => {
      input.value = '';
      runSearch();
      input.focus();
    });
  }

  // Initialize UI immediately, then load skills.json asynchronously
  animateStats();
  setupScrollReveal();
  setupSlider();
  setupModal();
  setupSearch();

  fetch('./skills.json')
    .then((r) => r.json())
    .then((json) => {
      DATA = json;
      json.skills.forEach((sk) => skillsByKey.set(sk.category + '/' + sk.slug, sk));
      const input = $('#skill-search');
      if (input && input.value.trim()) {
        input.dispatchEvent(new Event('input'));
      }
    })
    .catch((err) => console.error('Failed to load skills.json', err));
})();

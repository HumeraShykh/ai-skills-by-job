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

  // 3. Featured curved 3D carousel (continuous drift, infinite loop, drag scrub, arrows nudge, hover/focus pause)
  function setupSlider() {
    const viewport = $('#slider-viewport');
    const track = $('#slider-track');
    const prevBtn = $('#slider-prev');
    const nextBtn = $('#slider-next');
    const bar = $('#slider-progress-bar');
    if (!viewport || !track) return;

    const slides = $$('.slider-slide', track);
    const originals = slides.filter((s) => !s.hasAttribute('data-clone'));
    const N = originals.length;
    if (!N) return;

    if (reducedMotion) {
      // Flat static row: arrows scroll by one card, keyboard arrows work natively via focus.
      const stepBy = (dir) => {
        const w = (originals[0].offsetWidth || 320) + 16;
        viewport.scrollBy({ left: dir * w, behavior: 'auto' });
      };
      prevBtn && prevBtn.addEventListener('click', () => stepBy(-1));
      nextBtn && nextBtn.addEventListener('click', () => stepBy(1));
      viewport.addEventListener('keydown', (e) => {
        if (e.key === 'ArrowRight') { e.preventDefault(); stepBy(1); }
        else if (e.key === 'ArrowLeft') { e.preventDefault(); stepBy(-1); }
      });
      return;
    }

    const LOOP_SECONDS = 36;          // one full pass of the 10 cards
    let pitch = 336;                  // card width + gap
    let radius = 1100;
    let persp = 1150;                // perspective distance
    let loopLen = pitch * N;
    let offset = 0;                   // px, grows with time
    let nudge = 0;                    // remaining eased nudge distance
    let speedFactor = 1;              // eased 0..1 for pause/resume
    let hover = false, focus = false, dragging = false, visible = true;
    let last = performance.now();
    let raf = 0;

    function measure() {
      const mobile = window.innerWidth <= 640;
      pitch = mobile ? 274 : 336;
      radius = mobile ? 480 : 820;
      persp = mobile ? 620 : 900;
      loopLen = pitch * N;
    }

    function wrap(x) {
      x = ((x % loopLen) + loopLen) % loopLen;
      if (x > loopLen / 2) x -= loopLen;
      return x;
    }

    function render() {
      const half = viewport.clientWidth / 2 + pitch;
      for (let i = 0; i < slides.length; i++) {
        const k = i % N;
        const x = wrap(k * pitch - offset);
        const el = slides[i];
        if (Math.abs(x) > half + pitch) {
          if (!el.classList.contains('is-offstage')) el.classList.add('is-offstage');
          continue;
        }
        if (el.classList.contains('is-offstage')) el.classList.remove('is-offstage');
        const theta = x / radius;                       // radians along the cylinder
        if (Math.abs(theta) > 1.45) {                   // far around the cylinder: skip extreme projections
          if (!el.classList.contains('is-offstage')) el.classList.add('is-offstage');
          continue;
        }
        const xc = radius * Math.sin(theta);            // projected horizontal position on the arc
        const zc = radius * (1 - Math.cos(theta));      // inside of cylinder: sides come toward the viewer
        const rot = (-theta * 180) / Math.PI;           // outer edge turns toward the viewer
        const sy = 1 + 0.16 * Math.min(1, Math.abs(theta) / 0.9); // slight vertical bend at the edges
        el.style.transform = 'perspective(' + persp + 'px) translateX(' + xc.toFixed(2) + 'px) translateZ(' + zc.toFixed(2) + 'px) rotateY(' + rot.toFixed(3) + 'deg) scaleY(' + sy.toFixed(4) + ')';
        el.style.zIndex = String(100 - Math.round(Math.abs(theta) * 20));
      }
      if (bar) {
        const p = (((offset % loopLen) + loopLen) % loopLen) / loopLen;
        bar.style.transform = 'scaleX(' + p.toFixed(4) + ')';
      }
    }

    function frame(now) {
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      const wantPause = hover || focus || dragging || !visible;
      const target = wantPause ? 0 : 1;
      // ease speed so pausing and resuming is smooth
      speedFactor += (target - speedFactor) * Math.min(1, dt * 4);
      if (Math.abs(target - speedFactor) < 0.002) speedFactor = target;
      if (!dragging) {
        offset += (loopLen / LOOP_SECONDS) * speedFactor * dt;
        if (nudge !== 0) {
          const d = nudge * Math.min(1, dt * 6);
          offset += d;
          nudge -= d;
          if (Math.abs(nudge) < 0.3) { offset += nudge; nudge = 0; }
        }
      }
      render();
      raf = requestAnimationFrame(frame);
    }

    function nudgeBy(dir) { nudge += dir * pitch; }

    prevBtn && prevBtn.addEventListener('click', () => nudgeBy(-1));
    nextBtn && nextBtn.addEventListener('click', () => nudgeBy(1));

    viewport.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') hover = true; });
    viewport.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') hover = false; });
    const region = $('#popular');
    // Only keyboard focus pauses; a mouse click or drag also focuses the viewport,
    // and that should not stop the drift once the pointer leaves.
    region.addEventListener('focusin', (e) => { focus = !!(e.target.matches && e.target.matches(':focus-visible')); });
    region.addEventListener('focusout', (e) => { if (!region.contains(e.relatedTarget)) focus = false; });

    viewport.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') { e.preventDefault(); nudgeBy(1); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); nudgeBy(-1); }
    });

    // Drag / swipe to scrub
    let downX = 0, downOffset = 0, activeId = null, moved = false, suppressClick = false;
    viewport.addEventListener('pointerdown', (e) => {
      if (e.button !== undefined && e.button !== 0) return;
      activeId = e.pointerId; downX = e.clientX; downOffset = offset; moved = false;
      // With 3D-transformed cards, Chrome can deliver pointerup/click to the card
      // instead of the button under the pointer. Capturing on the control keeps the click on it.
      const ctl = e.target.closest && e.target.closest('button, a');
      if (ctl && track.contains(ctl)) { try { ctl.setPointerCapture(e.pointerId); } catch (_) {} }
    });
    viewport.addEventListener('pointermove', (e) => {
      if (activeId !== e.pointerId) return;
      const dx = e.clientX - downX;
      if (!moved && Math.abs(dx) > 6) {
        moved = true; dragging = true;
        viewport.classList.add('is-dragging');
        try { viewport.setPointerCapture(e.pointerId); } catch (_) {}
      }
      if (moved) { offset = downOffset - dx; nudge = 0; }
    });
    function endDrag(e) {
      if (activeId !== e.pointerId) return;
      if (moved) suppressClick = true;
      activeId = null; dragging = false; moved = false;
      viewport.classList.remove('is-dragging');
    }
    viewport.addEventListener('pointerup', endDrag);
    viewport.addEventListener('pointercancel', endDrag);
    let pressedCtl = null;
    viewport.addEventListener('pointerdown', (e) => {
      const ctl = e.target.closest && e.target.closest('button, a');
      pressedCtl = ctl && track.contains(ctl) ? ctl : null;
    }, true);
    viewport.addEventListener('click', (e) => {
      if (suppressClick) { e.preventDefault(); e.stopPropagation(); suppressClick = false; pressedCtl = null; return; }
      // Touch taps on a 3D-transformed card can deliver the click to the card
      // instead of the button or link under the finger. Re-target it to that control.
      const ctl = pressedCtl;
      pressedCtl = null;
      if (ctl && ctl.isConnected && !(e.target === ctl || ctl.contains(e.target))) {
        e.preventDefault();
        e.stopPropagation();
        ctl.click();
      }
    }, true);
    viewport.addEventListener('dragstart', (e) => e.preventDefault());

    // Bring a keyboard-focused card toward the centre. Pointer focus is skipped:
    // moving the card between mousedown and mouseup would swallow the click.
    let pointerFocus = false;
    viewport.addEventListener('pointerdown', () => { pointerFocus = true; }, true);
    window.addEventListener('pointerup', () => { setTimeout(() => { pointerFocus = false; }, 0); }, true);
    viewport.addEventListener('focusin', (e) => {
      const slide = e.target.closest('.slider-slide');
      if (!slide || pointerFocus) return;
      if (e.target.matches && !e.target.matches(':focus-visible')) return;
      const k = slides.indexOf(slide) % N;
      nudge += wrap(k * pitch - offset);
    });

    if ('IntersectionObserver' in window) {
      new IntersectionObserver((entries) => { visible = entries[0].isIntersecting; }, { threshold: 0.05 }).observe(viewport);
    }
    window.addEventListener('resize', () => { measure(); render(); });

    measure();
    render();
    raf = requestAnimationFrame(frame);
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

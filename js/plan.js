/* =============================================================================
   plan.js — interactions for the plan document (index.html).
   Vanilla, no dependencies. Everything degrades gracefully and honours
   prefers-reduced-motion.
   ========================================================================== */
(function () {
  'use strict';

  var ICONS = window.DEA_ICONS || {};
  var SVGNS = 'http://www.w3.org/2000/svg';
  var REDUCED = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  /* ---------- icons ------------------------------------------------------- */
  $$('[data-icon]').forEach(function (n) {
    var s = document.createElementNS(SVGNS, 'svg');
    s.setAttribute('class', 'ico'); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('aria-hidden', 'true');
    s.innerHTML = ICONS[n.getAttribute('data-icon')] || '';
    n.replaceWith(s);
  });

  /* ---------- reveal on scroll -------------------------------------------- */
  var revealEls = $$('.reveal');
  if ('IntersectionObserver' in window && !REDUCED) {
    var ro = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('is-in'); ro.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    revealEls.forEach(function (el) { ro.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* ---------- animated counters -------------------------------------------- */
  function runCounter(el) {
    var target = parseInt(el.getAttribute('data-count-to'), 10) || 0;
    if (REDUCED) { el.textContent = String(target); return; }
    var t0 = performance.now(), dur = 900;
    (function step(now) {
      var t = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - t, 3);
      el.textContent = String(Math.round(target * e));
      if (t < 1) requestAnimationFrame(step);
    })(t0);
  }
  var counters = $$('[data-count-to]');
  if ('IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { runCounter(e.target); co.unobserve(e.target); }
      });
    }, { threshold: 0.4 });
    counters.forEach(function (el) { co.observe(el); });
  } else {
    counters.forEach(runCounter);
  }

  /* ---------- findings filter ---------------------------------------------- */
  var grid = $('#findingsGrid'), fCount = $('#fCount');
  $$('.findings-bar [data-filter]').forEach(function (chip) {
    chip.addEventListener('click', function () {
      var f = chip.getAttribute('data-filter');
      $$('.findings-bar [data-filter]').forEach(function (c) { c.setAttribute('aria-pressed', String(c === chip)); });
      var shown = 0;
      $$('.f-card', grid).forEach(function (card) {
        var show = f === 'all' || card.getAttribute('data-sev') === f;
        card.hidden = !show;
        if (show) {
          shown++;
          if (!REDUCED) {                       // re-trigger the pop-in on newly shown cards
            card.style.animation = 'none';
            void card.offsetHeight;
            card.style.animation = '';
          }
        }
      });
      if (fCount) fCount.textContent = 'showing ' + shown + ' of 10';
    });
  });

  /* ---------- strategy tabs ------------------------------------------------- */
  $$('.strat').forEach(function (card) {
    var tabs = $$('.strat__tabs .seg__btn', card);
    var panels = $$('.strat__panel', card);
    function activate(btn) {
      var key = btn.getAttribute('data-tab');
      tabs.forEach(function (t) { t.setAttribute('aria-pressed', String(t === btn)); });
      panels.forEach(function (p) { p.hidden = p.getAttribute('data-panel') !== key; });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { activate(t); });
      t.addEventListener('keydown', function (e) {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        e.preventDefault();
        var next = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
        next.focus(); activate(next);
      });
    });
  });

  /* ---------- breakpoint explorer ------------------------------------------ */
  var BP = {
    mobile: {
      cap: 'Mobile · <768 px',
      rows: [['Navigation', 'Bottom tab bar — Canvas · Matrix · Trace · More'],
             ['Filters', 'Filters button with an active-count badge → sheet'],
             ['Inspector', 'Bottom sheet — peek, drag to expand, drag down to dismiss'],
             ['Canvas', 'Fit-on-load, pinch zoom, structure tier below 0.70×']]
    },
    tablet: {
      cap: 'Tablet · 768–1179 px',
      rows: [['Navigation', 'Compact icon rail — expands to a labelled overlay; the canvas never reflows'],
             ['Filters', 'Scrollable chip rows'],
             ['Inspector', 'Right drawer, 320 px'],
             ['Canvas', 'Fit-on-load, toolbar top-right']]
    },
    desktop: {
      cap: 'Desktop · ≥1180 px',
      rows: [['Navigation', 'Labelled rail grouped Explore / Analyze / Apply'],
             ['Filters', 'Full chip rows + membership scope menu'],
             ['Inspector', 'Overlay drawer, 384 px — content reflows around it'],
             ['Canvas', 'Fit-on-load, minimap, hover edge labels']]
    }
  };
  var bpSeg = $('#bpSeg'), bpSpec = $('#bpSpec');
  function setBp(key) {
    if (!bpSeg) return;
    $$('.seg__btn', bpSeg).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-bp') === key)); });
    $$('.bp-frame').forEach(function (f) { f.hidden = f.getAttribute('data-frame') !== key; });
    if (bpSpec) {
      var d = BP[key];
      bpSpec.innerHTML = '<div class="overline" style="margin-bottom:4px">' + d.cap + '</div>' +
        d.rows.map(function (r) {
          return '<div class="bp-spec__row"><span class="bp-spec__k">' + r[0] + '</span><span class="bp-spec__v">' + r[1] + '</span></div>';
        }).join('');
    }
  }
  if (bpSeg) {
    $$('.seg__btn', bpSeg).forEach(function (b) { b.addEventListener('click', function () { setBp(b.getAttribute('data-bp')); }); });
    setBp('mobile');
  }

  /* ---------- live embed ---------------------------------------------------- */
  var LIVE = {
    desktop: { src: 'prototype.html?entity=CAP&trace=1', cls: '', cap: 'Desktop-class viewport — labelled rail, overlay inspector, impact trace running' },
    tablet:  { src: 'prototype.html?view=matrix', cls: 'is-tablet', cap: 'Tablet-class viewport — compact icon rail' },
    mobile:  { src: 'prototype.html?view=canvas', cls: 'is-mobile', cap: 'Mobile-class viewport — bottom tab bar, touch targets ≥44 px' }
  };
  var liveSeg = $('#liveSeg'), liveFrame = $('#liveFrame'), liveIframe = $('#liveIframe'),
      liveSkeleton = $('#liveSkeleton'), liveCap = $('#liveCap'), liveLoaded = false, liveKey = 'desktop';
  function setLive(key, force) {
    if (!liveSeg) return;
    liveKey = key;
    $$('.seg__btn', liveSeg).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-live') === key)); });
    var d = LIVE[key];
    liveFrame.className = 'live__frame' + (d.cls ? ' ' + d.cls : '');
    if (liveCap) liveCap.textContent = d.cap;
    if (liveLoaded || liveIframe.getAttribute('src')) {
      if (liveIframe.getAttribute('src') !== d.src) {
        liveSkeleton.hidden = false;
        liveIframe.setAttribute('src', d.src);
      }
    }
  }
  function bootLive() {
    if (liveLoaded) return;
    liveLoaded = true;
    liveIframe.addEventListener('load', function () { liveSkeleton.hidden = true; });
    setLive(liveKey, true);
  }
  if (liveSeg) {
    $$('.seg__btn', liveSeg).forEach(function (b) {
      b.addEventListener('click', function () { bootLive(); setLive(b.getAttribute('data-live')); });
    });
    if ('IntersectionObserver' in window) {
      var lo = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) { bootLive(); lo.disconnect(); } });
      }, { rootMargin: '200px' });
      lo.observe(liveFrame);
    }
  }

  /* ---------- lightbox ------------------------------------------------------ */
  var lb = $('#dlgLightbox'), lbImg = $('#lightboxImg'), lbCap = $('#lightboxCap');
  document.addEventListener('click', function (e) {
    var t = e.target;
    var closer = t.closest('[data-close]');
    if (closer) { var d = closer.closest('dialog'); if (d && d.open) d.close(); return; }
    var evBtn = t.closest('[data-action="ev"]');
    if (evBtn && lb) {
      lbImg.src = evBtn.getAttribute('data-img');
      lbImg.alt = evBtn.getAttribute('data-cap') || 'Evidence screenshot';
      if (lbCap) lbCap.textContent = evBtn.getAttribute('data-cap') || '';
      if (!lb.open) lb.showModal();
      return;
    }
    var contentsBtn = t.closest('[data-action="contents"]');
    if (contentsBtn) { var cs = $('#dlgContents'); if (cs && !cs.open) cs.showModal(); }
  });
  if (lb) lb.addEventListener('click', function (e) {          // backdrop click closes
    if (e.target !== lb) return;
    var p = lb.querySelector('.dialog__panel'), r = p.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) lb.close();
  });
  var cs = $('#dlgContents');
  if (cs) cs.addEventListener('click', function (e) {
    if (e.target.closest('a')) cs.close();
    if (e.target !== cs) return;
    var p = cs.querySelector('.sheet__panel'), r = p.getBoundingClientRect();
    if (e.clientY > r.bottom) cs.close();
  });

  /* ---------- scroll: progress, header shadow, scroll-spy ------------------- */
  var header = $('#pHeader'), bar = $('#progressBar'), navLinks = $$('#pNav a'), ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      ticking = false;
      var doc = document.documentElement;
      var max = doc.scrollHeight - window.innerHeight;
      if (bar) bar.style.width = (max > 0 ? Math.min(100, window.scrollY / max * 100) : 0) + '%';
      if (header) header.classList.toggle('is-scrolled', window.scrollY > 8);
      var current = '';
      navLinks.forEach(function (a) {
        var sec = $(a.getAttribute('href'));
        if (sec && sec.getBoundingClientRect().top <= 120) current = a.getAttribute('href');
      });
      navLinks.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === current); });
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();

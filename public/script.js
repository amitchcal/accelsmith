/* AccelSmith — behaviour. No libraries. */
(function () {
  'use strict';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---- mobile menu ---- */
  var burger = $('.burger'), nav = $('#nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var o = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', String(o));
    });
    $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { nav.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); }); });
  }

  /* ---- reveal on scroll ---- */
  var rv = $$('.rv');
  if (reduce || !('IntersectionObserver' in window)) { rv.forEach(function (e) { e.classList.add('in'); }); }
  else {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    rv.forEach(function (e) { io.observe(e); });
  }

  /* ---- hero: rising embers ---- */
  var cv = $('#embers');
  if (cv && !reduce) {
    var cx = cv.getContext('2d'), W, H, pts = [], running = true;
    var size = function () {
      var d = Math.min(devicePixelRatio || 1, 2), r = cv.getBoundingClientRect();
      W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; cx.setTransform(d, 0, 0, d, 0, 0);
      var n = Math.min(70, Math.round(W * H / 16000)); pts = [];
      for (var k = 0; k < n; k++) pts.push(mkp(true));
    };
    function mkp(init) { return { x: Math.random() * W, y: init ? Math.random() * H : H + 10, r: .6 + Math.random() * 1.8, v: .2 + Math.random() * .55, s: Math.random() * 6.28, a: .25 + Math.random() * .6 }; }
    size(); addEventListener('resize', size);
    new IntersectionObserver(function (e) { running = e[0].isIntersecting; if (running) loop(); }).observe(cv);
    var loop = function () {
      if (!running) return;
      cx.clearRect(0, 0, W, H);
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i]; p.y -= p.v; p.s += .02; p.x += Math.sin(p.s) * .25;
        if (p.y < -10) pts[i] = mkp(false);
        var fade = Math.max(0, Math.min(1, p.y / (H * .5)));
        cx.beginPath(); cx.fillStyle = 'rgba(244,211,127,' + (p.a * fade) + ')'; cx.shadowColor = 'rgba(229,181,91,.8)'; cx.shadowBlur = 8;
        cx.arc(p.x, p.y, p.r, 0, 6.283); cx.fill();
      }
      requestAnimationFrame(loop);
    };
    loop();
  }
  if (reduce) $$('animateMotion').forEach(function (a) { a.parentNode.remove(); });

  /* ---- steps progress line ---- */
  var steps = $('#steps');
  if (steps && 'IntersectionObserver' in window) new IntersectionObserver(function (es, ob) { if (es[0].isIntersecting) { $('#prog').style.width = 'calc(75% + 74px)'; ob.disconnect(); } }, { threshold: .4 }).observe(steps);

  /* ---- insights list: reads insights/articles.json; empty list keeps the "Coming soon" note ---- */
  var list = $('#articles'), soon = $('#soon');
  if (list && soon && window.fetch) {
    fetch('insights/articles.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (items) {
      if (!Array.isArray(items) || !items.length) return;
      items.forEach(function (a) {
        var el = document.createElement('a'); el.className = 'art'; el.href = a.url; el.target = '_blank'; el.rel = 'noopener';
        var t = document.createElement('time'); t.className = 'mono'; t.textContent = a.date || '';
        var h = document.createElement('h3'); h.textContent = a.title || '';
        var p = document.createElement('p'); p.textContent = a.summary || '';
        var g = document.createElement('span'); g.className = 'go'; g.textContent = 'Read the article →';
        [t, h, p, g].forEach(function (n) { el.appendChild(n); }); list.appendChild(el);
      });
      list.hidden = false; soon.hidden = true;
    }).catch(function () { /* keep the Coming soon note */ });
  }

  /* ---- audit form: posts JSON to contact.php (PHP mail on Hostinger) ---- */
  var f = $('#cf'), msg = $('#cf-msg');
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault(); msg.className = ''; msg.textContent = '';
    var d = { form: f.getAttribute('data-form') || 'audit' };
    $$('input,select,textarea', f).forEach(function (el) { if (el.name && el.type !== 'checkbox') d[el.name] = el.value; });
    if (d.website) return;
    var need = ['company', 'size', 'industry', 'country', 'process1', 'tools', 'sensitivity', 'timeline', 'name', 'email'];
    var missing = need.filter(function (k) { return !d[k] || !String(d[k]).trim(); });
    if (missing.length || !/^\S+@\S+\.\S+$/.test(d.email) || !f.consent.checked) {
      msg.className = 'warn';
      msg.textContent = 'Please complete the required fields (marked *), use a valid email, and tick the consent box.';
      var first = missing.length ? f.elements[missing[0]] : null; if (first) first.focus(); return;
    }
    var btn = $('button[type=submit]', f); btn.disabled = true; msg.textContent = 'Sending…';
    fetch('contact.php', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(d) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok) throw new Error(j.error || 'x'); return j; }); })
      .then(function (j) { msg.className = 'ok'; msg.textContent = j.message || 'Thank you. We will reply soon.'; f.reset(); })
      .catch(function (err) { msg.className = 'warn'; msg.textContent = err.message && err.message !== 'x' ? err.message : 'Could not send. Please email info@accelsmith.com.'; })
      .then(function () { btn.disabled = false; });
  });
})();

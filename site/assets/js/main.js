/* SAO AUTO Services — interactions */
(function () {
  'use strict';
  var WA = '22678240040';

  // Année du pied de page
  document.querySelectorAll('[data-year]').forEach(function (e) { e.textContent = new Date().getFullYear(); });

  // Menu mobile
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('menu');
  function setMenu(open) {
    if (!toggle || !nav) return;
    nav.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    document.body.style.overflow = open ? 'hidden' : '';
  }
  if (toggle) {
    toggle.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
    window.matchMedia('(min-width:960px)').addEventListener('change', function () { setMenu(false); });
  }

  // Apparition douce
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } });
    }, { threshold: 0.12 });
    items.forEach(function (e) { io.observe(e); });
  } else { items.forEach(function (e) { e.classList.add('in'); }); }

  // Galerie : filtres + visionneuse
  var gal = document.getElementById('gallery');
  if (gal) {
    var figs = Array.prototype.slice.call(gal.querySelectorAll('figure'));
    document.querySelectorAll('.filters button').forEach(function (b) {
      b.addEventListener('click', function () {
        document.querySelectorAll('.filters button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        var f = b.getAttribute('data-filter');
        figs.forEach(function (fg) { fg.hidden = !(f === 'all' || fg.getAttribute('data-cat').split(' ').indexOf(f) > -1); });
      });
    });
    var lb = document.getElementById('lightbox'), lbImg = document.getElementById('lb-img'), lbCap = document.getElementById('lb-cap');
    var cur = 0, lastFocus = null;
    function visible() { return figs.filter(function (f) { return !f.hidden; }); }
    function show(i) {
      var v = visible(); if (!v.length) return;
      cur = (i + v.length) % v.length;
      var fg = v[cur];
      lbImg.src = fg.getAttribute('data-full');
      lbImg.alt = fg.querySelector('img').alt;
      lbCap.textContent = fg.querySelector('figcaption').textContent + '  (' + (cur + 1) + '/' + v.length + ')';
    }
    function open(i) { lastFocus = document.activeElement; show(i); lb.classList.add('open'); document.body.style.overflow = 'hidden'; lb.querySelector('.lb-close').focus(); }
    function close() { lb.classList.remove('open'); document.body.style.overflow = ''; lbImg.removeAttribute('src'); if (lastFocus) lastFocus.focus(); }
    figs.forEach(function (fg) {
      fg.tabIndex = 0; fg.setAttribute('role', 'button');
      fg.addEventListener('click', function () { open(visible().indexOf(fg)); });
      fg.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(visible().indexOf(fg)); } });
    });
    lb.querySelector('.lb-close').addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', function () { show(cur - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function () { show(cur + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') show(cur - 1);
      if (e.key === 'ArrowRight') show(cur + 1);
    });
    var x0 = null;
    lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) {
      if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1));
    });
  }

  // Formulaire : prépare un message WhatsApp
  var form = document.getElementById('formulaire');
  if (form) {
    var sel = form.querySelector('#f-service');
    var p = new URLSearchParams(location.search).get('service');
    if (p) {
      Array.prototype.forEach.call(sel.options, function (o) {
        if (o.text.toLowerCase().indexOf(p.toLowerCase().split(' ')[0]) === 0) sel.value = o.value || o.text;
      });
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true;
      ['f-nom', 'f-tel'].forEach(function (id) {
        var el = form.querySelector('#' + id), bad = !el.value.trim();
        el.parentNode.classList.toggle('bad', bad); if (bad) ok = false;
      });
      if (!ok) { form.querySelector('.bad input').focus(); return; }
      var g = function (id) { return form.querySelector('#' + id).value.trim(); };
      var lines = ['Bonjour SAO AUTO Services,', 'Je souhaite un renseignement.', '',
        'Nom : ' + g('f-nom'), 'Téléphone : ' + g('f-tel'), 'Service : ' + sel.value];
      if (g('f-veh')) lines.push('Véhicule : ' + g('f-veh'));
      if (g('f-msg')) lines.push('', g('f-msg'));
      window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
    form.addEventListener('input', function (e) { var f = e.target.closest('.field'); if (f) f.classList.remove('bad'); });
  }
})();

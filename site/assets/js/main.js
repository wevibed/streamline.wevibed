(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  var data = {};
  try { data = JSON.parse($('#data').textContent); } catch (e) { data = { products: [], whatsapp: '' }; }
  var P = data.products;

  /* header, menu */
  var header = $('.site-header'), nav = $('#nav'), menu = $('#menu');
  function onScroll() { header.classList.toggle('scrolled', window.scrollY > 40); }
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });
  function setMenu(open) {
    nav.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', open ? 'true' : 'false');
    menu.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.classList.toggle('locked', open);
  }
  menu.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
  $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });

  /* scroll reveal */
  var rv = $$('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    rv.forEach(function (el) { io.observe(el); });
  } else { rv.forEach(function (el) { el.classList.add('in'); }); }

  /* filter + search */
  var cards = $$('.card'), chips = $$('.chip'), q = $('#q'), count = $('#count'), empty = $('#empty');
  var state = { cat: 'all', q: '' };
  function apply() {
    var n = 0, term = state.q.trim().toLowerCase();
    cards.forEach(function (c) {
      var ok = (state.cat === 'all' || c.dataset.cat === state.cat) && (!term || c.dataset.search.indexOf(term) > -1);
      c.classList.toggle('is-hidden', !ok);
      if (ok) { n++; c.classList.add('in'); }
    });
    count.textContent = 'Showing ' + n + (n === 1 ? ' design' : ' designs');
    empty.hidden = n !== 0;
  }
  function setCat(k) {
    state.cat = k;
    chips.forEach(function (c) {
      var on = c.dataset.filter === k;
      c.classList.toggle('is-on', on); c.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    apply();
  }
  chips.forEach(function (c) { c.addEventListener('click', function () { setCat(c.dataset.filter); }); });
  q.addEventListener('input', function () { state.q = q.value; apply(); });
  $$('.tile').forEach(function (t) {
    t.addEventListener('click', function () { q.value = ''; state.q = ''; setCat(t.dataset.go); });
  });

  /* quick view modal */
  var modal = $('#modal'), cur = -1, lastFocus = null;
  function visibleIds() { return cards.filter(function (c) { return !c.classList.contains('is-hidden'); }).map(function (c) { return +c.dataset.id; }); }
  function waLink(p) {
    var msg = "Hi Choose Comfort, I'm interested in the " + p.name + ' (' + p.catName + '). Could you share the final price and options?';
    return 'https://wa.me/' + data.whatsapp + '?text=' + encodeURIComponent(msg);
  }
  function show(id) {
    var p = P[id]; if (!p) return; cur = id;
    var img = $('#m-img'); img.src = 'assets/img/' + p.file + '.webp'; img.alt = p.name + ' by Choose Comfort';
    $('#m-cat').textContent = p.catName; $('#m-name').textContent = p.name;
    $('#m-price').textContent = 'From $' + p.price.toLocaleString('en-US');
    $('#m-desc').textContent = p.desc; $('#m-wa').href = waLink(p);
  }
  function openModal(id) {
    lastFocus = document.activeElement; show(id);
    modal.hidden = false; document.body.classList.add('locked');
    $('.modal-x', modal).focus();
  }
  function closeModal() {
    modal.hidden = true; document.body.classList.remove('locked');
    if (lastFocus) lastFocus.focus();
  }
  function step(d) {
    var ids = visibleIds(); if (!ids.length) return;
    var i = ids.indexOf(cur); show(ids[(i + d + ids.length) % ids.length]);
  }
  $$('[data-open]').forEach(function (b) { b.addEventListener('click', function () { openModal(+b.dataset.open); }); });
  $$('[data-close]', modal).forEach(function (b) { b.addEventListener('click', closeModal); });
  $('#m-prev').addEventListener('click', function () { step(-1); });
  $('#m-next').addEventListener('click', function () { step(1); });
  document.addEventListener('keydown', function (e) {
    if (!modal.hidden) {
      if (e.key === 'Escape') closeModal();
      else if (e.key === 'ArrowLeft') step(-1);
      else if (e.key === 'ArrowRight') step(1);
      else if (e.key === 'Tab') { // keep focus inside the dialog
        var f = $$('button,a[href]', modal).filter(function (x) { return x.offsetParent !== null; });
        if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    } else if (e.key === 'Escape' && nav.classList.contains('open')) setMenu(false);
  });
  // swipe on touch devices
  var sx = null;
  modal.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
  modal.addEventListener('touchend', function (e) {
    if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; sx = null;
    if (Math.abs(dx) > 60) step(dx < 0 ? 1 : -1);
  });
})();

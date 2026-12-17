(function () {
  var d = document, body = d.body;

  // mobile menu
  var toggle = d.querySelector('.nav-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var open = body.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded', open);
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
  }

  // filter box on long tables
  d.querySelectorAll('input.table-filter').forEach(function (inp) {
    var table = d.getElementById(inp.getAttribute('data-table'));
    if (!table) return;
    inp.addEventListener('input', function () {
      var q = inp.value.trim().toLowerCase();
      table.querySelectorAll('tbody tr').forEach(function (tr) {
        tr.hidden = q && tr.textContent.toLowerCase().indexOf(q) < 0;
      });
    });
  });

  // copy buttons next to codes
  d.addEventListener('click', function (e) {
    var b = e.target.closest('.copy');
    if (!b || !navigator.clipboard) return;
    navigator.clipboard.writeText(b.getAttribute('data-copy')).then(function () {
      var t = b.textContent; b.textContent = 'Copied';
      setTimeout(function () { b.textContent = t; }, 1200);
    });
  });

  // trailer loads only on click
  d.querySelectorAll('[data-yt]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var m = d.createElement('div');
      m.className = 'yt-modal';
      m.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + encodeURIComponent(btn.getAttribute('data-yt')) +
        '?autoplay=1" title="Trailer" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
      m.addEventListener('click', function () { m.remove(); });
      body.appendChild(m);
    });
  });

  // site search over /search.json (loaded on first focus)
  var q = d.getElementById('q'), box = d.getElementById('q-results'), index = null;
  if (q && box) {
    var load = function () {
      if (index) return;
      index = [];
      fetch('/search.json').then(function (r) { return r.json(); }).then(function (j) { index = j; render(); });
    };
    var render = function () {
      var s = q.value.trim().toLowerCase();
      if (s.length < 2 || !index) { box.hidden = true; return; }
      var words = s.split(/\s+/);
      var hits = index.filter(function (p) {
        var hay = (p.t + ' ' + p.k).toLowerCase();
        return words.every(function (w) { return hay.indexOf(w) >= 0; });
      }).slice(0, 8);
      box.innerHTML = hits.length ? '' : '<a>No pages match.</a>';
      hits.forEach(function (p) {
        var a = d.createElement('a'); a.href = p.u; a.textContent = p.t;
        var sm = d.createElement('small'); sm.textContent = p.s; a.appendChild(sm);
        box.appendChild(a);
      });
      box.hidden = false;
    };
    q.addEventListener('focus', load);
    q.addEventListener('input', render);
    d.addEventListener('click', function (e) { if (!e.target.closest('.search')) box.hidden = true; });
  }
})();

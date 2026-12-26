(function () {
  "use strict";
  var $ = function (i) { return document.getElementById(i); }, pool = $("pool"), li = [].slice.call(pool.children), q = $("q"), chips = [].slice.call(document.querySelectorAll(".chips button")), none = $("none"), gauge = $("gauge"), gt = $("gt");
  var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches, topic = "", busy = false, last = null, raf = 0, ac = null;
  $("ctl").hidden = false;

  /* search inside every guide. The index is big, so it loads on the first keystroke or focus. */
  var cards = li.length, deep = $("deep"), bub = $("bub"), D = null, W8 = null, STOP = {};
  "a an the of in on at to is it its was were are be do does did and or that this there thing things what why how when who where which my i you they he she so with for from some something one have has had like about because can".split(" ").forEach(function (w) { STOP[w] = 1; });
  function norm(s) { return s.normalize("NFKD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }
  function stem(w) { return w.replace(/'s$/, "").replace(/(ing|ed|es|s)$/, function (m) { return w.length - m.length > 2 ? "" : m; }); }
  function words(s) { return norm(s).replace(/[^a-z0-9']+/g, " ").trim().split(" ").filter(Boolean).map(function (w) { return STOP[w] ? "" : stem(w); }).filter(Boolean); }
  function load() {
    if (!W8) W8 = fetch("/passages.json").then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
      D = d; d.rows.forEach(function (r) { r.h = " " + words(r[2] + " " + d.guides[r[0]][1]).join(" ") + " "; r.a = " " + words(r[3]).join(" ") + " "; r.t = " " + words(r[4] + " " + r[5]).join(" ") + " "; }); return d;
    }).catch(function (e) { W8 = null; throw e; });
    return W8;
  }
  function has(s, w) { return s.indexOf(w.length > 3 ? " " + w : " " + w + " ") > -1; }
  function look(t) {
    var ws = words(t); if (!ws.length) return [];
    var df = ws.map(function (w) { return 1 + D.rows.filter(function (r) { return has(r.h, w) || has(r.a, w) || has(r.t, w); }).length; });
    var l = D.rows.map(function (r) { var s = 0, g = 0; ws.forEach(function (w, i) { var v = (has(r.h, w) ? 9 : 0) + (has(r.a, w) ? 8 : 0) + (has(r.t, w) ? 3 : 0); if (v) { g++; s += v * Math.log(1 + D.rows.length / df[i]); } }); return {r: r, s: s * Math.pow(g / ws.length, 2)}; })
      .filter(function (x) { return x.s > 0; }).sort(function (x, y) { return y.s - x.s; }), per = {};
    return l.filter(function (x, i) { per[x.r[0]] = (per[x.r[0]] || 0) + 1; return per[x.r[0]] <= 3 && (i < 2 || x.s > l[0].s * .35); }).slice(0, 8);
  }
  window.deepFind = function (t) { return load().then(function () { return look(t).map(function (x) { return D.guides[x.r[0]][0] + x.r[1]; }); }); };
  function inside() {
    var t = q.value.trim(); bub.hidden = !!t; if (t.length < 2) { deep.hidden = true; return; }
    load().then(function () {
      if (q.value.trim() !== t) return; var l = look(t); deep.textContent = "";
      l.forEach(function (x) { var e = document.createElement("li"), a = document.createElement("a"), i = document.createElement("i"), b = document.createElement("b"), s = document.createElement("span"), g = D.guides[x.r[0]]; a.href = "https://" + g[0] + ".cold.fyi" + x.r[1]; i.textContent = g[1]; b.textContent = x.r[2]; s.textContent = x.r[4]; a.appendChild(i); a.appendChild(b); a.appendChild(s); e.appendChild(a); deep.appendChild(e); });
      deep.hidden = !l.length; none.hidden = !!l.length || cards > 0; depth();
    }).catch(function () { none.hidden = cards > 0; });
  }
  q.addEventListener("focus", function () { load().catch(function () {}); });
  fetch("/noticed.json").then(function (r) { return r.json(); }).then(function (l) {
    var a = bub.querySelector("a"), m = $("more"); function next() { var d = l[Math.floor(Math.random() * l.length)]; a.textContent = d[0]; a.href = d[1]; }
    next(); m.hidden = false; m.addEventListener("click", next);
  }).catch(function () {});

  /* find */
  function filter() {
    var w = q.value.toLowerCase().trim().split(/\s+/).filter(Boolean), n = 0;
    li.forEach(function (e) { var s = e.getAttribute("data-s"), ok = (!topic || e.getAttribute("data-t").split("|").indexOf(topic) > -1) && w.every(function (x) { return s.indexOf(x) > -1; }); e.hidden = !ok; if (ok) n++; });
    pool.classList.toggle("f", n < li.length); cards = n; none.hidden = n > 0 || !!q.value.trim(); depth(); inside();
  }
  q.addEventListener("input", filter);
  chips.forEach(function (b) { b.addEventListener("click", function () { topic = b.getAttribute("data-t"); chips.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); filter(); }); });

  /* depth gauge: the guide nearest the middle of the window */
  function depth() {
    raf = 0; var mid = innerHeight / 2, best = null, bd = 1e9, r0 = pool.getBoundingClientRect();
    if (r0.top < innerHeight * .55 && r0.bottom > 0) li.forEach(function (e) { if (e.hidden) return; var r = e.getBoundingClientRect(), d = Math.abs(r.top + r.height / 2 - mid); if (d < bd) { bd = d; best = e; } });
    gauge.classList.toggle("on", !!best); gauge.tabIndex = best ? 0 : -1; if (best) gt.textContent = best.getAttribute("data-d") + " ft";
  }
  addEventListener("scroll", function () { if (!raf) raf = requestAnimationFrame(depth); }, {passive: true}); addEventListener("resize", depth);
  function up() { q.blur(); scrollTo({top: 0, behavior: calm ? "auto" : "smooth"}); }
  gauge.addEventListener("click", up); $("up").addEventListener("click", up);

  /* splash: a slap, a thump and some bubbles, all made here */
  function splash() {
    try {
      ac = ac || new (window.AudioContext || window.webkitAudioContext)(); if (ac.state !== "running") ac.resume();
      var t = ac.currentTime + .02, r = ac.sampleRate, b = ac.createBuffer(1, r * 1.6, r), d = b.getChannelData(0), i, g = ac.createGain(), f = ac.createBiquadFilter(), n = ac.createBufferSource();
      for (i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
      n.buffer = b; f.type = "lowpass"; f.frequency.setValueAtTime(5200, t); f.frequency.exponentialRampToValueAtTime(420, t + .9); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.5, t + .012); g.gain.exponentialRampToValueAtTime(.09, t + .3); g.gain.exponentialRampToValueAtTime(.001, t + 1.4);
      n.connect(f); f.connect(g); g.connect(ac.destination); n.start(t);
      var o = ac.createOscillator(), h = ac.createGain(); o.frequency.setValueAtTime(150, t); o.frequency.exponentialRampToValueAtTime(42, t + .22); h.gain.setValueAtTime(.55, t); h.gain.exponentialRampToValueAtTime(.001, t + .34); o.connect(h); h.connect(ac.destination); o.start(t); o.stop(t + .4);
      for (i = 0; i < 16; i++) { var s = t + .3 + i * .075 + Math.random() * .05, p = 260 + Math.random() * 520, u = ac.createOscillator(), v = ac.createGain(); u.frequency.setValueAtTime(p, s); u.frequency.exponentialRampToValueAtTime(p * 2.1, s + .07); v.gain.setValueAtTime(0, s); v.gain.linearRampToValueAtTime(.075 * (1 - i / 20), s + .01); v.gain.exponentialRampToValueAtTime(.0008, s + .09); u.connect(v); v.connect(ac.destination); u.start(s); u.stop(s + .1); }
    } catch (e) {}
  }
  function drops(x) {
    var w = $("water"), i; for (i = 0; i < 34; i++) (function () {
      var e = document.createElement("i"), s = 6 + Math.random() * 16, a = -Math.PI / 2 + (Math.random() - .5) * 1.9, v = 90 + Math.random() * 190, dx = Math.cos(a) * v, dy = Math.sin(a) * v;
      e.className = "drop"; e.style.cssText = "width:" + s + "px;height:" + s * 1.25 + "px;left:" + x + "px;top:0"; w.appendChild(e);
      e.animate([{transform: "translate(0,0)", opacity: 1}, {transform: "translate(" + dx * .7 + "px," + dy + "px)", opacity: 1, offset: .42, easing: "ease-in"}, {transform: "translate(" + dx * 1.2 + "px,26px)", opacity: 0}], {duration: 700 + Math.random() * 420, easing: "ease-out"}).onfinish = function () { e.remove(); };
    })();
  }
  function sink(e) {
    var r = e.getBoundingClientRect(), y0 = scrollY, y1 = Math.max(0, y0 + r.top - (innerHeight - r.height) / 2), t0 = 0, T = calm ? 0 : Math.min(2600, 900 + (y1 - y0) * .32), c = e.querySelector(".c");
    function end() { scrollTo(0, y1); c.classList.add("hit"); c.focus({preventScroll: true}); setTimeout(function () { c.classList.remove("hit"); }, 2200); busy = false; }
    if (!T) return end();
    requestAnimationFrame(function s(t) { t0 = t0 || t; var k = Math.min(1, (t - t0) / T), z = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; if (k < 1) { scrollTo(0, y0 + (y1 - y0) * z); requestAnimationFrame(s); } else end(); });
  }
  $("go").addEventListener("click", function () {
    if (busy) return; var on = li.filter(function (e) { return !e.hidden && e !== last; }); if (!on.length) on = li.filter(function (e) { return !e.hidden; }); if (!on.length) return;
    busy = true; last = on[Math.floor(Math.random() * on.length)]; var pick = last, dv = $("dv"), a = dv.getBoundingClientRect(), wy = $("water").getBoundingClientRect().top;
    if (calm || !dv.animate || a.bottom < 0) { splash(); return sink(pick); }
    var svg = dv.ownerSVGElement, k = svg.viewBox.baseVal.width / svg.getBoundingClientRect().width, dx = -a.width * 1.9 * k, dy = (wy - a.top) * k;
    dv.animate([{transform: "none"}, {transform: "translateY(" + 10 * k + "px)", offset: .12}, {transform: "translate(" + dx * .5 + "px," + -80 * k + "px) rotate(-200deg)", offset: .5, easing: "ease-in"}, {transform: "translate(" + dx + "px," + dy + "px) rotate(-400deg)"}], {duration: 820, easing: "ease-out"}).onfinish = function () {
      dv.style.opacity = 0; splash(); drops(a.left + a.width / 2 + dx / k - $("water").getBoundingClientRect().left); setTimeout(function () { sink(pick); }, 420); setTimeout(function () { dv.style.opacity = 1; }, 3200);
    };
  });
  q.value = /^#q-/.test(location.hash) ? decodeURIComponent(location.hash.slice(3)) : ""; if (q.value) filter(); depth();
})();

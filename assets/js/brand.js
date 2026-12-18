// Home-page motion: animated catalyst lattice, rotating words, scroll reveals, counters.
// Everything respects prefers-reduced-motion.
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- scroll reveal ---------- */
  var revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var revealObs = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add("is-visible");
            revealObs.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
    );
    revealEls.forEach(function (el) { revealObs.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* ---------- count-up stats ---------- */
  var nums = document.querySelectorAll(".stat-num[data-count]");
  function fmt(n) { return n.toLocaleString("en-US"); }
  function countUp(el) {
    var target = parseInt(el.getAttribute("data-count"), 10) || 0;
    if (reduce) { el.textContent = fmt(target); return; }
    var start = null, dur = 1400;
    function step(t) {
      if (!start) start = t;
      var p = Math.min((t - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(Math.round(target * eased));
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ("IntersectionObserver" in window) {
    var numObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { countUp(e.target); numObs.unobserve(e.target); }
      });
    }, { threshold: 0.6 });
    nums.forEach(function (el) { if (!reduce) el.textContent = "0"; numObs.observe(el); });
  }

  /* ---------- rotating words ---------- */
  var rot = document.querySelector(".hero-rotator");
  if (rot && !reduce) {
    var words = (rot.getAttribute("data-words") || "").split("|").filter(Boolean);
    var wi = 0;
    if (words.length > 1) {
      setInterval(function () {
        rot.classList.add("is-out");
        setTimeout(function () {
          wi = (wi + 1) % words.length;
          rot.textContent = words[wi];
          rot.classList.remove("is-out");
        }, 420);
      }, 3200);
    }
  }

  /* ---------- hero canvas: a 2D catalyst sheet making hydrogen ---------- */
  var canvas = document.querySelector(".hero-canvas");
  if (!canvas || !canvas.getContext) return;
  var ctx = canvas.getContext("2d");
  var W = 0, H = 0, dpr = 1, nodes = [], edges = [], metals = [], protons = [], bubbles = [];
  var mouse = { x: -9999, y: -9999 };
  var running = true, last = 0;
  var cs = getComputedStyle(document.querySelector(".hero") || document.documentElement);
  function cv(n, f) { var v = cs.getPropertyValue(n).trim(); return v || f; }
  var COL = { bond: cv("--canvas-bond", "rgba(95,212,201,0.16)"), node: cv("--canvas-node", "rgba(154,168,181,0.55)"), copper: cv("--canvas-metal", "#E8A15C"), teal: cv("--canvas-h", "#5FD4C9"), glow: cv("--canvas-glow", "232,161,92") };

  function build() {
    var rect = canvas.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = rect.width; H = rect.height;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    nodes = []; edges = []; metals = [];
    var a = W < 640 ? 34 : 46, h = a * Math.sqrt(3) / 2;
    var map = {};
    function key(x, y) { return Math.round(x) + "," + Math.round(y); }
    function add(x, y) {
      var k = key(x, y);
      if (map[k] === undefined) { map[k] = nodes.length; nodes.push({ x: x, y: y, ox: x, oy: y, ph: Math.random() * 6.28 }); }
      return map[k];
    }
    var cols = Math.ceil(W / (1.5 * a)) + 2, rows = Math.ceil(H / (2 * h)) + 2, centers = [];
    for (var c = -1; c < cols; c++) for (var r = -1; r < rows; r++) {
      var cx = c * 1.5 * a, cy = r * 2 * h + (c % 2 ? h : 0), ids = [];
      centers.push({ x: cx, y: cy });
      for (var k = 0; k < 6; k++) { var t = k * Math.PI / 3; ids.push(add(cx + a * Math.cos(t), cy + a * Math.sin(t))); }
      for (k = 0; k < 6; k++) { var e1 = ids[k], e2 = ids[(k + 1) % 6]; var ek = Math.min(e1, e2) + "-" + Math.max(e1, e2); if (!map["e" + ek]) { map["e" + ek] = 1; edges.push([e1, e2]); } }
    }
    // metal sites: a few hexagon centres, kept off the text side on wide screens
    var count = W < 640 ? 3 : 6;
    var pool = centers.filter(function (p) { return p.x > W * (W < 900 ? 0.05 : 0.45) && p.x < W * 0.97 && p.y > H * 0.12 && p.y < H * 0.9; });
    for (var m = 0; m < count && pool.length; m++) {
      var pick = pool.splice(Math.floor(Math.random() * pool.length), 1)[0];
      metals.push({ x: pick.x, y: pick.y, ph: Math.random() * 6.28, load: 0 });
    }
    protons = [];
    var pn = W < 640 ? 14 : 28;
    for (var i = 0; i < pn; i++) protons.push(newProton(true));
    bubbles = [];
  }

  function newProton(anywhere) {
    return {
      x: Math.random() * W, y: anywhere ? Math.random() * H : H + 10,
      vx: (Math.random() - 0.5) * 0.4, vy: (Math.random() - 0.5) * 0.4,
      bound: null
    };
  }

  function step(dt) {
    var time = performance.now() / 1000;
    // breathing lattice + gentle push from the pointer
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      var dx = n.ox - mouse.x, dy = n.oy - mouse.y, d2 = dx * dx + dy * dy, push = 0;
      if (d2 < 14400) { push = (1 - d2 / 14400) * 10; }
      var d = Math.sqrt(d2) || 1;
      n.x = n.ox + Math.sin(time * 0.8 + n.ph) * 1.2 + (dx / d) * push;
      n.y = n.oy + Math.cos(time * 0.7 + n.ph) * 1.2 + (dy / d) * push;
    }
    // protons wander, get captured by metal sites, pair up and leave as H2
    protons.forEach(function (p) {
      if (p.bound) { return; }
      p.vx += (Math.random() - 0.5) * 0.06; p.vy += (Math.random() - 0.5) * 0.06;
      var best = null, bd = 1e9;
      metals.forEach(function (m) { var dd = (m.x - p.x) * (m.x - p.x) + (m.y - p.y) * (m.y - p.y); if (dd < bd) { bd = dd; best = m; } });
      if (best && bd < 220 * 220) { p.vx += (best.x - p.x) * 0.0006; p.vy += (best.y - p.y) * 0.0006; }
      p.vx *= 0.985; p.vy *= 0.985;
      p.x += p.vx * dt * 0.06; p.y += p.vy * dt * 0.06;
      if (best && bd < 18 * 18 && best.load < 2) { p.bound = best; best.load++; p.t = time; }
      if (p.x < -20) p.x = W + 20; if (p.x > W + 20) p.x = -20;
      if (p.y < -20) p.y = H + 20; if (p.y > H + 20) p.y = -20;
    });
    metals.forEach(function (m) {
      if (m.load >= 2) {
        var pair = protons.filter(function (p) { return p.bound === m; });
        pair.forEach(function (p) { var i = protons.indexOf(p); protons[i] = newProton(false); });
        m.load = 0; m.flash = 1;
        bubbles.push({ x: m.x, y: m.y - 14, vy: -0.6 - Math.random() * 0.4, vx: (Math.random() - 0.5) * 0.3, life: 1, rot: Math.random() * 3 });
      }
      if (m.flash) m.flash = Math.max(0, m.flash - dt * 0.0015);
    });
    bubbles.forEach(function (b) { b.x += b.vx * dt * 0.06; b.y += b.vy * dt * 0.06; b.life -= dt * 0.00025; b.rot += dt * 0.001; });
    bubbles = bubbles.filter(function (b) { return b.life > 0 && b.y > -30; });
  }

  function draw() {
    ctx.clearRect(0, 0, W, H);
    ctx.lineWidth = 1.2; ctx.strokeStyle = COL.bond;
    ctx.beginPath();
    for (var i = 0; i < edges.length; i++) { var a = nodes[edges[i][0]], b = nodes[edges[i][1]]; ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); }
    ctx.stroke();
    ctx.fillStyle = COL.node;
    for (i = 0; i < nodes.length; i++) { ctx.beginPath(); ctx.arc(nodes[i].x, nodes[i].y, 2.2, 0, 6.283); ctx.fill(); }
    var time = performance.now() / 1000;
    metals.forEach(function (m) {
      var pulse = 1 + Math.sin(time * 2 + m.ph) * 0.08 + (m.flash || 0) * 0.6;
      var g = ctx.createRadialGradient(m.x, m.y, 0, m.x, m.y, 34 * pulse);
      g.addColorStop(0, "rgba(" + COL.glow + ",0.55)"); g.addColorStop(1, "rgba(" + COL.glow + ",0)");
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(m.x, m.y, 34 * pulse, 0, 6.283); ctx.fill();
      ctx.fillStyle = COL.copper; ctx.beginPath(); ctx.arc(m.x, m.y, 8.5, 0, 6.283); ctx.fill();
      ctx.fillStyle = "rgba(255,255,255,0.55)"; ctx.beginPath(); ctx.arc(m.x - 2.6, m.y - 2.6, 2.4, 0, 6.283); ctx.fill();
    });
    protons.forEach(function (p) {
      var x = p.x, y = p.y;
      if (p.bound) { var k = p === protons.find(function (q) { return q.bound === p.bound; }) ? -1 : 1; x = p.bound.x + k * 9; y = p.bound.y - 12; }
      ctx.strokeStyle = COL.teal; ctx.lineWidth = 1.6; ctx.fillStyle = "rgba(255,255,255,0.08)";
      ctx.beginPath(); ctx.arc(x, y, 3.6, 0, 6.283); ctx.fill(); ctx.stroke();
    });
    bubbles.forEach(function (b) {
      ctx.globalAlpha = Math.max(0, b.life);
      var dx = Math.cos(b.rot) * 5, dy = Math.sin(b.rot) * 5;
      ctx.strokeStyle = COL.teal; ctx.lineWidth = 1.8; ctx.fillStyle = "rgba(255,255,255,0.12)";
      ctx.beginPath(); ctx.arc(b.x - dx, b.y - dy, 4.5, 0, 6.283); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.arc(b.x + dx, b.y + dy, 4.5, 0, 6.283); ctx.fill(); ctx.stroke();
      ctx.globalAlpha = 1;
    });
  }

  function loop(t) {
    if (!running) return;
    var dt = last ? Math.min(t - last, 50) : 16; last = t;
    step(dt); draw();
    requestAnimationFrame(loop);
  }

  build();
  if (reduce) { draw(); }
  else {
    requestAnimationFrame(loop);
    var hero = document.querySelector(".hero");
    hero.addEventListener("pointermove", function (e) { var r = canvas.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
    hero.addEventListener("pointerleave", function () { mouse.x = mouse.y = -9999; });
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (en) {
        var vis = en[0].isIntersecting;
        if (vis && !running) { running = true; last = 0; requestAnimationFrame(loop); }
        running = vis;
      }).observe(hero);
    }
    document.addEventListener("visibilitychange", function () {
      if (document.hidden) running = false; else if (!running) { running = true; last = 0; requestAnimationFrame(loop); }
    });
  }
  var rt;
  window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () { build(); if (reduce) draw(); }, 150); });
})();

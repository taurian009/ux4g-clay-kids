/* UX4G Kids runtime. Plain JS, no dependencies, no inline handlers (CSP: script-src 'self').
   No network calls, no storage of personal data, no analytics. By design. */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Toasts: ux4gKids.toast("Story saved", {kind: "info" | "oops", icon: "check_circle", ms: 4000}) */
  function region() {
    var r = document.querySelector(".ux4g-kids-toasts");
    if (!r) {
      r = document.createElement("div");
      r.className = "ux4g-kids-toasts";
      r.setAttribute("role", "status"); r.setAttribute("aria-live", "polite");
      document.body.appendChild(r);
    }
    return r;
  }
  function toast(text, opts) {
    opts = opts || {};
    var t = document.createElement("div");
    t.className = "ux4g-kids-toast" + (opts.kind ? " ux4g-kids-toast--" + opts.kind : "");
    var i = document.createElement("span");
    i.className = "ux4g-icon-outlined ux4g-kids-toast__icon"; i.setAttribute("aria-hidden", "true");
    i.textContent = opts.icon || (opts.kind === "oops" ? "sentiment_neutral" : "check_circle");
    var m = document.createElement("span"); m.textContent = text;     /* textContent: never HTML */
    var b = document.createElement("button"); b.type = "button"; b.textContent = "OK";
    b.setAttribute("aria-label", "Close message");
    b.addEventListener("click", function () { t.remove(); });
    t.append(i, m, b); region().appendChild(t);
    setTimeout(function () { t.remove(); }, opts.ms || 4500);
    return t;
  }

  /* Parent gate: ux4gKids.gate({onPass, onCancel}). Adult-level arithmetic, 3 misses = 30s lock. */
  function gate(opts) {
    opts = opts || {};
    var a = 12 + Math.floor(Math.random() * 28), b = 6 + Math.floor(Math.random() * 9);
    var answer = String(a * b), lockedUntil = 0, misses = 0;
    var scrim = document.createElement("div"); scrim.className = "ux4g-kids-scrim";
    var card = document.createElement("div"); card.className = "ux4g-kids-card ux4g-kids-dialog ux4g-kids-stack";
    card.setAttribute("role", "dialog"); card.setAttribute("aria-modal", "true"); card.setAttribute("aria-labelledby", "kids-gate-t");
    card.innerHTML = '<h2 id="kids-gate-t">Grown-ups only</h2>' +
      '<p>This part is for a parent or carer. Answer this to open it.</p>' +
      '<div class="ux4g-kids-gate__q" id="kids-gate-q"></div>' +
      '<label class="ux4g-kids-sr-only" for="kids-gate-a">Your answer</label>' +
      '<input class="ux4g-kids-gate__input" id="kids-gate-a" inputmode="numeric" autocomplete="off" pattern="[0-9]*">' +
      '<div class="ux4g-kids-gate__msg" id="kids-gate-m" role="alert"></div>' +
      '<div class="ux4g-kids-grid-2"><button type="button" class="ux4g-kids-btn ux4g-kids-btn--ghost" data-x="cancel">Go back</button>' +
      '<button type="button" class="ux4g-kids-btn" data-x="ok">Open</button></div>';
    scrim.appendChild(card); document.body.appendChild(scrim);
    var q = card.querySelector("#kids-gate-q"), inp = card.querySelector("#kids-gate-a"), msg = card.querySelector("#kids-gate-m");
    q.textContent = a + " \u00d7 " + b + " = ?";
    var opener = document.activeElement;
    var inerted = [].filter.call(document.body.children, function (n) { return n !== scrim && !n.inert; });
    inerted.forEach(function (n) { n.inert = true; });          /* background cannot be tapped or tabbed to */
    function close() { inerted.forEach(function (n) { n.inert = false; }); scrim.remove(); if (opener && opener.focus) opener.focus(); }
    function submit() {
      var now = Date.now();
      if (now < lockedUntil) { msg.textContent = "Please wait " + Math.ceil((lockedUntil - now) / 1000) + " seconds."; return; }
      if (inp.value.trim() === answer) { close(); if (opts.onPass) opts.onPass(); return; }
      misses++; inp.value = "";
      if (misses >= 3) { lockedUntil = now + 30000; misses = 0; msg.textContent = "Locked for 30 seconds. Ask a grown-up to help."; }
      else msg.textContent = "Not quite. Try again.";
    }
    card.addEventListener("click", function (e) {
      var x = e.target.closest("[data-x]"); if (!x) return;
      if (x.dataset.x === "ok") submit(); else { close(); if (opts.onCancel) opts.onCancel(); }
    });
    scrim.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { close(); if (opts.onCancel) opts.onCancel(); }
      if (e.key === "Enter" && e.target === inp) submit();
      if (e.key === "Tab") {                       /* focus trap */
        var f = card.querySelectorAll("button, input"); var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    inp.focus();
    return { close: close };
  }

  /* Hold to confirm: <button data-kids-hold="1200" data-kids-hold-target="#id-or-url">; fires "kids:hold" */
  function initHold(el) {
    var ms = +el.dataset.kidsHold || 1200, start = 0, raf = 0;
    el.classList.add("ux4g-kids-hold");
    function tick() {
      var p = Math.min(1, (performance.now() - start) / ms); el.style.setProperty("--hold", p);
      if (p >= 1) { stop(true); } else raf = requestAnimationFrame(tick);
    }
    function begin() { if (start) return; start = performance.now(); raf = requestAnimationFrame(tick); }
    function stop(done) {
      cancelAnimationFrame(raf); start = 0; el.style.setProperty("--hold", 0);
      if (done === true) el.dispatchEvent(new CustomEvent("kids:hold", { bubbles: true }));
    }
    el.addEventListener("pointerdown", begin);
    ["pointerup", "pointerleave", "pointercancel"].forEach(function (n) { el.addEventListener(n, function () { stop(); }); });
    el.addEventListener("keydown", function (e) { if (e.key === " " || e.key === "Enter") { e.preventDefault(); begin(); } });
    el.addEventListener("keyup", function (e) { if (e.key === " " || e.key === "Enter") stop(); });
    el.addEventListener("contextmenu", function (e) { e.preventDefault(); });
  }

  /* Bottom nav: arrow-key roving, sets aria-current */
  function initNav(nav) {
    var items = [].slice.call(nav.querySelectorAll(".ux4g-kids-nav__item"));
    nav.addEventListener("keydown", function (e) {
      var i = items.indexOf(document.activeElement); if (i < 0) return;
      if (e.key === "ArrowRight") { items[(i + 1) % items.length].focus(); e.preventDefault(); }
      if (e.key === "ArrowLeft") { items[(i - 1 + items.length) % items.length].focus(); e.preventDefault(); }
    });
  }

  /* Googly eyes follow the pointer (skipped under reduced motion) */
  function initEyes() {
    if (reduce) return;
    document.addEventListener("pointermove", function (e) {
      document.querySelectorAll(".ux4g-kids-avatar").forEach(function (av) {
        var r = av.getBoundingClientRect(), dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
        var d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 200) * (r.width * 0.07);
        av.style.setProperty("--px", (dx / d * k).toFixed(1) + "px"); av.style.setProperty("--py", (dy / d * k).toFixed(1) + "px");
      });
    }, { passive: true });
  }

  /* Stars: ux4gKids.stars(el, n, total) updates aria-label and pops the newest */
  function stars(el, n, total) {
    total = total || el.children.length;
    [].forEach.call(el.children, function (s, i) { if (i < n) s.setAttribute("data-on", ""); else s.removeAttribute("data-on"); s.removeAttribute("data-pop"); });
    if (n > 0 && !reduce) el.children[n - 1].setAttribute("data-pop", "");
    el.setAttribute("role", "img"); el.setAttribute("aria-label", n + " of " + total + " stars");
  }

  /* Read aloud via the browser's own speech engine; nothing leaves the device */
  function readAloud(text, lang) {
    if (!("speechSynthesis" in window)) return false;
    speechSynthesis.cancel(); var u = new SpeechSynthesisUtterance(text); u.lang = lang || document.documentElement.lang || "en-IN"; u.rate = .9; speechSynthesis.speak(u); return true;
  }

  function init() {
    document.querySelectorAll("[data-kids-hold]").forEach(initHold);
    document.querySelectorAll(".ux4g-kids-nav").forEach(initNav);
    initEyes();
    document.addEventListener("click", function (e) {
      var g = e.target.closest("[data-kids-gate]");
      if (g) { e.preventDefault(); var href = g.getAttribute("data-kids-gate"); gate({ onPass: function () { if (href && href !== "true") location.href = href; g.dispatchEvent(new CustomEvent("kids:gate-pass", { bubbles: true })); } }); }
      var r = e.target.closest("[data-kids-read]");
      if (r) readAloud(document.querySelector(r.getAttribute("data-kids-read")).textContent);
      var t = e.target.closest("[data-kids-toast]");
      if (t) toast(t.getAttribute("data-kids-toast"), { kind: t.getAttribute("data-kids-toast-kind") || undefined });
      var s = e.target.closest("[data-kids-text]");
      if (s) document.querySelector(".ux4g-kids-screen").setAttribute("data-text", s.getAttribute("data-kids-text"));
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();

  window.ux4gKids = { toast: toast, gate: gate, stars: stars, readAloud: readAloud };
})();

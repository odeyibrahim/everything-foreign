/* PrinceWays — vanilla JS. Contact settings live in site-config.js. (Motion lives in motion.js.) */
(function () {
  "use strict";
  var C = window.PRINCEWAYS_CONFIG || {}, wa = (C.whatsappNumber || "").replace(/\D/g, "");
  var q = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };

  q("[data-cfg=phone]").forEach(function (e) {
    if (C.phoneHref) { e.href = C.phoneHref; e.textContent = C.phoneDisplay; e.hidden = false; }
  });
  q("[data-cfg=wa]").forEach(function (e) {
    if (wa) { e.hidden = false; e.href = "https://wa.me/" + wa + "?text=" + encodeURIComponent("Hello PrinceWays, I'd like a quote."); }
  });
  q("[data-cfg=email]").forEach(function (e) { if (C.email) { e.textContent = C.email; e.href = "mailto:" + C.email; } });
  q("[data-cfg=hours]").forEach(function (e) { if (C.hours) e.textContent = C.hours; });
  var y = document.getElementById("year"); if (y) y.textContent = new Date().getFullYear();

  /* mobile menu */
  var t = document.getElementById("navToggle"), n = document.getElementById("nav");
  function closeMenu() { n.classList.remove("open"); t.setAttribute("aria-expanded", "false"); t.textContent = "Menu"; }
  if (t && n) {
    t.addEventListener("click", function () {
      var o = n.classList.toggle("open"); t.setAttribute("aria-expanded", String(o)); t.textContent = o ? "Close" : "Menu";
    });
    n.addEventListener("click", function (e) { if (e.target.closest("a")) closeMenu(); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && n.classList.contains("open")) { closeMenu(); t.focus(); }
    });
  }

  /* floating quote button (phones/tablets): steps out of the way when the footer or closing call-to-action is on screen */
  var fab = document.querySelector(".fab");
  if (fab && "IntersectionObserver" in window) {
    var seen = [], io = new IntersectionObserver(function (en) {
      en.forEach(function (x) { var i = seen.indexOf(x.target); if (x.isIntersecting && i < 0) seen.push(x.target); if (!x.isIntersecting && i > -1) seen.splice(i, 1); });
      fab.classList.toggle("gone", seen.length > 0);
    });
    q(".site-footer,.cta").forEach(function (e) { io.observe(e); });
  }

  /* quote form: preselect service, validate accessibly, post to Netlify Forms, fall back to a normal POST */
  var f = document.querySelector("form[data-enhance]");
  if (!f) return;
  var svc = new URLSearchParams(location.search).get("service"), sel = f.elements.service;
  if (svc && sel) for (var i = 0; i < sel.options.length; i++) if (sel.options[i].value === svc) sel.selectedIndex = i;

  f.addEventListener("submit", function (e) {
    var bad = null;
    q("[required]", f).forEach(function (el) {
      var v = el.value.trim(), ok = v !== "" && el.checkValidity();
      if (el.name === "phone") ok = v.replace(/\D/g, "").length >= 7;
      el.setAttribute("aria-invalid", ok ? "false" : "true");
      var m = document.getElementById(el.id + "-err"); if (m) m.hidden = ok;
      if (!ok && !bad) bad = el;
    });
    if (bad) { e.preventDefault(); bad.focus(); return; }
    if (!window.fetch) return;
    e.preventDefault();
    var b = f.querySelector("button[type=submit]"), label = b.textContent, se = document.getElementById("sendErr");
    if (se) se.hidden = true;
    b.disabled = true; b.textContent = "Sending…";
    fetch("/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: new URLSearchParams(new FormData(f)).toString() })
      .then(function (r) {
        if (!r.ok) throw new Error("send failed");
        var d = document.getElementById("sent"), w = document.getElementById("sentWa"), x = f.elements;
        f.hidden = true; d.hidden = false; d.focus();
        if (w && wa) {
          w.href = "https://wa.me/" + wa + "?text=" + encodeURIComponent(["Hello PrinceWays — quote request", "Service: " + x.service.value, "Name: " + x.fullname.value, "Phone: " + x.phone.value].join("\n"));
          w.hidden = false;
        }
      })
      .catch(function () { b.disabled = false; b.textContent = label; if (se) { se.hidden = false; } });
  });
})();

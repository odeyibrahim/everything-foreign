/* PrinceWays motion layer: GSAP + ScrollTrigger + Lenis, self-hosted and pinned in /vendor.
   Same recipe as the Muyi10 reference: Lenis only for mouse/trackpad, off for reduced motion,
   stopped while the menu is open, header steps aside on the way down, content rises in once.
   Progressive enhancement: all content is real HTML. js-flag.js opts the page in (html.mo);
   if anything below fails, html.mo is removed and everything is simply visible. */
(function () {
  "use strict";
  var H = document.documentElement;
  var $ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };

  function off(err) {
    if (err && window.console) console.error("motion off:", err);
    H.className = H.className.replace(/\bmo\b/g, "");
    try { if (window.ScrollTrigger) ScrollTrigger.getAll().forEach(function (t) { t.kill(); }); if (window.gsap) gsap.set("[data-hero],[data-rv],[data-wipe],.site-header", { clearProps: "all" }); } catch (e2) {}
  }
  function done(el) { el.classList.add("in"); gsap.set(el, { clearProps: "opacity,transform,clipPath" }); }

  /* wrap every word of a heading (keeps <em>), returns the inner spans */
  function splitWords(el) {
    var out = [];
    (function walk(node) {
      [].slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(" ")); return; }
            var w = document.createElement("span"), i = document.createElement("span");
            w.className = "w"; i.className = "wi"; i.textContent = part; w.appendChild(i); frag.appendChild(w); out.push(i);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1) walk(n);
      });
    })(el);
    return out;
  }

  function run() {
    gsap.registerPlugin(ScrollTrigger);
    var fine = matchMedia("(hover:hover) and (pointer:fine)").matches;
    var nav = document.getElementById("nav"), hd = document.querySelector(".site-header");
    var lenis = null;

    /* ---- Lenis smooth scroll: mouse/trackpad only (Muyi10 settings) ---- */
    if (fine && window.Lenis) {
      lenis = new Lenis({ duration: 1.2, easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); }, wheelMultiplier: 0.9 });
      lenis.on("scroll", ScrollTrigger.update);
      gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
      gsap.ticker.lagSmoothing(0);
      $("textarea,select").forEach(function (e) { e.setAttribute("data-lenis-prevent", ""); });
      if (nav) new MutationObserver(function () { nav.classList.contains("open") ? lenis.stop() : lenis.start(); })
        .observe(nav, { attributes: true, attributeFilter: ["class"] });
      /* in-page anchors keep working: glide there, update the URL, move focus for keyboard and screen-reader users */
      document.addEventListener("click", function (ev) {
        var a = ev.target.closest && ev.target.closest("a[href*='#']");
        if (!a || ev.defaultPrevented || ev.button || ev.metaKey || ev.ctrlKey || ev.shiftKey || a.target) return;
        var u = new URL(a.href, location.href);
        if (u.pathname !== location.pathname || u.hash.length < 2) return;
        var t = document.getElementById(decodeURIComponent(u.hash.slice(1)));
        if (!t) return;
        ev.preventDefault();
        lenis.scrollTo(t, { offset: -(hd ? hd.offsetHeight : 0) });
        history.pushState(null, "", u.hash);
        t.setAttribute("tabindex", "-1"); t.focus({ preventScroll: true });
      });
    }

    /* ---- header steps aside on the way down, returns on the way up (and whenever it gets keyboard focus) ---- */
    if (hd) {
      var gone = false;
      var show = function (d) { gone = false; gsap.to(hd, { yPercent: 0, duration: d || 0.6, ease: "expo.out", overwrite: true }); };
      ScrollTrigger.create({ start: 0, end: "max", onUpdate: function (s) {
        if (nav && nav.classList.contains("open")) return;
        var y = s.scroll();
        if (s.direction === 1 && y > 300 && !gone) { gone = true; gsap.to(hd, { yPercent: -100, duration: 0.6, ease: "expo.out", overwrite: true }); }
        else if ((s.direction === -1 || y < 120) && gone) show();
      } });
      hd.addEventListener("focusin", function () { if (gone) show(0.3); });
    }

    /* ---- hero intro ---- */
    var tl = gsap.timeline({ delay: 0.05, defaults: { ease: "expo.out" } });
    var heroEls = $(".hero [data-hero]"), h1 = heroEls.filter(function (e) { return e.tagName === "H1"; })[0];
    var rest = heroEls.filter(function (e) { return e !== h1; });
    if (h1) {
      var words = splitWords(h1);
      gsap.set(words, { yPercent: 118 });
      gsap.set(h1, { opacity: 1 });
      tl.to(words, { yPercent: 0, duration: 1.25, stagger: 0.07 }, 0);
    }
    if (rest.length) {
      gsap.set(rest, { opacity: 0, y: 26 });
      tl.to(rest, { opacity: 1, y: 0, duration: 1.1, stagger: 0.09 }, 0.3);
    }
    var heroWipes = $(".hero [data-wipe]");
    heroWipes.forEach(function (w) { gsap.set(w, { clipPath: "inset(0 0 100% 0)" }); });
    if (heroWipes.length) tl.to(heroWipes, { clipPath: "inset(0 0 0% 0)", duration: 1.5 }, 0.35);
    tl.eventCallback("onComplete", function () { rest.concat(heroWipes).forEach(done); if (h1) { h1.classList.add("in"); gsap.set(h1, { clearProps: "opacity" }); } });

    /* ---- pictures wipe open as they arrive ---- */
    $("[data-wipe]").filter(function (e) { return !e.closest(".hero"); }).forEach(function (e) {
      gsap.set(e, { clipPath: "inset(0 0 100% 0)" });
      ScrollTrigger.create({ trigger: e, start: "top 92%", once: true, onEnter: function () {
        gsap.to(e, { clipPath: "inset(0 0 0% 0)", duration: 1.5, ease: "expo.out", onComplete: function () { done(e); } });
      } });
    });

    /* ---- everything else rises in together, in order ---- */
    var rv = $("[data-rv]");
    if (rv.length) {
      gsap.set(rv, { opacity: 0, y: 36 });
      ScrollTrigger.batch(rv, { start: "top 93%", once: true, onEnter: function (b) {
        gsap.to(b, { opacity: 1, y: 0, duration: 1.1, ease: "expo.out", stagger: 0.09, overwrite: true, onComplete: function () { b.forEach(done); } });
      } });
    }

    /* ---- gentle photo drift (desktop pointer only) ---- */
    if (fine) $(".pw img").forEach(function (i) {
      gsap.fromTo(i, { yPercent: -6, scale: 1.14 }, { yPercent: 6, scale: 1.14, ease: "none",
        scrollTrigger: { trigger: i.parentNode, start: "top bottom", end: "bottom top", scrub: true } });
    });

    /* ---- signature moment: the route line draws as you scroll and links Haulage, Moving, Logistics ---- */
    var band = document.querySelector(".routeband");
    if (band && getComputedStyle(band).display !== "none") {
      var base = band.querySelector(".r-base"), prog = band.querySelector(".r-prog"), dot = band.querySelector(".r-dot"), ring = band.querySelector(".r-ring");
      var nodes = $(".r-node", band), cards = $(".grid3 .svc", band.parentNode), L = base.getTotalLength(), N = 500;
      var marks = nodes.map(function (n) {              /* where along the line each node sits (0..1) */
        var cx = +n.getAttribute("cx"), cy = +n.getAttribute("cy"), best = 0, bd = 1e9;
        for (var s = 0; s <= N; s++) { var p = base.getPointAtLength(L * s / N), d = Math.pow(p.x - cx, 2) + Math.pow(p.y - cy, 2); if (d < bd) { bd = d; best = s / N; } }
        return best;
      });
      var o = { p: 0 };
      var render = function () {
        var pt = base.getPointAtLength(L * o.p);
        prog.style.strokeDashoffset = 1 - o.p;
        dot.setAttribute("cx", pt.x); dot.setAttribute("cy", pt.y); ring.setAttribute("cx", pt.x); ring.setAttribute("cy", pt.y);
        dot.style.opacity = o.p > 0.003 && o.p < 0.997 ? 1 : 0;
        marks.forEach(function (m, i) {
          var lit = o.p >= m - 0.004;
          nodes[i].classList.toggle("lit", lit);
          if (cards[i]) cards[i].classList.toggle("lit", lit);
        });
      };
      render();
      gsap.to(o, { p: 1, ease: "none", onUpdate: render, scrollTrigger: { trigger: band, start: "top 78%", end: "+=440", scrub: 0.6 } });
    }

    /* ---- housekeeping ---- */
    addEventListener("load", function () { ScrollTrigger.refresh(); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { ScrollTrigger.refresh(); });
    H.className += " gs";
  }

  function init() {
    if (!/\bmo\b/.test(H.className)) return;               /* reduced motion, no IntersectionObserver, or too slow to start */
    if (!window.gsap || !window.ScrollTrigger) return off("gsap missing");
    try { run(); } catch (err) { off(err); }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();

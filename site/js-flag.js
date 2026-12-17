/* Runs first, blocks nothing. Marks the page as JS-capable and, unless the visitor prefers reduced motion,
   opts in to the motion layer (html.mo). If motion.js has not started within 3s the opt-in is withdrawn,
   so content can never stay hidden. */
(function () {
  var h = document.documentElement;
  h.className += " js";
  if (!window.IntersectionObserver || (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches)) return;
  h.className += " mo";
  setTimeout(function () { if (!/\bgs\b/.test(h.className)) h.className = h.className.replace(/\bmo\b/g, ""); }, 3000);
})();

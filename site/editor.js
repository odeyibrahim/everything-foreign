/* PrinceWays site editor — adapted from the Muyi10 site editor.
   Owner opens it with the discreet "Site editor" link in the footer, sets a
   password the first time (stored hashed, this browser only), then:
   click any heading/paragraph to type, click a photo/logo to replace
   it, +/- paragraph, A-/A+ for size. Edits save in this browser
   (localStorage). Use "Export page" to download the page with edits
   baked in, then replace that file on the host so everyone sees them. */
(function () {
  "use strict";
  var K = "pw_ed_v3", REV = "v3-logo1", L = null;
  try { L = JSON.parse(localStorage.getItem(K)); } catch (e) { L = null; }
  var auth = L && L.auth ? L.auth : null; /* password survives revisions */
  if (!L || L.base !== REV) L = { base: REV, text: {}, img: {}, fs: {}, add: [], auth: auth };
  L.text = L.text || {}; L.img = L.img || {}; L.fs = L.fs || {}; L.add = L.add || [];
  function save() { try { localStorage.setItem(K, JSON.stringify(L)); return true; } catch (e) { return false; } }
  function say(m) { var el = document.getElementById("pw-msg"); if (el) el.textContent = m; }

  /* --- password hashing (same scheme as Muyi10: SHA-256 of salt+":"+pw) --- */
  function hash(s, pw) {
    var str = s + ":" + pw;
    if (window.crypto && crypto.subtle) return crypto.subtle.digest("SHA-256", new TextEncoder().encode(str)).then(function (b) {
      return [].map.call(new Uint8Array(b), function (x) { return ("0" + x.toString(16)).slice(-2); }).join("");
    });
    var h1 = 0xdeadbeef, h2 = 0x41c6ce57;
    for (var i = 0; i < str.length; i++) { var c = str.charCodeAt(i); h1 = Math.imul(h1 ^ c, 2654435761); h2 = Math.imul(h2 ^ c, 1597334677); }
    h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
    h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
    return Promise.resolve((4294967296 * (2097151 & h2) + (h1 >>> 0)).toString(16));
  }
  function mk(pw) {
    var s = Math.random().toString(36).slice(2) + Date.now().toString(36);
    return hash(s, pw).then(function (h) { return { s: s, h: h }; });
  }

  /* --- sanitise edited HTML (Muyi10 clean(): text, em, strong, br, safe links only) --- */
  function esc(s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function clean(h) {
    var t = document.createElement("template"); t.innerHTML = h;
    function w(n) {
      var o = "";
      [].forEach.call(n.childNodes, function (c) {
        if (c.nodeType === 3) o += esc(c.nodeValue);
        else if (c.nodeType === 1) {
          var g = c.nodeName.toLowerCase(), m = { i: "em", em: "em", b: "strong", strong: "strong" }[g];
          if (m) o += "<" + m + ">" + w(c) + "</" + m + ">";
          else if (g === "br") o += "<br>";
          else if (g === "a") { var u = c.getAttribute("href") || ""; o += /^(https?:|mailto:|tel:|#|\/)/.test(u) ? '<a href="' + esc(u) + '">' + w(c) + "</a>" : w(c); }
          else o += w(c); /* unwrap everything else (incl. motion word spans) */
        }
      });
      return o;
    }
    return w(t.content);
  }
  function shrink(file, cb) {
    var r = new FileReader();
    r.onload = function () {
      var i = new Image();
      i.onload = function () {
        var s = Math.min(1, 1600 / Math.max(i.width, i.height)), cv = document.createElement("canvas");
        cv.width = Math.round(i.width * s); cv.height = Math.round(i.height * s);
        cv.getContext("2d").drawImage(i, 0, 0, cv.width, cv.height);
        cb(cv.toDataURL("image/jpeg", .82));
      };
      i.onerror = function () { cb(null); };
      i.src = r.result;
    };
    r.onerror = function () { cb(null); };
    r.readAsDataURL(file);
  }

  /* --- element identification + applying saved edits --- */
  var PAGE = location.pathname;
  var SEL = "main h1, main h2, main h3, main p, main li, main summary, .tag, .kick, footer .fgrid p";
  function editable() {
    return [].slice.call(document.querySelectorAll(SEL)).filter(function (el) {
      return !el.closest("form") && !el.classList.contains("sr-only");
    });
  }
  function assignIds() {
    editable().forEach(function (el, i) { el.setAttribute("data-pwed", PAGE + "/" + el.tagName.toLowerCase() + "/" + i); });
    [].slice.call(document.querySelectorAll("main img, .logo img")).forEach(function (el, i) {
      el.setAttribute("data-pwimg", PAGE + "/img/" + i);
    });
  }
  function byId(id) { return document.querySelector('[data-pwed="' + id.replace(/"/g, "") + '"]'); }
  function applyEdits() {
    assignIds();
    [].slice.call(document.querySelectorAll("[data-pwed]")).forEach(function (el) {
      var id = el.getAttribute("data-pwed");
      if (L.text[id] !== undefined) el.innerHTML = L.text[id];
    });
    L.add.filter(function (a) { return a.page === PAGE; }).forEach(function (a) {
      var after = byId(a.after); if (!after) return;
      after.insertAdjacentHTML("afterend", '<p data-pwed="' + esc(a.id) + '" data-added="1">' + a.html + "</p>");
    });
    [].slice.call(document.querySelectorAll("[data-pwed]")).forEach(function (el) {
      var id = el.getAttribute("data-pwed"), v = L.fs[id];
      if (v && v !== 100) el.style.zoom = v / 100;
    });
    [].slice.call(document.querySelectorAll("[data-pwimg]")).forEach(function (el) {
      var id = el.getAttribute("data-pwimg");
      if (L.img[id]) { el.src = L.img[id]; el.removeAttribute("srcset"); el.removeAttribute("sizes"); }
    });
  }

  /* --- editor UI --- */
  var cur = null, editing = false, targetImg = null;
  var bar = document.createElement("div"); bar.id = "pw-bar"; bar.hidden = true;
  bar.innerHTML = '<button type="button" data-act="edit" class="on">&#9998; Edit text</button>' +
    '<button type="button" data-act="img">&#128247; Replace image</button>' +
    '<button type="button" data-act="addp">+ Paragraph</button>' +
    '<button type="button" data-act="delp" class="danger">− Paragraph</button>' +
    '<button type="button" data-act="sm">A−</button><button type="button" data-act="lg">A+</button>' +
    '<button type="button" data-act="export">Export page</button>' +
    '<button type="button" data-act="reset" class="danger">Reset edits</button>' +
    '<button type="button" data-act="lock">Lock</button>' +
    '<span id="pw-msg">Click a heading or paragraph and type. Click a photo or the logo to replace it.</span>';
  /* entry point is the discreet "Site editor" text link in the footer (built into every page);
     fall back to adding it to the footer bottom row if an older exported page lacks it */
  var editBtn = document.getElementById("pw-edit-link");
  if (!editBtn) {
    editBtn = document.createElement("a"); editBtn.href = "#"; editBtn.id = "pw-edit-link"; editBtn.textContent = "Site editor";
    var fhost = document.querySelector(".fbot p:last-of-type") || document.querySelector(".site-footer");
    if (fhost) { if (fhost.tagName === "P") fhost.insertAdjacentHTML("beforeend", " · "); fhost.appendChild(editBtn); }
  }
  var dlg = document.createElement("div"); dlg.id = "pw-dlg";
  dlg.innerHTML = '<div class="pw-box" role="dialog" aria-modal="true"><div class="pw-c"></div></div>';
  var file = document.createElement("input"); file.type = "file"; file.id = "pw-file"; file.accept = "image/*";
  function openDlg(html) { var c = dlg.querySelector(".pw-c"); c.innerHTML = html; dlg.classList.add("on"); return c; }
  function closeDlg() { dlg.classList.remove("on"); }
  dlg.addEventListener("mousedown", function (e) { if (e.target === dlg) closeDlg(); });

  function setSel(el) {
    [].forEach.call(document.querySelectorAll(".pw-sel"), function (e) { e.classList.remove("pw-sel"); });
    cur = el; if (el) el.classList.add("pw-sel");
  }
  function setEditing(on) {
    editing = on;
    document.documentElement.classList.toggle("pwed", on);
    bar.querySelector('[data-act="edit"]').classList.toggle("on", on);
    editable().forEach(function (el) {
      el.contentEditable = on ? "true" : "false"; el.spellcheck = on;
      if (!el._pwbound) {
        el._pwbound = true; el._o = clean(el.innerHTML);
        el.addEventListener("focus", function () { setSel(el); });
        el.addEventListener("click", function (e) { if (editing) { e.preventDefault(); setSel(el); } });
        el.addEventListener("keydown", function (e) { if (e.key === "Enter") e.preventDefault(); if (e.key === "Escape") { el.blur(); } });
        el.addEventListener("paste", function (e) {
          e.preventDefault();
          var t = (e.clipboardData || window.clipboardData).getData("text/plain").replace(/\s*[\r\n]+\s*/g, " ");
          document.execCommand("insertText", false, t);
        });
        el.addEventListener("blur", function () {
          var h = clean(el.innerHTML);
          if (h === el._o) return;
          el._o = h; el.innerHTML = h;
          var id = el.getAttribute("data-pwed");
          if (el.hasAttribute("data-added")) {
            var rec = L.add.filter(function (a) { return a.id === id; })[0];
            if (rec) rec.html = h;
          } else if (id) { L.text[id] = h; }
          if (!save()) say("Browser storage is full — export this page before adding more/larger images.");
          else say("Saved in this browser. Use Export page to publish it for everyone.");
        });
      }
      if (on) el._o = clean(el.innerHTML);
    });
    say(on ? "Edit mode on — click text and type. Click a photo/logo to replace it." : "Edit mode off.");
  }

  function addPara() {
    var anchor = (cur && document.body.contains(cur)) ? cur : editable().filter(function (e) { return e.tagName === "P"; })[0];
    if (!anchor) { say("No paragraph to add after on this page."); return; }
    var id = PAGE + "/added/" + Date.now().toString(36);
    var afterId = anchor.getAttribute("data-pwed");
    var html = "New paragraph. Start typing to replace this text.";
    L.add.push({ page: PAGE, after: afterId, id: id, html: html });
    if (!save()) { say("Browser storage is full."); return; }
    anchor.insertAdjacentHTML("afterend", '<p data-pwed="' + esc(id) + '" data-added="1">' + html + "</p>");
    setEditing(true);
    var el = byId(id); if (el) { el.contentEditable = "true"; el._o = clean(el.innerHTML); setSel(el); el.focus(); document.body.scrollTop = 0; el.scrollIntoView({ block: "center" }); }
    say("Paragraph added — type, then Export page to publish.");
  }
  function delPara() {
    if (!cur || cur.tagName !== "P") { say("Click a paragraph first, then delete."); return; }
    if (!confirm("Delete this paragraph? (Export to make the deletion permanent for everyone.)")) return;
    var id = cur.getAttribute("data-pwed");
    L.add = L.add.filter(function (a) { return a.id !== id; });
    if (id) delete L.text[id];
    cur.remove(); cur = null; save(); say("Paragraph deleted in this browser.");
  }
  function zoom(d) {
    if (!cur) { say("Click a heading or paragraph first."); return; }
    var id = cur.getAttribute("data-pwed"), v = Math.max(50, Math.min(200, (L.fs[id] || 100) + d));
    if (v === 100) delete L.fs[id]; else L.fs[id] = v;
    cur.style.zoom = v === 100 ? "" : v / 100; save(); say("Size " + v + "% for the selected text.");
  }
  function exportPage() {
    var clone = document.documentElement.cloneNode(true);
    ["pw-bar", "pw-dlg", "pw-file"].forEach(function (id) { var n = clone.querySelector("#" + id); if (n) n.remove(); }); /* footer "Site editor" link stays in the export */
    clone.className = clone.className.replace(/\bpwed\b/g, "").replace(/\bmo\b/g, "").trim();
    clone.querySelectorAll("[contenteditable]").forEach(function (el) { el.removeAttribute("contenteditable"); el.removeAttribute("spellcheck"); });
    clone.querySelectorAll(".pw-sel").forEach(function (el) { el.classList.remove("pw-sel"); });
    clone.querySelectorAll("[data-rv],[data-hero],[data-wipe],[data-pwed],.site-header").forEach(function (el) { el.removeAttribute("style"); });
    clone.querySelectorAll("[data-pwed]").forEach(function (el) { el.innerHTML = clean(el.innerHTML); });
    var name = PAGE === "/" ? "index.html" : PAGE.replace(/\//g, "").replace(/\/$/, "") + ".html" || "index.html";
    if (PAGE === "/") name = "index.html";
    var blob = new Blob(["<!DOCTYPE html>\n" + clone.outerHTML], { type: "text/html" });
    var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    say("Exported " + name + " — replace that file on the host (same folder) so everyone sees your edits.");
  }

  bar.addEventListener("click", function (e) {
    var b = e.target.closest("button[data-act]"); if (!b) return;
    var act = b.getAttribute("data-act");
    if (act === "edit") setEditing(!editing);
    else if (act === "img") { say("Now click a photo or the logo to replace it."); if (!editing) setEditing(true); }
    else if (act === "addp") addPara();
    else if (act === "delp") delPara();
    else if (act === "sm") zoom(-10);
    else if (act === "lg") zoom(10);
    else if (act === "export") exportPage();
    else if (act === "reset") {
      if (confirm("Discard every edit made in this browser? (Your password stays.)")) {
        var a = L.auth; L = { base: REV, text: {}, img: {}, fs: {}, add: [], auth: a }; save(); location.reload();
      }
    } else if (act === "lock") {
      setEditing(false); bar.hidden = true; editBtn.hidden = false; sessionStorage.removeItem("pw_unlocked");
    }
  });
  document.addEventListener("click", function (e) {
    if (!editing) return;
    var img = e.target.closest("[data-pwimg]");
    if (img) { e.preventDefault(); targetImg = img; file.click(); }
  }, true);
  file.addEventListener("change", function () {
    var f = file.files[0]; file.value = ""; if (!f || !targetImg) return;
    shrink(f, function (d) {
      if (!d) { say("Could not read that image."); return; }
      var id = targetImg.getAttribute("data-pwimg");
      targetImg.src = d; targetImg.removeAttribute("srcset"); targetImg.removeAttribute("sizes");
      if (id) L.img[id] = d;
      if (!save()) say("Image shown here, but browser storage is full — Export page now, or use a smaller image.");
      else say("Image replaced in this browser. Export page to publish.");
    });
  });

  function unlock(openEditor) {
    if (sessionStorage.getItem("pw_unlocked") === "1") { bar.hidden = false; editBtn.hidden = true; setEditing(true); return; }
    if (!L.auth) {
      var c = openDlg('<p class="pw-t">First-time editor setup</p><p class="pw-h">Choose a password for the site editor (at least 8 characters). It is stored hashed, in this browser only.</p>' +
        '<label>Password<input id="pw-a" type="password" autocomplete="new-password"></label>' +
        '<label>Repeat<input id="pw-b" type="password" autocomplete="new-password"></label>' +
        '<p class="pw-err"></p><div class="pw-row"><button type="button" class="pw-cancel">Cancel</button><button type="button" class="pw-go">Set password</button></div>');
      c.querySelector(".pw-cancel").onclick = closeDlg;
      c.querySelector(".pw-go").onclick = function () {
        var a = c.querySelector("#pw-a").value, b = c.querySelector("#pw-b").value;
        if (a.length < 8 || a !== b) { c.querySelector(".pw-err").textContent = "Passwords must match and be at least 8 characters."; return; }
        mk(a).then(function (r) { L.auth = r; save(); closeDlg(); sessionStorage.setItem("pw_unlocked", "1"); bar.hidden = false; editBtn.hidden = true; say("Password set. Click text and type."); if (openEditor) setEditing(true); });
      };
      var i1 = c.querySelector("#pw-a"); if (i1) i1.focus();
      return;
    }
    var d = openDlg('<p class="pw-t">Site editor</p><p class="pw-h">Enter the editor password to unlock editing on this page.</p>' +
      '<label>Password<input id="pw-p" type="password" autocomplete="current-password"></label>' +
      '<p class="pw-err"></p><div class="pw-row"><button type="button" class="pw-cancel">Cancel</button><button type="button" class="pw-go">Unlock</button></div>');
    d.querySelector(".pw-cancel").onclick = closeDlg;
    function go() {
      hash(L.auth.s, d.querySelector("#pw-p").value).then(function (h) {
        if (h === L.auth.h) { closeDlg(); sessionStorage.setItem("pw_unlocked", "1"); bar.hidden = false; editBtn.hidden = true; if (openEditor) setEditing(true); }
        else d.querySelector(".pw-err").textContent = "Wrong password.";
      });
    }
    d.querySelector(".pw-go").onclick = go;
    var ip = d.querySelector("#pw-p"); ip.addEventListener("keydown", function (e) { if (e.key === "Enter") go(); }); ip.focus();
  }
  editBtn.addEventListener("click", function (e) { e.preventDefault(); unlock(true); });

  function init() {
    applyEdits();
    document.body.appendChild(bar); document.body.appendChild(dlg); document.body.appendChild(file);
    if (sessionStorage.getItem("pw_unlocked") === "1" && L.auth) { bar.hidden = false; editBtn.hidden = true; }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();

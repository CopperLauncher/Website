/* Copper wiki: theme toggle, mobile menu, page filter, table of contents highlight, copy buttons */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var root = document.documentElement;

  /* Theme */
  var moon = $("#themeIconMoon"), sun = $("#themeIconSun"), btn = $("#themeBtn");
  function isDark() {
    var t = root.dataset.theme;
    if (t) return t === "dark";
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  }
  function paint() { if (moon) moon.hidden = isDark(); if (sun) sun.hidden = !isDark(); }
  if (btn) btn.addEventListener("click", function () {
    var next = isDark() ? "light" : "dark";
    root.dataset.theme = next;
    try { localStorage.setItem("copper.theme", next); } catch (e) {}
    paint();
  });
  paint();

  /* Mobile menu */
  var toggle = $("#sideToggle"), side = $("#side");
  if (toggle && side) toggle.addEventListener("click", function () {
    var open = side.getAttribute("data-open") !== "true";
    side.setAttribute("data-open", open ? "true" : "false");
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  });

  /* Sidebar filter */
  var sf = $("#sideFilter");
  if (sf) sf.addEventListener("input", function () {
    var q = sf.value.trim().toLowerCase();
    $$(".side__group").forEach(function (g) {
      var any = false;
      $$("a", g).forEach(function (a) {
        var show = !q || a.textContent.toLowerCase().indexOf(q) !== -1;
        a.hidden = !show; if (show) any = true;
      });
      $$(".side__sub", g).forEach(function (s) { s.hidden = !!q; });
      g.hidden = !any;
    });
  });

  /* Hub filter */
  var hf = $("#hubFilter");
  if (hf) hf.addEventListener("input", function () {
    var q = hf.value.trim().toLowerCase();
    $$(".hub-card").forEach(function (c) {
      var any = false;
      $$("li", c).forEach(function (li) {
        var show = !q || li.textContent.toLowerCase().indexOf(q) !== -1;
        li.hidden = !show; if (show) any = true;
      });
      c.hidden = !any;
    });
  });

  /* Table of contents highlight */
  var toc = $$(".toc a");
  if (toc.length && "IntersectionObserver" in window) {
    var map = {};
    toc.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          toc.forEach(function (a) { a.removeAttribute("aria-current"); });
          var a = map[e.target.id]; if (a) a.setAttribute("aria-current", "true");
        }
      });
    }, { rootMargin: "-10% 0px -80% 0px" });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) obs.observe(el); });
  }

  /* Copy buttons on code blocks */
  $$(".md pre").forEach(function (pre) {
    if (!navigator.clipboard) return;
    var b = document.createElement("button");
    b.type = "button"; b.className = "copy-btn"; b.textContent = "Copy";
    b.addEventListener("click", function () {
      navigator.clipboard.writeText(pre.innerText.replace(/\s+$/, "")).then(function () {
        b.textContent = "Copied"; setTimeout(function () { b.textContent = "Copy"; }, 1500);
      });
    });
    pre.style.position = "relative";
    pre.appendChild(b);
  });
})();

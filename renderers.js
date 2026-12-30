/* Copper Renderer plugins — resolve each card's Download button to the
   project's latest GitHub release asset, live. Cached 1h per repo in
   localStorage; falls back to the release page when the API is unreachable
   or a project ships no downloadable asset. No dependencies. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var root = document.documentElement;
  function store(key, val) {
    try { if (val === undefined) return localStorage.getItem(key); localStorage.setItem(key, val); } catch (e) {}
    return null;
  }

  /* Theme (mirrors index.js) */
  function isDark() {
    var t = root.dataset.theme;
    if (t === "dark") return true;
    if (t === "light") return false;
    return window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches;
  }
  function syncThemeIcons() {
    var dark = isDark();
    var moon = $("#themeIconMoon"), sun = $("#themeIconSun");
    if (moon) moon.toggleAttribute("hidden", dark);
    if (sun) sun.toggleAttribute("hidden", !dark);
  }
  var themeBtn = $("#themeBtn");
  if (themeBtn) themeBtn.addEventListener("click", function () {
    var next = isDark() ? "light" : "dark";
    root.dataset.theme = next;
    store("copper.theme", next);
    syncThemeIcons();
  });
  syncThemeIcons();

  /* Latest-release resolution */
  var TTL = 60 * 60 * 1000;
  var CACHE_PREFIX = "copper.rp.v1.";
  var cards = $$("[data-repo]");
  var status = $("#rpStatus");
  var resolved = 0, direct = 0;

  function pickAsset(assets, card) {
    var patterns = [card.getAttribute("data-asset"), card.getAttribute("data-fallback-asset")];
    for (var i = 0; i < patterns.length; i++) {
      if (!patterns[i]) continue;
      var re;
      try { re = new RegExp(patterns[i], "i"); } catch (e) { continue; }
      for (var j = 0; j < assets.length; j++) {
        if (re.test(assets[j].name || "")) return assets[j];
      }
    }
    for (var k = 0; k < assets.length; k++) {
      if (/\.apk$/i.test(assets[k].name || "")) return assets[k];
    }
    return null;
  }

  function applyCard(card, data) {
    var btn = $("[data-rp-download]", card);
    var ver = $("[data-rp-ver]", card);
    var repo = card.getAttribute("data-repo");
    if (!btn) return;
    if (!data) {
      if (ver) ver.textContent = "Latest release: could not be checked — button opens the releases page.";
      return;
    }
    resolved++;
    var asset = pickAsset(data.assets || [], card);
    if (asset && asset.browser_download_url) {
      btn.href = asset.browser_download_url;
      direct++;
      if (ver) ver.textContent = "Latest: " + data.tag_name + " · " + asset.name;
    } else {
      btn.href = "https://github.com/" + repo + "/releases/latest";
      var label = $("span", btn);
      if (label) label.textContent = "View latest release";
      if (ver) ver.textContent = "Latest: " + data.tag_name + " (no direct APK asset — opens the release page)";
    }
  }

  function fetchLatest(repo) {
    var key = CACHE_PREFIX + repo;
    var cached = null;
    try { cached = JSON.parse(store(key)); } catch (e) {}
    if (cached && cached.data && Date.now() - (cached.at || 0) < TTL) {
      return Promise.resolve(cached.data);
    }
    if (!window.fetch) return Promise.resolve(cached ? cached.data : null);
    return fetch("https://api.github.com/repos/" + repo + "/releases/latest", {
      headers: { Accept: "application/vnd.github+json" }
    }).then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    }).then(function (data) {
      var slim = {
        tag_name: data.tag_name,
        html_url: data.html_url,
        assets: (data.assets || []).map(function (a) {
          return { name: a.name, browser_download_url: a.browser_download_url };
        })
      };
      store(key, JSON.stringify({ at: Date.now(), data: slim }));
      return slim;
    }).catch(function () {
      return cached ? cached.data : null;
    });
  }

  if (!cards.length) return;
  var byRepo = {};
  cards.forEach(function (c) {
    var repo = c.getAttribute("data-repo");
    (byRepo[repo] = byRepo[repo] || []).push(c);
  });
  var repos = Object.keys(byRepo);
  var done = 0;
  repos.forEach(function (repo) {
    fetchLatest(repo).then(function (data) {
      byRepo[repo].forEach(function (c) { applyCard(c, data); });
      done++;
      if (status && done === repos.length) {
        status.textContent = direct
          ? direct + " download" + (direct === 1 ? "" : "s") + " point straight at the latest release asset. Buttons that open a release page have no direct APK asset upstream."
          : "GitHub could not be reached right now — every button opens that project's latest release page instead.";
      }
    });
  });
})();

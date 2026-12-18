// SPDX-License-Identifier: Apache-2.0
// Skillverket – progressiv förbättring. Sidorna fungerar utan JavaScript; här läggs
// temaväxling, mobilmeny, kopieringsknappar, flikar, galleri- och katalogfilter till.
// Inga externa beroenden. Texter kommer från sidans #sv-i18n (genererad från website/i18n/).
(function () {
  "use strict";
  var doc = document.documentElement;
  var T = {};
  try { T = JSON.parse(document.getElementById("sv-i18n").textContent); } catch (e) { /* standardtexter nedan */ }
  function t(k, fallback) { return T[k] || fallback || k; }
  var ASSETS = doc.getAttribute("data-assets") || "assets/";
  var SPRITE = doc.getAttribute("data-sprite") || ASSETS + "icons.svg";
  function ico(name, size) {
    return '<svg class="ico" width="' + (size || 16) + '" height="' + (size || 16) + '" aria-hidden="true" focusable="false"><use href="' + SPRITE + "#i-" + name + '"></use></svg>';
  }
  var live = document.createElement("div");
  live.className = "visually-hidden"; live.setAttribute("aria-live", "polite");
  document.body.appendChild(live);
  function say(msg) { live.textContent = ""; setTimeout(function () { live.textContent = msg; }, 30); }

  // ---------------------------------------------------------------- färgläge
  var themeBtn = document.querySelector(".theme-toggle");
  function effective() {
    var a = doc.getAttribute("data-theme");
    if (a) return a;
    return window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  function labelTheme() {
    if (!themeBtn) return;
    var dark = effective() === "dark";
    themeBtn.setAttribute("aria-label", dark ? t("theme_to_light", "Byt till ljust läge") : t("theme_to_dark", "Byt till mörkt läge"));
    themeBtn.setAttribute("aria-pressed", dark ? "true" : "false");
  }
  if (themeBtn) {
    themeBtn.hidden = false;
    labelTheme();
    themeBtn.addEventListener("click", function () {
      var next = effective() === "dark" ? "light" : "dark";
      doc.setAttribute("data-theme", next);
      try { localStorage.setItem("skillverket-tema", next); } catch (e) { /* ignorera */ }
      labelTheme();
    });
  }

  // ---------------------------------------------------------------- mobilmeny
  var menuBtn = document.querySelector(".menu-toggle");
  var nav = document.getElementById("huvudmeny");
  if (menuBtn && nav) {
    function setMenu(open) {
      nav.classList.toggle("open", open);
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      menuBtn.setAttribute("aria-label", open ? t("menu_close", "Stäng menyn") : t("menu_open", "Öppna menyn"));
    }
    menuBtn.addEventListener("click", function () { setMenu(!nav.classList.contains("open")); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("open")) { setMenu(false); menuBtn.focus(); } });
  }

  // ---------------------------------------------------------------- kopiera
  function copyText(text, btn) {
    function done() {
      var lbl = btn.querySelector(".lbl");
      if (lbl) lbl.textContent = t("copied", "Kopierat");
      btn.classList.add("ok");
      say(t("copied_sr", "Kopierat till urklipp"));
      setTimeout(function () { if (lbl) lbl.textContent = t("copy", "Kopiera"); btn.classList.remove("ok"); }, 1800);
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(); });
    } else { fallback(); }
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select();
      try { document.execCommand("copy"); done(); } catch (e) { say(t("copy_failed", "Kunde inte kopiera")); }
      document.body.removeChild(ta);
    }
  }
  function copyButton(cls, label) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "copy " + (cls || "");
    b.innerHTML = ico("copy", 15) + '<span class="lbl">' + t("copy", "Kopiera") + "</span>";
    b.setAttribute("aria-label", label || t("copy_code", "Kopiera koden"));
    return b;
  }
  function addCopy(root) {
    Array.prototype.forEach.call((root || document).querySelectorAll("pre"), function (pre) {
      if (pre.parentNode.classList.contains("code")) return;
      var box = document.createElement("div"); box.className = "code";
      pre.parentNode.insertBefore(box, pre); box.appendChild(pre);
      var b = copyButton("", t("copy_code", "Kopiera koden"));
      b.addEventListener("click", function () { copyText(pre.innerText.replace(/\n$/, ""), b); });
      box.appendChild(b);
    });
    Array.prototype.forEach.call((root || document).querySelectorAll(".prompts li"), function (li) {
      if (li.querySelector(".copy")) return;
      var text = li.textContent.trim();
      var b = copyButton("light", t("copy_prompt", "Kopiera exempelfrågan"));
      b.addEventListener("click", function () { copyText(text, b); });
      li.appendChild(b);
    });
  }
  addCopy(document);

  // ---------------------------------------------------------------- flikar (WAI-ARIA tabs)
  Array.prototype.forEach.call(document.querySelectorAll(".tabs"), function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll('[role="tab"]'));
    function select(tab) {
      tabs.forEach(function (x) {
        var on = x === tab;
        x.setAttribute("aria-selected", on ? "true" : "false");
        x.tabIndex = on ? 0 : -1;
        document.getElementById(x.getAttribute("aria-controls")).hidden = !on;
      });
    }
    tabs.forEach(function (x, i) {
      x.addEventListener("click", function () { select(x); });
      x.addEventListener("keydown", function (e) {
        var n = null;
        if (e.key === "ArrowRight") n = tabs[(i + 1) % tabs.length];
        if (e.key === "ArrowLeft") n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === "Home") n = tabs[0];
        if (e.key === "End") n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n); n.focus(); }
      });
    });
  });

  // ---------------------------------------------------------------- galleri: filtrera på filformat
  (function () {
    var form = document.getElementById("gallery-filter");
    if (!form) return;
    var items = document.querySelectorAll("#gallery .demo");
    var out = document.getElementById("gallery-count");
    form.addEventListener("change", function () {
      var on = Array.prototype.map.call(form.querySelectorAll("input:checked"), function (i) { return i.value; });
      var n = 0;
      Array.prototype.forEach.call(items, function (li) {
        var kinds = (li.getAttribute("data-kinds") || "").split(" ");
        li.hidden = on.length > 0 && !on.some(function (k) { return kinds.indexOf(k) !== -1; });
        if (!li.hidden) n++;
      });
      if (out) out.textContent = n + " " + t("examples", "exempel");
    });
  })();

  // ---------------------------------------------------------------- katalog
  var root = document.getElementById("catalog");
  if (!root) return;
  var form = document.getElementById("filters");
  var q = document.getElementById("q");
  var list = document.getElementById("results");
  var countEl = document.getElementById("count");
  var sortSel = document.getElementById("sort");
  var chipsEl = document.getElementById("chips");
  var emptyEl = document.getElementById("empty");
  var moreRow = document.getElementById("more-row");
  var moreBtn = document.getElementById("more");
  var hintEl = document.getElementById("search-hint");
  var tpl = document.getElementById("card-tpl").innerHTML;
  var PAGE = 24;
  var data = null, shownN = PAGE, view = "grid";

  function norm(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  // Enkel svensk stamning: kapa vanliga ändelser så att "enkäter", "granska" och "analysera"
  // matchar "enkät", "granskning" och "analys".
  var SUFFIX = ["arnas", "ernas", "ornas", "andet", "arna", "erna", "orna", "ande", "ende", "ning", "era", "ade", "het", "ar", "er", "or", "en", "et", "na", "a", "s", "e"];
  function stem(w) {
    if (w.length < 5) return w;
    for (var i = 0; i < SUFFIX.length; i++) {
      var s = SUFFIX[i];
      if (w.length - s.length >= 4 && w.slice(-s.length) === s) return w.slice(0, -s.length);
    }
    return w;
  }
  function render(s) {
    // Mallen har data-tpl-href i stället för href, så att sökmotorer inte följer {{href}} (website.py).
    return tpl.replace(/\{\{(\w+)\}\}/g, function (_, k) { return esc(s.d[k]); }).replace(/ data-tpl-href="/g, " href=\"");
  }

  function facets() { return data.facets; }
  function selected() {
    var sel = {};
    facets().forEach(function (f) {
      sel[f.key] = Array.prototype.map.call(form.querySelectorAll('input[name="' + f.key + '"]:checked'), function (i) { return i.value; });
    });
    return sel;
  }
  function passes(s, f, vals) {
    if (!vals.length) return true;
    var have = s.f[f.key] || [];
    if (f.match === "all") return vals.every(function (v) { return have.indexOf(v) !== -1; });
    return vals.some(function (v) { return have.indexOf(v) !== -1; });
  }

  function terms() {
    var raw = norm(q.value).split(/[^a-z0-9åäöæø\-]+/).filter(Boolean);
    var stop = data.search.stopwords, used = [], ignored = [];
    raw.forEach(function (w) {
      if (stop.indexOf(w) !== -1 || w.length < 2) ignored.push(w);
      else used.push(w);
    });
    // Om allt var stoppord (t.ex. "jag vill"): sök på orden ändå.
    if (!used.length) used = raw.slice();
    return { used: used, ignored: ignored };
  }
  function variants(w) {
    var out = [w, stem(w)];
    var syn = data.search.synonyms[w] || data.search.synonyms[stem(w)];
    if (syn) syn.forEach(function (x) { out.push(norm(x)); });
    return out.filter(function (x, i, a) { return x && a.indexOf(x) === i; });
  }
  function score(s, tq) {
    if (!tq.length) return 0;
    var sc = 0, hit = 0;
    for (var i = 0; i < tq.length; i++) {
      var vs = tq[i], best = 0;
      for (var j = 0; j < vs.length; j++) {
        var v = vs[j], w = j === 0 ? 1 : 0.7;
        var pos = s._n.indexOf(v);
        if (pos !== -1) best = Math.max(best, (pos === 0 ? 14 : 10) * w);
        else if (s._t.indexOf(v) !== -1) best = Math.max(best, 6 * w);
        else if (s._u.indexOf(v) !== -1) best = Math.max(best, 3 * w);
        else if (s._d.indexOf(v) !== -1) best = Math.max(best, 1 * w);
      }
      if (best > 0) { hit++; sc += best; }
    }
    // Kräv träff på de flesta meningsbärande orden: 2 av 2, 2 av 3, 3 av 4 …
    if (hit < Math.max(1, tq.length - Math.floor(tq.length / 3))) return -1;
    return sc + (hit === tq.length ? 5 : 0);
  }

  function apply(keepPage) {
    if (!data) return;
    if (!keepPage) shownN = PAGE;
    var tt = terms(), tq = tt.used.map(variants);
    var sel = selected();
    var fs = facets();
    var scored = [];
    data.skills.forEach(function (s) {
      var sc = score(s, tq);
      s._sc = sc;
      if (sc < 0) return;
      for (var i = 0; i < fs.length; i++) if (!passes(s, fs[i], sel[fs[i].key])) return;
      scored.push(s);
    });
    // Fasetträkning: hur många träffar varje värde skulle ge med övriga filter oförändrade.
    fs.forEach(function (f) {
      var counts = {};
      data.skills.forEach(function (s) {
        if (s._sc < 0) return;
        for (var i = 0; i < fs.length; i++) if (fs[i] !== f && !passes(s, fs[i], sel[fs[i].key])) return;
        (s.f[f.key] || []).forEach(function (v) { counts[v] = (counts[v] || 0) + 1; });
      });
      Array.prototype.forEach.call(form.querySelectorAll('input[name="' + f.key + '"]'), function (inp) {
        var n = inp.parentNode.querySelector(".n");
        if (n) n.textContent = counts[inp.value] || 0;
      });
    });
    var sort = sortSel.value, orders = data.orders;
    scored.sort(function (a, b) {
      var byName = a.d.name.localeCompare(b.d.name, doc.lang || "sv");
      if (sort === "name") return byName;
      if (sort === "updated") return (b.u || "").localeCompare(a.u || "") || byName;
      if (sort === "maturity") return (orders.tier[b.f.tier[0]] || 0) - (orders.tier[a.f.tier[0]] || 0) || byName;
      if (sort === "risk") return (orders.risk[a.f.risk[0]] || 0) - (orders.risk[b.f.risk[0]] || 0) || byName;
      return (b._sc - a._sc) || byName;
    });
    var page = scored.slice(0, shownN);
    list.innerHTML = page.map(function (s) { return "<li>" + render(s) + "</li>"; }).join("");
    list.setAttribute("aria-busy", "false");
    var n = scored.length;
    countEl.textContent = n === 1 ? t("one_skill", "1 skill") : n + " " + t("skills", "skills");
    emptyEl.hidden = n !== 0;
    moreRow.hidden = n <= shownN;
    moreBtn.textContent = t("show_more", "Visa fler") + " (" + (n - shownN) + ")";
    // Visa hur frågan tolkades
    if (q.value.trim() && tt.ignored.length && tt.used.length) {
      hintEl.hidden = false;
      hintEl.innerHTML = t("searching_for", "Söker på") + " <strong>" + esc(tt.used.join(", ")) + "</strong>";
    } else hintEl.hidden = true;
    // Aktiva filter som chips
    var chips = [];
    fs.forEach(function (f) {
      sel[f.key].forEach(function (v) {
        var label = (f.values.filter(function (x) { return x.v === v; })[0] || { label: v }).label;
        chips.push('<button type="button" class="chip" data-k="' + esc(f.key) + '" data-v="' + esc(v) + '" aria-label="' + esc(t("remove_filter", "Ta bort filter") + ": " + label) + '">' + esc(label) + ico("close", 14) + "</button>");
      });
    });
    chipsEl.innerHTML = chips.join("");
    var fc = document.getElementById("filter-count");
    if (fc) fc.textContent = chips.length ? "(" + chips.length + ")" : "";
    // Delbar adress
    var params = new URLSearchParams();
    if (q.value.trim()) params.set("q", q.value.trim());
    fs.forEach(function (f) { sel[f.key].forEach(function (v) { params.append(f.key, v); }); });
    if (sort !== "relevance") params.set("sort", sort);
    if (view !== "grid") params.set("view", view);
    var qs = params.toString();
    history.replaceState(null, "", qs ? "?" + qs : location.pathname);
  }

  function setView(v) {
    view = v === "list" ? "list" : "grid";
    list.classList.toggle("list", view === "list");
    Array.prototype.forEach.call(document.querySelectorAll("[data-view]"), function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-view") === view ? "true" : "false");
    });
    try { localStorage.setItem("skillverket-vy", view); } catch (e) { /* ignorera */ }
  }

  function init(json) {
    data = json;
    data.skills.forEach(function (s) {
      s._n = norm(s.s.n); s._t = norm(s.s.t); s._u = norm(s.s.u); s._d = norm(s.s.d);
    });
    var p = new URLSearchParams(location.search);
    if (p.get("q")) q.value = p.get("q");
    if (p.get("sort")) sortSel.value = p.get("sort");
    var v = p.get("view");
    if (!v) { try { v = localStorage.getItem("skillverket-vy"); } catch (e) { v = null; } }
    setView(v || "grid");
    facets().forEach(function (f) {
      p.getAll(f.key).forEach(function (val) {
        var el = form.querySelector('input[name="' + f.key + '"][value="' + CSS.escape(val) + '"]');
        if (el) {
          el.checked = true;
          var d = el.closest("details"); if (d) d.open = true;
        }
      });
    });
    form.addEventListener("input", function () { apply(); });
    form.addEventListener("submit", function (e) { e.preventDefault(); apply(); });
    q.addEventListener("input", function () { apply(); });
    document.getElementById("searchform").addEventListener("submit", function (e) { e.preventDefault(); apply(); list.focus(); });
    sortSel.addEventListener("change", function () { apply(); });
    moreBtn.addEventListener("click", function () {
      var first = shownN;
      shownN += PAGE; apply(true);
      var next = list.children[first];
      if (next) { var a = next.querySelector("a"); if (a) a.focus(); }
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-view]"), function (b) {
      b.addEventListener("click", function () { setView(b.getAttribute("data-view")); apply(true); });
    });
    chipsEl.addEventListener("click", function (e) {
      var c = e.target.closest(".chip"); if (!c) return;
      var el = form.querySelector('input[name="' + c.getAttribute("data-k") + '"][value="' + CSS.escape(c.getAttribute("data-v")) + '"]');
      if (el) { el.checked = false; apply(); q.focus(); }
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-reset]"), function (b) {
      b.addEventListener("click", function () { form.reset(); q.value = ""; sortSel.value = "relevance"; apply(); q.focus(); });
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-q]"), function (b) {
      b.addEventListener("click", function () { form.reset(); q.value = b.getAttribute("data-q"); apply(); q.focus(); });
    });
    // Filterpanel som helskärmsvy på små skärmar
    var openBtn = document.querySelector(".filter-open");
    var closeBtns = document.querySelectorAll("[data-close-filters]");
    function setPanel(open) {
      form.classList.toggle("open", open);
      if (openBtn) openBtn.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
      if (open) { var h = form.querySelector(".fhead button"); if (h) h.focus(); } else if (openBtn) openBtn.focus();
    }
    if (openBtn) openBtn.addEventListener("click", function () { setPanel(true); });
    Array.prototype.forEach.call(closeBtns, function (b) { b.addEventListener("click", function () { setPanel(false); }); });
    form.addEventListener("keydown", function (e) { if (e.key === "Escape" && form.classList.contains("open")) setPanel(false); });
    apply();
  }

  fetch(root.getAttribute("data-index"), { credentials: "same-origin" })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(init)
    .catch(function () {
      list.setAttribute("aria-busy", "false");
      list.innerHTML = "";
      document.getElementById("load-error").hidden = false;
    });
})();

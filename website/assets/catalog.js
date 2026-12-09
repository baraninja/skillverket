// SPDX-License-Identifier: Apache-2.0
// Skillverket – katalogsökning. Fungerar utan server; datat bäddas in i sidan.
// Utan JavaScript visas hela katalogen som vanlig lista.
(function () {
  "use strict";
  var dataEl = document.getElementById("catalog-data");
  if (!dataEl) return;
  var skills = JSON.parse(dataEl.textContent);
  var form = document.getElementById("filters");
  var q = document.getElementById("q");
  var list = document.getElementById("results");
  var count = document.getElementById("count");
  var sortSel = document.getElementById("sort");
  var cards = {};
  Array.prototype.forEach.call(list.querySelectorAll("[data-id]"), function (el) { cards[el.getAttribute("data-id")] = el; });

  function norm(s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  }
  skills.forEach(function (s) {
    s._hay = norm([s.name.sv, s.name.en, s.summary.sv, s.description, (s.tags || []).join(" "), (s.example_prompts || []).join(" "), s.category_name.sv, s.id].join(" "));
    s._name = norm(s.name.sv);
    s._tags = norm((s.tags || []).join(" "));
  });

  function checked(name) {
    return Array.prototype.map.call(form.querySelectorAll('input[name="' + name + '"]:checked'), function (i) { return i.value; });
  }

  function score(s, terms) {
    if (!terms.length) return 0;
    var sc = 0;
    for (var i = 0; i < terms.length; i++) {
      var t = terms[i];
      if (s._hay.indexOf(t) === -1) return -1;
      if (s._name.indexOf(t) !== -1) sc += 10;
      if (s._tags.indexOf(t) !== -1) sc += 4;
      sc += 1;
    }
    return sc;
  }

  function apply() {
    var terms = norm(q.value).split(/\s+/).filter(Boolean);
    var f = {
      category: checked("category"), audience: checked("audience"), platform: checked("platform"),
      level: checked("level"), status: checked("status"), risk: checked("risk"), license: checked("license"),
      standalone: checked("standalone").length > 0, nodeps: checked("nodeps").length > 0,
      format: checked("format"), office: checked("office"), install: checked("install"), noadmin: checked("noadmin").length > 0
    };
    var shown = [];
    skills.forEach(function (s) {
      var sc = score(s, terms);
      var ok = sc >= 0 &&
        (!f.category.length || f.category.indexOf(s.category) !== -1) &&
        (!f.audience.length || s.audiences.some(function (a) { return f.audience.indexOf(a) !== -1; })) &&
        (!f.platform.length || f.platform.every(function (p) { return s.platforms[p] && s.platforms[p] !== "ej-stodd"; })) &&
        (!f.level.length || f.level.indexOf(String(s.capability.base)) !== -1) &&
        (!f.status.length || f.status.indexOf(s.status) !== -1) &&
        (!f.risk.length || f.risk.indexOf(s.risk["class"]) !== -1) &&
        (!f.license.length || f.license.indexOf(s.license) !== -1) &&
        (!f.standalone || s.standalone) &&
        (!f.nodeps || !(s.external_dependencies || []).length) &&
        (!f.format.length || f.format.some(function (x) { return (s.output_formats || []).indexOf(x) !== -1; })) &&
        (!f.office.length || f.office.every(function (x) { return (s.office || []).indexOf(x) !== -1; })) &&
        (!f.install.length || f.install.every(function (x) { return (s.install_forms || []).indexOf(x) !== -1; })) &&
        (!f.noadmin || s.no_admin);
      if (ok) shown.push({ s: s, sc: sc });
    });
    var sort = sortSel.value;
    shown.sort(function (a, b) {
      if (sort === "updated") return (b.s.updated || "").localeCompare(a.s.updated || "") || a.s.name.sv.localeCompare(b.s.name.sv, "sv");
      if (sort === "name") return a.s.name.sv.localeCompare(b.s.name.sv, "sv");
      return (b.sc - a.sc) || a.s.name.sv.localeCompare(b.s.name.sv, "sv");
    });
    Object.keys(cards).forEach(function (id) { cards[id].hidden = true; });
    shown.forEach(function (x) { var el = cards[x.s.id]; if (el) { el.hidden = false; list.appendChild(el); } });
    count.textContent = shown.length === 1 ? "1 skill" : shown.length + " skills";
    document.getElementById("empty").hidden = shown.length !== 0;
    var params = new URLSearchParams();
    if (q.value) params.set("q", q.value);
    ["category", "audience", "platform", "level", "status", "risk", "license", "format", "office", "install"].forEach(function (k) { f[k].forEach(function (v) { params.append(k, v); }); });
    if (f.standalone) params.set("standalone", "1");
    if (f.nodeps) params.set("nodeps", "1");
    if (f.noadmin) params.set("noadmin", "1");
    if (sort !== "relevance") params.set("sort", sort);
    var qs = params.toString();
    history.replaceState(null, "", qs ? "?" + qs : location.pathname);
  }

  // Återställ filter från URL (delbara sökningar)
  var init = new URLSearchParams(location.search);
  if (init.get("q")) q.value = init.get("q");
  if (init.get("sort")) sortSel.value = init.get("sort");
  ["category", "audience", "platform", "level", "status", "risk", "license", "standalone", "nodeps", "format", "office", "install", "noadmin"].forEach(function (k) {
    init.getAll(k).forEach(function (v) {
      var el = form.querySelector('input[name="' + k + '"][value="' + CSS.escape(v) + '"]');
      if (el) el.checked = true;
    });
  });

  form.addEventListener("input", apply);
  form.addEventListener("submit", function (e) { e.preventDefault(); apply(); });
  sortSel.addEventListener("change", apply);
  document.getElementById("reset").addEventListener("click", function () {
    form.reset(); q.value = ""; sortSel.value = "relevance"; apply(); q.focus();
  });
  apply();
})();

// Flikar för installationsinstruktioner (WAI-ARIA tabs-mönster)
(function () {
  Array.prototype.forEach.call(document.querySelectorAll(".tabs"), function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll('[role="tab"]'));
    function select(tab) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t); });
      t.addEventListener("keydown", function (e) {
        var n = null;
        if (e.key === "ArrowRight") n = tabs[(i + 1) % tabs.length];
        if (e.key === "ArrowLeft") n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === "Home") n = tabs[0];
        if (e.key === "End") n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n); n.focus(); }
      });
    });
  });
})();

// Galleri: filtrera på filformat
(function () {
  var form = document.getElementById("gallery-filter");
  if (!form) return;
  var items = document.querySelectorAll("#gallery .demo");
  form.addEventListener("change", function () {
    var on = Array.prototype.map.call(form.querySelectorAll("input:checked"), function (i) { return i.value; });
    Array.prototype.forEach.call(items, function (li) {
      var kinds = (li.getAttribute("data-kinds") || "").split(" ");
      li.hidden = on.length > 0 && !on.some(function (k) { return kinds.indexOf(k) !== -1; });
    });
  });
})();

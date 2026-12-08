/* 数据科学与大数据技术论文库 — 前端逻辑
 * 数据源: data/papers.json（唯一权威数据源）
 * 说明: 所有第三方书目信息一律以纯文本（textContent）渲染，避免 HTML 注入。
 */
(function () {
  "use strict";

  // Preserve bookmarks from the former single-page layout. Use replace() so
  // Back does not return to the obsolete fragment URL.
  var legacyPageByHash = {
    featured: "featured.html",
    "deep-reads": "deep-reads.html",
    "career-topic": "career-topic.html",
    "ai-supplement": "ai-supplement.html",
    "math-supplement": "math-supplement.html",
    "math-modeling": "math-modeling.html",
    cybersecurity: "cybersecurity.html",
    library: "library.html",
    about: "about.html"
  };
  var legacyHash = window.location.hash.slice(1);
  var isIndexPage = window.location.pathname === "/" || window.location.pathname === "index.html" || window.location.pathname.slice(-10) === "index.html";
  if (isIndexPage && legacyPageByHash[legacyHash]) {
    window.location.replace(legacyPageByHash[legacyHash]);
    return;
  }

  var state = { q: "", direction: "", year: "", language: "", type: "", sort: "newest", paper: "", openYears: null };
  var papers = [];
  var paperById = Object.create(null);
  var analysisById = Object.create(null);
  var deepReadById = Object.create(null);
  var meta = null;
  var dirList = [];
  var deepReads = [];
  var careerTopic = null;

  var $ = function (id) { return document.getElementById(id); };
  var searchInput = $("search-input");
  var clearBtn = $("clear-btn");
  var selSort = $("f-sort");
  var selDirection = $("f-direction");
  var selYear = $("f-year");
  var selLanguage = $("f-language");
  var selType = $("f-type");
  var cardsBox = $("cards");
  var emptyBox = $("empty");
  var countBox = $("result-count");
  var featuredBox = $("featured-grid");
  var deepReadBox = $("deep-read-list");
  var careerBox = $("career-topic-content");
  var aiSupplementBox = $("ai-supplement-content");
  var mathSupplementBox = $("math-supplement-content");
  var mathModelingBox = $("math-modeling-content");
  var cybersecurityBox = $("cybersecurity-content");
  var analysesBox = $("analyses-content");
  var anSearch = $("an-search");
  var anClear = $("an-clear");
  var anDirection = $("an-direction");
  var anStrength = $("an-strength");
  var anFlag = $("an-flag");
  var anCount = $("an-count");
  var anSummary = $("an-summary");
  var returnContext = $("return-context");
  var appError = $("app-error");
  var appErrorMessage = $("app-error-message");
  var appRetry = $("app-retry");
  var analyses = [];
  var anState = { q: "", direction: "", strength: "", flag: "", paper: "" };
  var renderingLibrary = false;
  initHeroParticles();

  function esc(s) { return s == null ? "" : String(s); }

  function genreBadgeClass(genre) {
    if (genre === "综述") return "badge badge-genre-survey";
    if (genre === "近期研究") return "badge badge-genre-recent";
    return "badge badge-genre-classic";
  }

  function directionBadge(p) {
    var b = document.createElement("span");
    b.className = "badge badge-direction";
    b.textContent = p.direction;
    return b;
  }

  function typeBadge(p) {
    var b = document.createElement("span");
    b.className = "badge badge-type";
    b.textContent = p.type;
    return b;
  }

  function genreBadge(p) {
    var b = document.createElement("span");
    b.className = genreBadgeClass(p.genre);
    b.textContent = p.genre;
    return b;
  }

  function langBadge(p) {
    var b = document.createElement("span");
    b.className = "badge badge-lang";
    b.textContent = p.language === "zh" ? "中文" : "英文";
    return b;
  }

  function makeLink(href, text, cls, title) {
    var a = document.createElement("a");
    a.href = href;
    a.textContent = text;
    if (cls) a.className = cls;
    if (title) a.title = title;
    if (/^https?:/i.test(href)) { a.target = "_blank"; a.rel = "noopener noreferrer"; }
    return a;
  }

  function currentPageUrl(anchorId) {
    var page = window.location.pathname.slice(window.location.pathname.lastIndexOf("/") + 1) || "index.html";
    return page + window.location.search + (anchorId ? "#" + encodeURIComponent(anchorId) : "");
  }

  function makePaperLink(page, paperId, sourceAnchorId, text, accessibleName) {
    var params = new URLSearchParams();
    params.set("paper", paperId);
    if (sourceAnchorId) params.set("return", currentPageUrl(sourceAnchorId));
    var link = makeLink(page + "?" + params.toString(), text);
    if (accessibleName) link.setAttribute("aria-label", accessibleName);
    return link;
  }

  function safeReturnUrl() {
    var raw = new URLSearchParams(window.location.search).get("return");
    if (!raw) return "";
    try {
      var target = new URL(raw, window.location.href);
      var currentDirectory = window.location.pathname.slice(0, window.location.pathname.lastIndexOf("/") + 1);
      var targetPage = target.pathname.slice(currentDirectory.length);
      if (target.origin !== window.location.origin || target.pathname.slice(0, currentDirectory.length) !== currentDirectory) return "";
      if (!/^[^/]+\.html$/.test(targetPage)) return "";
      return targetPage + target.search + target.hash;
    } catch (err) {
      return "";
    }
  }

  function renderReturnContext() {
    if (!returnContext) return;
    var href = safeReturnUrl();
    if (!href) { returnContext.hidden = true; return; }
    var page = href.split(/[?#]/)[0];
    returnContext.textContent = page === "analyses.html" ? "返回深度分析结果" :
      (page === "deep-reads.html" ? "返回深读卡" : "返回论文库结果");
    returnContext.href = href;
    returnContext.hidden = false;
  }

  function focusPaperTarget(id) {
    if (!id) return;
    var target = $(id);
    if (!target) return;
    target.focus({ preventScroll: true });
    target.scrollIntoView({ block: "start" });
  }

  function restoreHashTarget() {
    if (!window.location.hash) return;
    var id;
    try { id = decodeURIComponent(window.location.hash.slice(1)); }
    catch (err) { return; }
    focusPaperTarget(id);
  }

  function setParam(params, key, value, defaultValue) {
    if (value && value !== defaultValue) params.set(key, value);
    else params.delete(key);
  }

  function replaceLocation(url, mode) {
    var next = url.pathname + url.search + url.hash;
    var current = window.location.pathname + window.location.search + window.location.hash;
    if (current === next) return;
    if (mode === "push") window.history.pushState({}, "", next);
    else window.history.replaceState({}, "", next);
  }

  function writeLibraryState(mode) {
    if (!cardsBox) return;
    var url = new URL(window.location.href);
    var params = url.searchParams;
    setParam(params, "q", state.q, "");
    setParam(params, "direction", state.direction, "");
    setParam(params, "year", state.year, "");
    setParam(params, "language", state.language, "");
    setParam(params, "type", state.type, "");
    setParam(params, "sort", state.sort, "newest");
    setParam(params, "paper", state.paper, "");
    var openYears = state.openYears === null ? "" : (state.openYears.length ? state.openYears.join(",") : "none");
    setParam(params, "open", openYears, "");
    replaceLocation(url, mode || "replace");
  }

  function writeAnalysisState(mode) {
    if (!analysesBox) return;
    var url = new URL(window.location.href);
    var params = url.searchParams;
    setParam(params, "q", anState.q, "");
    setParam(params, "direction", anState.direction, "");
    setParam(params, "strength", anState.strength, "");
    setParam(params, "flag", anState.flag, "");
    setParam(params, "paper", anState.paper, "");
    var openGroups = Array.prototype.map.call(analysesBox.querySelectorAll(".analysis-group[open]"), function (group) {
      return group.dataset.direction;
    }).filter(Boolean).join(",");
    setParam(params, "open", openGroups, "");
    replaceLocation(url, mode || "replace");
  }

  function restoreLibraryState() {
    if (!cardsBox) return;
    var params = new URLSearchParams(window.location.search);
    state.q = params.get("q") || "";
    state.direction = dirList.indexOf(params.get("direction")) !== -1 ? params.get("direction") : "";
    state.year = params.get("year") || "";
    state.language = params.get("language") || "";
    state.type = params.get("type") || "";
    state.sort = ["newest", "oldest", "title", "cites"].indexOf(params.get("sort")) !== -1 ? params.get("sort") : "newest";
    state.paper = paperById[params.get("paper")] ? params.get("paper") : "";
    state.openYears = params.has("open") ? ((params.get("open") || "") === "none" ? [] : (params.get("open") || "").split(",").filter(Boolean)) : null;
    if (searchInput) searchInput.value = state.q;
    if (selDirection) selDirection.value = state.direction;
    if (selYear) selYear.value = state.year;
    if (selLanguage) selLanguage.value = state.language;
    if (selType) selType.value = state.type;
    if (selSort) selSort.value = state.sort;
  }

  function restoreAnalysisState() {
    if (!analysesBox) return;
    var params = new URLSearchParams(window.location.search);
    anState.q = params.get("q") || "";
    anState.direction = dirList.indexOf(params.get("direction")) !== -1 ? params.get("direction") : "";
    anState.strength = ["high", "medium", "low"].indexOf(params.get("strength")) !== -1 ? params.get("strength") : "";
    anState.flag = ["flagged", "mismatch"].indexOf(params.get("flag")) !== -1 ? params.get("flag") : "";
    anState.paper = paperById[params.get("paper")] ? params.get("paper") : "";
    if (anSearch) anSearch.value = anState.q;
    if (anDirection) anDirection.value = anState.direction;
    if (anStrength) anStrength.value = anState.strength;
    if (anFlag) anFlag.value = anState.flag;
    renderReturnContext();
  }

  function handlePagePopState() {
    if (cardsBox) { restoreLibraryState(); renderLibrary(); }
    if (analysesBox) { restoreAnalysisState(); renderAnalyses(); }
    if (!cardsBox && !analysesBox) renderReturnContext();
    restoreHashTarget();
  }

  function primaryLink(p) {
    if (p.pdf) return makeLink(p.pdf, "📄 开放全文（本地）", "pdf");
    if (p.url) return makeLink(p.url, p.doi ? "DOI 原文入口" : "原文入口");
    if (p.preprint_url) return makeLink(p.preprint_url, "arXiv 预印本");
    return null;
  }

  function authorsText(p) {
    var a = p.authors || [];
    if (!a.length) return "作者信息见原文";
    if (a.length <= 4) return a.join(" · ");
    return a.slice(0, 3).join(" · ") + " 等 " + a.length + " 位作者";
  }

  function featuredCard(p) {
    var card = document.createElement("article");
    card.className = "fcard";
    var head = document.createElement("div"); head.className = "f-head";
    head.appendChild(directionBadge(p));
    var h = document.createElement("h3");
    var t = document.createElement("span"); t.textContent = p.title;
    h.appendChild(t);
    var metaLine = document.createElement("div"); metaLine.className = "f-meta";
    metaLine.textContent = p.year + " · " + p.venue + " · " + (p.language === "zh" ? "中文" : "英文") +
      (p.cites != null ? " · 被引约 " + p.cites.toLocaleString("en-US") : "");
    var reason = document.createElement("p"); reason.className = "f-reason";
    var strong = document.createElement("strong"); strong.textContent = "推荐理由：";
    reason.appendChild(strong);
    reason.appendChild(document.createTextNode((p.featured_detail && p.featured_detail.recommend_reason) || p.note_zh));
    var det = document.createElement("details");
    var sum = document.createElement("summary"); sum.textContent = "研究问题 · 主要贡献 · 适合谁读";
    det.appendChild(sum);
    var fd = p.featured_detail || {};
    [["研究问题", fd.research_question], ["主要贡献", fd.contributions], ["适合谁读", fd.for_whom],
     ["中文解读", p.note_zh], ["解读依据", p.abstract_basis === "全文" ? "V1 记录：全文或全文级来源核验" : (p.abstract_basis === "摘要" ? "仅摘要/官方摘要" : "摘要与官方页面")]]
      .forEach(function (item) {
        if (!item[1]) return;
        var lab = document.createElement("p");
        var b = document.createElement("strong"); b.textContent = item[0] + "：";
        lab.appendChild(b);
        lab.appendChild(document.createTextNode(item[1]));
        det.appendChild(lab);
      });
    var links = document.createElement("div"); links.className = "f-links";
    var l1 = primaryLink(p);
    if (l1) links.appendChild(l1);
    // 仅当主链接不是 DOI 链接（本地 PDF 或来源页）时，补充 DOI 入口，避免重复
    var isDoiLink = p.url && /^https?:\/\/doi\.org\//.test(p.url);
    if (p.doi && !isDoiLink) links.appendChild(makeLink("https://doi.org/" + p.doi, "DOI: " + p.doi));
    if (p.preprint_url && p.preprint_url !== p.url) links.appendChild(makeLink(p.preprint_url, "预印本"));
    card.appendChild(head); card.appendChild(h); card.appendChild(metaLine);
    card.appendChild(reason); card.appendChild(det); card.appendChild(links);
    return card;
  }

  function libraryCard(p) {
    var card = document.createElement("article");
    card.className = "card";
    card.id = "paper-" + p.id;
    card.tabIndex = -1;
    var head = document.createElement("div"); head.className = "f-head";
    head.appendChild(directionBadge(p)); head.appendChild(typeBadge(p)); head.appendChild(genreBadge(p)); head.appendChild(langBadge(p));
    var h = document.createElement("h3");
    var inner = primaryLink(p);
    if (inner && !p.pdf) {
      // 题名即链接
      var a = document.createElement("a");
      a.href = inner.href; a.textContent = p.title;
      if (/^https?:/i.test(inner.href)) { a.target = "_blank"; a.rel = "noopener noreferrer"; }
      h.appendChild(a);
    } else {
      var t = document.createElement("span"); t.textContent = p.title;
      h.appendChild(t);
    }
    var authors = document.createElement("div"); authors.className = "c-authors";
    authors.textContent = authorsText(p);
    var metaLine = document.createElement("div"); metaLine.className = "c-meta";
    metaLine.textContent = p.year + " · " + p.venue;
    var note = document.createElement("p"); note.className = "c-note";
    note.textContent = p.note_zh;
    var basis = document.createElement("div"); basis.className = "c-basis";
    basis.textContent = "解读依据：" + (p.abstract_basis === "全文" ? "全文（或已核验全文内容）" : "摘要与官方页面") +
      " · 核验：" + p.verified_via;
    var dirNote = null;
    if (p.direction_note) {
      dirNote = document.createElement("div");
      dirNote.className = "c-direction-note";
      dirNote.textContent = p.direction_note;
    }
    var doiLine = null;
    if (p.doi) { doiLine = document.createElement("div"); doiLine.className = "c-doi"; doiLine.textContent = "DOI: " + p.doi; }
    var links = document.createElement("div"); links.className = "c-links";
    if (p.pdf) links.appendChild(makeLink(p.pdf, "📄 开放全文（本地）", "pdf"));
    if (p.preprint_url) links.appendChild(makeLink(p.preprint_url, "arXiv 预印本"));
    if (p.url && !p.pdf) links.appendChild(makeLink(p.url, p.doi ? "DOI 原文入口" : "原文入口"));
    var researchLinks = document.createElement("div"); researchLinks.className = "c-research-links";
    if (analysisById[p.id]) {
      researchLinks.appendChild(makePaperLink("analyses.html", p.id, card.id, "摘要分析", "摘要分析：《" + p.title + "》"));
    }
    if (deepReadById[p.id]) {
      researchLinks.appendChild(makePaperLink("deep-reads.html", p.id, card.id, "全文深读", "全文深读：《" + p.title + "》"));
    }
    card.appendChild(head); card.appendChild(h); card.appendChild(authors); card.appendChild(metaLine);
    card.appendChild(note); card.appendChild(basis);
    if (dirNote) card.appendChild(dirNote);
    if (doiLine) card.appendChild(doiLine);
    card.appendChild(links);
    if (researchLinks.childNodes.length) card.appendChild(researchLinks);
    return card;
  }

  function renderFeatured() {
    if (!featuredBox) return;
    featuredBox.innerHTML = "";
    var feats = papers.filter(function (p) { return p.featured; });
    feats.forEach(function (p) { featuredBox.appendChild(featuredCard(p)); });
  }

  function applyFilters() {
    var q = state.q.trim().toLowerCase();
    var out = [];
    for (var i = 0; i < papers.length; i++) {
      var p = papers[i];
      if (state.paper && p.id !== state.paper) continue;
      if (state.direction && p.direction !== state.direction) continue;
      if (state.year && String(p.year) !== state.year) continue;
      if (state.language && p.language !== state.language) continue;
      if (state.type && p.type !== state.type) continue;
      if (q) {
        var hay = (p.title + " " + (p.authors || []).join(" ") + " " + (p.doi || "") + " " +
          (p.preprint_url || "")).toLowerCase();
        if (hay.indexOf(q) === -1) continue;
      }
      out.push(p);
    }
    return out;
  }

  function sortPapers(list) {
    return list.slice().sort(function (a, b) {
      if (state.sort === "oldest") return (a.year || 0) - (b.year || 0) || a.title.localeCompare(b.title);
      if (state.sort === "title") return a.title.localeCompare(b.title);
      if (state.sort === "cites") return (b.cites || 0) - (a.cites || 0) || (b.year || 0) - (a.year || 0);
      return (b.year || 0) - (a.year || 0) || a.title.localeCompare(b.title);
    });
  }

  function renderLibrary(stateMode) {
    if (!cardsBox) return;
    var list = sortPapers(applyFilters());
    var globalSort = state.sort === "title" || state.sort === "cites";
    var yearActions = $("library-bulk-actions");
    if (yearActions) yearActions.hidden = globalSort;
    renderingLibrary = true;
    cardsBox.innerHTML = "";
    if (list.length) {
      if (globalSort) {
        state.openYears = [];
        var grid = document.createElement("div");
        grid.className = "cards library-global-cards";
        list.forEach(function (paper) { grid.appendChild(libraryCard(paper)); });
        cardsBox.appendChild(grid);
      } else {
        var groups = {};
        var years = [];
        list.forEach(function (paper) {
          var year = paper.year || "未标年";
          if (!groups[year]) { groups[year] = []; years.push(year); }
          groups[year].push(paper);
        });
        years.sort(function (a, b) {
          if (a === "未标年") return 1;
          if (b === "未标年") return -1;
          return state.sort === "oldest" ? Number(a) - Number(b) : Number(b) - Number(a);
        });
        var firstYear = years[0];
        if (state.openYears === null) state.openYears = firstYear ? [String(firstYear)] : [];
        if (state.paper && paperById[state.paper]) state.openYears = [String(paperById[state.paper].year || "未标年")];
        years.forEach(function (year) {
          var details = document.createElement("details");
          details.className = "library-year-group";
          details.dataset.year = year;
          details.open = state.openYears.indexOf(String(year)) !== -1 || (state.openYears === null && String(year) === String(firstYear));
          if (details.open && state.openYears.indexOf(String(year)) === -1) state.openYears.push(String(year));
          var summary = document.createElement("summary");
          summary.innerHTML = "<span>" + year + "</span><em>" + groups[year].length + " 篇</em>";
          details.appendChild(summary);
          var yearGrid = document.createElement("div"); yearGrid.className = "cards library-year-cards";
          var rendered = false;
          function renderGroup() {
            if (rendered) return;
            rendered = true;
            groups[year].forEach(function (paper) { yearGrid.appendChild(libraryCard(paper)); });
            if (state.paper && groups[year].some(function (paper) { return paper.id === state.paper; })) focusPaperTarget("paper-" + state.paper);
          }
          details.addEventListener("toggle", function () {
            if (details.open) renderGroup();
            state.openYears = Array.prototype.map.call(document.querySelectorAll(".library-year-group"), function (group) {
              return group.open ? group.dataset.year : null;
            }).filter(Boolean);
            if (!renderingLibrary) writeLibraryState("replace");
          });
          details.appendChild(yearGrid);
          cardsBox.appendChild(details);
          if (details.open) renderGroup();
        });
      }
    }
    if (countBox) countBox.textContent = "共 " + list.length + " 篇" + (list.length !== papers.length ? "（库内总计 " + papers.length + " 篇）" : "");
    if (emptyBox) emptyBox.hidden = list.length !== 0;
    if (clearBtn) clearBtn.hidden = !(state.q || state.paper || state.direction || state.year || state.language || state.type || state.sort !== "newest");
    renderReturnContext();
    renderingLibrary = false;
    if (state.paper && list.length) focusPaperTarget("paper-" + state.paper);
    writeLibraryState(stateMode || "replace");
  }

  function toggleLibraryYears(open) {
    Array.prototype.forEach.call(document.querySelectorAll(".library-year-group"), function (group) {
      group.open = open;
      if (open) group.dispatchEvent(new Event("toggle"));
    });
  }

  function initControls() {
    if (!selDirection || !searchInput || !selSort || !selYear || !selLanguage || !selType || !clearBtn) return;
    var dirs = dirList;
    dirs.forEach(function (d) {
      var o = document.createElement("option"); o.value = d; o.textContent = d;
      selDirection.appendChild(o);
    });
    var years = {};
    papers.forEach(function (p) { if (p.year) years[p.year] = true; });
    Object.keys(years).sort(function (a, b) { return b - a; }).forEach(function (y) {
      var o = document.createElement("option"); o.value = y; o.textContent = y;
      selYear.appendChild(o);
    });
    var types = {};
    papers.forEach(function (p) { types[p.type] = true; });
    Object.keys(types).sort().forEach(function (t) {
      var o = document.createElement("option"); o.value = t; o.textContent = t;
      selType.appendChild(o);
    });

    searchInput.addEventListener("input", function () {
      state.q = searchInput.value; state.paper = ""; state.openYears = null; writeLibraryState("replace"); renderLibrary();
    });
    selSort.addEventListener("change", function () { state.sort = selSort.value; state.paper = ""; state.openYears = null; writeLibraryState("push"); renderLibrary(); });
    var expandBtn = $("expand-years"), collapseBtn = $("collapse-years");
    if (expandBtn) expandBtn.addEventListener("click", function () { toggleLibraryYears(true); writeLibraryState("push"); });
    if (collapseBtn) collapseBtn.addEventListener("click", function () { toggleLibraryYears(false); writeLibraryState("push"); });
    selDirection.addEventListener("change", function () { state.direction = selDirection.value; state.paper = ""; state.openYears = null; writeLibraryState("push"); renderLibrary(); });
    selYear.addEventListener("change", function () { state.year = selYear.value; state.paper = ""; state.openYears = null; writeLibraryState("push"); renderLibrary(); });
    selLanguage.addEventListener("change", function () { state.language = selLanguage.value; state.paper = ""; state.openYears = null; writeLibraryState("push"); renderLibrary(); });
    selType.addEventListener("change", function () { state.type = selType.value; state.paper = ""; state.openYears = null; writeLibraryState("push"); renderLibrary(); });
    clearBtn.addEventListener("click", function () {
      state = { q: "", direction: "", year: "", language: "", type: "", sort: "newest", paper: "", openYears: null };
      searchInput.value = ""; selSort.value = "newest"; selDirection.value = ""; selYear.value = ""; selLanguage.value = ""; selType.value = "";
      writeLibraryState("push");
      renderLibrary();
      searchInput.focus();
    });
  }

  function renderDeepReads() {
    if (!deepReadBox) return;
    deepReadBox.innerHTML = "";
    deepReads.forEach(function (d) {
      var paper = papers.find(function (p) { return p.id === d.paper_id; });
      if (!paper) return;
      var card = document.createElement("article");
      card.className = "deep-card";
      card.id = "deep-" + paper.id;
      card.tabIndex = -1;
      var top = document.createElement("div"); top.className = "deep-card-head";
      var title = document.createElement("h3"); title.textContent = d.title;
      var status = document.createElement("span"); status.className = "deep-status"; status.textContent = d.reading_status;
      var metaLine = document.createElement("p"); metaLine.className = "deep-meta";
      metaLine.textContent = paper.year + " · " + paper.venue + " · 主库 " + paper.id;
      var detail = document.createElement("details");
      detail.open = new URLSearchParams(window.location.search).get("paper") === paper.id;
      detail.addEventListener("toggle", function () {
        var url = new URL(window.location.href);
        if (detail.open) url.searchParams.set("paper", paper.id);
        else if (url.searchParams.get("paper") === paper.id) url.searchParams.delete("paper");
        replaceLocation(url, "replace");
      });
      var shouldFocus = detail.open;
      var summary = document.createElement("summary"); summary.textContent = "展开《" + paper.title + "》深读卡";
      detail.appendChild(summary);
      var basis = document.createElement("p"); basis.className = "deep-basis"; basis.textContent = d.summary_basis;
      detail.appendChild(basis);
      function addSection(label, value) {
        if (!value) return;
        var sec = document.createElement("section"); sec.className = "deep-detail";
        var h = document.createElement("h4"); h.textContent = label; sec.appendChild(h);
        if (Array.isArray(value)) {
          var ul = document.createElement("ul");
          value.forEach(function (x) { var li = document.createElement("li"); li.textContent = x; ul.appendChild(li); });
          sec.appendChild(ul);
        } else if (typeof value === "object") {
          Object.keys(value).forEach(function (k) {
            var p = document.createElement("p");
            var strong = document.createElement("strong"); strong.textContent = k + "：";
            p.appendChild(strong);
            var val = value[k];
            if (Array.isArray(val)) p.appendChild(document.createTextNode(val.map(function (item) { return typeof item === "object" ? JSON.stringify(item) : String(item); }).join("；")));
            else if (val && typeof val === "object") {
              p.appendChild(document.createTextNode(Object.keys(val).map(function (sub) { return sub + "=" + val[sub]; }).join("；")));
            } else p.appendChild(document.createTextNode(String(val)));
            sec.appendChild(p);
          });
        } else {
          var p = document.createElement("p"); p.textContent = value; sec.appendChild(p);
        }
        detail.appendChild(sec);
      }
      addSection("研究问题", d.research_question);
      addSection("方法流程", d.method_flow);
      addSection("数据集与任务定义", d.dataset);
      addSection("对照基线", d.baselines);
      addSection("评价指标与实验设置", d.metrics_and_settings);
      addSection("论文报告结果与证据定位", d.reported_results);
      addSection("适用条件与局限", d.limitations);
      addSection("关键术语", d.key_terms.map(function (x) { return x.term + "：" + x.explanation; }));
      addSection("最小复现任务", d.minimum_reproduction);
      addSection("复现判断", d.reproduction_status_reason);
      addSection("代码、数据、许可与硬件核验", d.artifact_status);
      addSection("结果边界", d.separation);
      var backText = "返回论文库记录 " + paper.id;
      var back = makePaperLink("library.html", paper.id, card.id, backText, backText + "：《" + paper.title + "》");
      back.className = "deep-back";
      card.appendChild(top); top.appendChild(title); top.appendChild(status);
      card.appendChild(metaLine); card.appendChild(detail); card.appendChild(back);
      deepReadBox.appendChild(card);
      if (shouldFocus) focusPaperTarget(card.id);
    });
  }

  function renderCareerTopic() {
    if (!careerBox || !careerTopic) return;
    careerBox.innerHTML = "";
    var warning = document.createElement("p"); warning.className = "topic-warning";
    warning.textContent = "证据边界：V1 论文多为通用 NLP/推荐方法，不是招聘匹配实证；本轮发现预算超上限 1 次、核验预算已用尽，因此没有补入未经许可核验的岗位数据集。原型实验使用合成文本，不涉及真实简历。";
    careerBox.appendChild(warning);
    var themes = document.createElement("div"); themes.className = "topic-themes";
    ["岗位文本与技能提取", "人才与岗位的多特征匹配", "推荐与排序效果评估"].forEach(function (x) {
      var chip = document.createElement("span"); chip.className = "topic-theme"; chip.textContent = x; themes.appendChild(chip);
    });
    careerBox.appendChild(themes);
    var methodTitle = document.createElement("h3"); methodTitle.textContent = "方法比较"; careerBox.appendChild(methodTitle);
    var wrap = document.createElement("div"); wrap.className = "table-wrap";
    var table = document.createElement("table"); table.className = "topic-table";
    var thead = document.createElement("thead"), trh = document.createElement("tr");
    ["方法", "支持论文", "数据/标签与基线", "适用指标", "成本与主要局限"].forEach(function (x) {
      var th = document.createElement("th"); th.textContent = x; trh.appendChild(th);
    });
    thead.appendChild(trh); table.appendChild(thead);
    var tbody = document.createElement("tbody");
    careerTopic.method_comparison.forEach(function (m) {
      var tr = document.createElement("tr");
      var cells = [m.method, null, m.data_and_labels + "\n基线：" + m.baseline,
        "排序：" + m.ranking_metrics + "\n分类：" + m.classification_metrics,
        "成本：" + m.implementation_cost + "\n局限：" + m.main_limitations];
      cells.forEach(function (txt, i) {
        var td = document.createElement("td");
        if (i === 1) {
          (m.paper_ids || []).forEach(function (id) {
            var pp = papers.find(function (p) { return p.id === id; });
            if (!pp) return;
            var linkText = id + " · " + pp.title;
            var a = makePaperLink("library.html", pp.id, "", linkText, linkText);
            a.className = "topic-paper-link";
            td.appendChild(a); td.appendChild(document.createElement("br"));
          });
        } else td.textContent = txt;
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
    });
    table.appendChild(tbody); wrap.appendChild(table); careerBox.appendChild(wrap);
    var dataTitle = document.createElement("h3"); dataTitle.textContent = "数据路径与最小实验"; careerBox.appendChild(dataTitle);
    var dataP = document.createElement("p"); dataP.textContent = "当前无已核验许可的真实岗位-候选人配对数据。使用 20 个合成岗位 × 60 个合成候选画像，字段与相关性标签明确标记为合成；按岗位族切分，避免模板泄漏。该数据只能检查管线，不能支撑真实招聘效果或公平性结论。"; careerBox.appendChild(dataP);
    var candidatesTitle = document.createElement("h3"); candidatesTitle.textContent = "本科选题候选"; careerBox.appendChild(candidatesTitle);
    var list = document.createElement("div"); list.className = "topic-candidates";
    careerTopic.topic_candidates.forEach(function (c, i) {
      var card = document.createElement("article"); card.className = "topic-candidate";
      var h = document.createElement("h4"); h.textContent = (i + 1) + ". " + c.title; card.appendChild(h);
      [["最小功能", c.minimum_function], ["数据来源", c.data_source], ["难度", c.difficulty], ["实验设计", c.experiment], ["最大不确定性", c.uncertainty]].forEach(function (x) {
        var p = document.createElement("p"); var b = document.createElement("strong"); b.textContent = x[0] + "："; p.appendChild(b); p.appendChild(document.createTextNode(x[1])); card.appendChild(p);
      });
      list.appendChild(card);
    });
    careerBox.appendChild(list);
    var rec = document.createElement("p"); rec.className = "topic-recommendation";
    rec.textContent = "推荐先从“" + careerTopic.recommended_start.title + "”起步。" + careerTopic.recommended_start.reason + "基线：" + careerTopic.recommended_start.baseline + " " + careerTopic.recommended_start.scope_warning;
    careerBox.appendChild(rec);
  }

  function renderAISupplement(aiData) {
    if (!aiSupplementBox) return;
    if (!aiData || !aiData.mainLibrary || !aiData.cachedCandidates) {
      renderSupplementUnavailable(aiSupplementBox, "AI 补充数据当前不可用；论文主库、深读与职业推荐专题仍可正常使用。");
      return;
    }
    renderSupplementGroups(aiSupplementBox, aiData.mainLibrary.groups || [], aiData.mainLibrary.description, "AI", "在主库中查看 ", false);
    renderSupplementCandidates(aiSupplementBox, aiData.cachedCandidates, "近期缓存候选（待核验）", "待核验 · 本地发现缓存中的代表性题名和元数据，未重新确认 DOI、正式版本、来源页、全文或许可；不计入主库收录数、搜索筛选、CSV 或 BibTeX。", function (c) { return "查看 " + c.items.length + " 条代表性候选"; });
    var reportLink = makeLink("AI_SEARCH_SUPPLEMENT.md", "查看 AI 补充检索报告");
    reportLink.className = "ai-report-link";
    aiSupplementBox.appendChild(reportLink);
  }

  function renderMathSupplement(mathData) {
    if (!mathSupplementBox) return;
    if (!mathData || !mathData.verifiedGroups || !mathData.cachedCandidates) {
      renderSupplementUnavailable(mathSupplementBox, "数学补充数据当前不可用；论文主库、AI 补充、深读与职业推荐专题仍可正常使用。");
      return;
    }
    renderSupplementGroups(mathSupplementBox, mathData.verifiedGroups, mathData.scope.description + " " + mathData.scope.boundary + " " + mathData.scope.crossCitationNote, "数学方法", "在主库中查看 ", true);
    renderSupplementCandidates(mathSupplementBox, mathData.cachedCandidates, "数学方向缓存线索（待核验）", "待核验 · 本地旧搜索缓存线索未重新确认 DOI、版本、来源页或许可；主库已有记录会去重展示，不计入收录数。", function (c) { return "查看 " + c.items.length + " 条待核验线索"; });
  }

  function renderCybersecurity(data) {
    if (!cybersecurityBox) return;
    if (!data || !Array.isArray(data.papers) || !Array.isArray(data.groups)) { renderSupplementUnavailable(cybersecurityBox, "网络安全专题数据当前不可用；主库和其他专题仍可正常使用。"); return; }
    cybersecurityBox.innerHTML = "";
    var summary = document.createElement("p"); summary.className = "mm-summary";
    summary.textContent = "网络安全专题 " + data.meta.verifiedUniqueCount + " 篇 · 主库重叠 " + data.meta.mainLibraryOverlap + " · 专题独有 " + data.meta.securityOnlyCount + " · 主库总量独立统计。";
    cybersecurityBox.appendChild(summary);
    data.groups.forEach(function (group) {
      var details = document.createElement("details"); details.className = "mm-group";
      var heading = document.createElement("summary"); heading.textContent = group.title + " · " + group.paperIds.length + " 篇"; details.appendChild(heading);
      if (group.description) { var desc = document.createElement("p"); desc.className = "mm-group-description"; desc.textContent = group.description; details.appendChild(desc); }
      var list = document.createElement("div"); list.className = "mm-paper-list";
      function renderGroup() {
        if (list.dataset.rendered === "1") return; list.dataset.rendered = "1";
        group.paperIds.forEach(function (id) {
          var item = data.papers.find(function (x) { return x.id === id; }); if (!item) return;
          var card = document.createElement("article"); card.className = "mm-paper-card"; card.id = "topic-" + item.id; card.tabIndex = -1;
          var title = document.createElement("h4"); title.textContent = item.title;
          var meta = document.createElement("p"); meta.className = "mm-meta"; meta.textContent = (item.paper_id || item.id) + " · " + item.year + " · " + item.venue + " · " + (item.security_domain || "网络安全") + " · 证据 " + (item.evidence_level || "L1") + (item.paper_id ? " · 主库重叠" : " · 专题独有 · 未纳入主库");
          var authors = document.createElement("p"); authors.className = "mm-meta"; authors.textContent = (item.authors || []).join("; ");
          var note = document.createElement("p"); note.className = "mm-note"; note.textContent = item.note_zh || "";
          card.appendChild(title); card.appendChild(meta); card.appendChild(authors); card.appendChild(note);
          var mainPaper = item.paper_id ? papers.find(function (x) { return x.id === item.paper_id; }) : null;
          var linkText = "在主库查看 " + item.paper_id;
          var link = mainPaper ? makePaperLink("library.html", item.paper_id, card.id, linkText, linkText + "：《" + mainPaper.title + "》") : makeLink(item.url, "原文 / DOI 入口"); link.className = "mm-link";
          card.appendChild(link); list.appendChild(card);
        });
      }
      details.addEventListener("toggle", function () { if (details.open) renderGroup(); });
      details.appendChild(list); cybersecurityBox.appendChild(details);
    });
  }

  function renderMathModeling(data) {
    if (!mathModelingBox) return;
    if (!data || !Array.isArray(data.papers) || !Array.isArray(data.groups)) {
      renderSupplementUnavailable(mathModelingBox, "数学建模专题数据当前不可用；主库和其他专题仍可正常使用。");
      return;
    }
    mathModelingBox.innerHTML = "";
    var summary = document.createElement("p");
    summary.className = "mm-summary";
    summary.textContent = "数学建模专题 " + data.meta.verifiedUniqueCount + " 篇 · 目标 80–200 · 主库重叠 " + data.meta.mainLibraryOverlap + " · 专题独有 " + (data.meta.mathOnlyCount || 0) + " · 主库总量独立统计。";
    mathModelingBox.appendChild(summary);
    data.groups.forEach(function (group) {
      var details = document.createElement("details"); details.className = "mm-group";
      var heading = document.createElement("summary");
      heading.textContent = group.title + " · " + group.paperIds.length + " 篇";
      details.appendChild(heading);
      if (group.description) { var desc = document.createElement("p"); desc.className = "mm-group-description"; desc.textContent = group.description; details.appendChild(desc); }
      var list = document.createElement("div"); list.className = "mm-paper-list";
      function renderGroupCards() {
        if (list.dataset.rendered === "1") return;
        list.dataset.rendered = "1";
        group.paperIds.forEach(function (id) {
        var item = data.papers.find(function (x) { return x.id === id; }); if (!item) return;
        var card = document.createElement("article"); card.className = "mm-paper-card"; card.id = "topic-" + item.id; card.tabIndex = -1;
        var title = document.createElement("h4"); title.textContent = item.title;
        var metaLine = document.createElement("p"); metaLine.className = "mm-meta";
        metaLine.textContent = (item.paper_id || item.id) + " · " + item.year + " · " + item.venue + " · " + (item.methodType || "研究论文") + (item.paper_id ? " · 主库重叠" : " · 专题独有 · 未纳入主库") + " · " + (item.model_role || "模型分析") + " · 证据 " + (item.evidence_level || "L1");
        var authors = document.createElement("p"); authors.className = "mm-meta"; authors.textContent = (item.authors || []).join("; ");
        var note = document.createElement("p"); note.className = "mm-note"; note.textContent = item.note_zh || "";
        card.appendChild(title); card.appendChild(metaLine); card.appendChild(authors); card.appendChild(note);
        var mainPaper = item.paper_id ? papers.find(function (x) { return x.id === item.paper_id; }) : null;
        var linkText = "在主库查看 " + item.paper_id;
        var link = mainPaper ? makePaperLink("library.html", item.paper_id, card.id, linkText, linkText + "：《" + mainPaper.title + "》") : makeLink(item.url, "原文 / DOI 入口");
        link.className = "mm-link";
        card.appendChild(link); list.appendChild(card);
        });
      }
      details.addEventListener("toggle", function () { if (details.open) renderGroupCards(); });
      details.appendChild(list); mathModelingBox.appendChild(details);
    });
  }

  function renderSupplementUnavailable(target, message) {
    target.innerHTML = "";
    var p = document.createElement("p");
    p.className = "ai-unavailable";
    p.textContent = message;
    target.appendChild(p);
  }

  function renderSupplementGroups(target, groups, introText, emptyLabel, linkPrefix, showCoverage) {
    target.innerHTML = "";
    var intro = document.createElement("p");
    intro.className = "ai-evidence-note";
    intro.textContent = introText;
    target.appendChild(intro);
    groups.forEach(function (group) {
      var section = document.createElement("details");
      section.className = "ai-group";
      var heading = document.createElement("summary");
      heading.textContent = group.title + " · " + group.paperIds.length + " 篇已核验";
      section.appendChild(heading);
      if (group.description || (showCoverage && group.coverageNote)) {
        var context = document.createElement("p");
        context.className = "ai-group-context";
        context.textContent = [group.description, showCoverage ? group.coverageNote : ""].filter(Boolean).join(" ");
        section.appendChild(context);
      }
      var list = document.createElement("div");
      list.className = "ai-paper-list";
      group.paperIds.forEach(function (id) {
        var paper = papers.find(function (item) { return item.id === id; });
        if (!paper) return;
        var card = document.createElement("article");
        card.className = "ai-paper-card";
        card.id = "paper-topic-" + paper.id;
        card.tabIndex = -1;
        var title = document.createElement("h4");
        title.textContent = paper.title;
        var metaLine = document.createElement("p");
        metaLine.className = "ai-paper-meta";
        metaLine.textContent = paper.id + " · " + paper.year + " · " + paper.venue + " · " + paper.genre;
        var note = document.createElement("p");
        note.className = "ai-paper-note";
        note.textContent = paper.note_zh;
        var linkText = linkPrefix + paper.id;
        var link = makePaperLink("library.html", paper.id, card.id, linkText, linkText + "：《" + paper.title + "》");
        link.className = "ai-paper-link";
        card.appendChild(title);
        card.appendChild(metaLine);
        card.appendChild(note);
        card.appendChild(link);
        list.appendChild(card);
      });
      if (!group.paperIds.length) {
        var gap = document.createElement("p");
        gap.className = "ai-group-context";
        gap.textContent = group.coverageNote || ("当前主库暂无可明确归入本组的" + emptyLabel + "条目。");
        list.appendChild(gap);
      }
      section.appendChild(list);
      target.appendChild(section);
    });
  }

  function renderSupplementCandidates(target, candidates, headingText, warningText, summaryText) {
    var candidateSection = document.createElement("section");
    candidateSection.className = "ai-candidate-section";
    var heading = document.createElement("h3");
    heading.textContent = headingText;
    candidateSection.appendChild(heading);
    var warning = document.createElement("p");
    warning.className = "ai-candidate-warning";
    warning.textContent = warningText;
    candidateSection.appendChild(warning);
    var count = document.createElement("p");
    count.className = "ai-candidate-count";
    count.textContent = (candidates.total != null ? "缓存候选约 " + candidates.total + " 条；" : "缓存线索 " + candidates.items.length + " 条；") + "下列为本地整理的代表项。";
    candidateSection.appendChild(count);
    var details = document.createElement("details");
    details.className = "ai-candidate-details";
    var summary = document.createElement("summary");
    summary.textContent = typeof summaryText === "function" ? summaryText(candidates) : summaryText;
    details.appendChild(summary);
    var list = document.createElement("div");
    list.className = "ai-candidate-list";
    candidates.items.forEach(function (item) {
      var card = document.createElement("article");
      card.className = "ai-candidate-card";
      var status = document.createElement("span");
      status.className = "ai-unverified-badge";
      status.textContent = candidates.status || "待核验";
      var title = document.createElement("h4");
      title.textContent = item.title;
      var metaLine = document.createElement("p");
      metaLine.className = "ai-paper-meta";
      metaLine.textContent = item.year + " · " + (item.venue || item.topic || "来源/主题待核验");
      card.appendChild(status);
      card.appendChild(title);
      card.appendChild(metaLine);
      if (item.cachedDoi) {
        var cached = document.createElement("p");
        cached.className = "ai-cache-id";
        cached.textContent = "缓存 DOI（未复核）：" + item.cachedDoi;
        card.appendChild(cached);
      }
      if (item.displayNote) {
        var note = document.createElement("p");
        note.className = "ai-cache-id";
        note.textContent = item.displayNote;
        card.appendChild(note);
      }
      list.appendChild(card);
    });
    details.appendChild(list);
    candidateSection.appendChild(details);
    if (candidates.source || candidates.notice) {
      var source = document.createElement("p");
      source.className = "ai-cache-source";
      source.textContent = [candidates.source, candidates.notice].filter(Boolean).join(" ");
      candidateSection.appendChild(source);
    }
    target.appendChild(candidateSection);
  }

  function analysisFlagList(record) {
    return (record.flags || []).map(function (flag) { return String(flag); });
  }

  function analysisText(record) {
    var paper = paperById[record.paper_id] || null;
    return {
      title: paper ? paper.title : record.paper_id,
      venue: paper ? paper.venue : "",
      year: paper ? paper.year : "",
      direction: record.direction,
      doi: paper ? paper.doi : ""
    };
  }

  function filteredAnalyses() {
    var q = anState.q.trim().toLowerCase();
    return analyses.filter(function (record) {
      if (anState.paper && record.paper_id !== anState.paper) return false;
      if (anState.direction && record.direction !== anState.direction) return false;
      if (anState.strength && record.evidence_strength !== anState.strength) return false;
      var flags = analysisFlagList(record);
      if (anState.flag === "flagged" && !flags.length) return false;
      if (anState.flag === "mismatch" && !flags.some(function (f) { return f.indexOf("direction_mismatch") === 0; })) return false;
      if (!q) return true;
      var meta = analysisText(record);
      var hay = [meta.title, meta.venue, meta.doi, record.paper_id, record.problem, record.limitations, record.quote, flags.join(" "),
        (record.features || []).join(" "), (record.innovation || []).join(" ")].join(" ").toLowerCase();
      return hay.indexOf(q) !== -1;
    });
  }

  function analysisCard(record) {
    var meta = analysisText(record);
    var card = document.createElement("article");
    card.className = "analysis-card";
    card.id = "analysis-" + record.paper_id;
    card.tabIndex = -1;
    var head = document.createElement("div"); head.className = "analysis-head";
    var dir = document.createElement("span"); dir.className = "badge badge-direction"; dir.textContent = record.direction;
    var strength = document.createElement("span");
    strength.className = "analysis-strength analysis-strength-" + record.evidence_strength;
    strength.textContent = { high: "摘要信息充分度：高", medium: "摘要信息充分度：中", low: "摘要信息充分度：低" }[record.evidence_strength] || "摘要信息充分度：未标";
    head.appendChild(dir); head.appendChild(strength);
    var title = document.createElement("h3"); title.textContent = meta.title;
    var metaLine = document.createElement("p"); metaLine.className = "analysis-meta";
    metaLine.textContent = record.paper_id + " · " + (meta.year || "年份未标") + " · " + (meta.venue || "来源未标");
    var problem = document.createElement("p"); problem.className = "analysis-problem";
    var pb = document.createElement("strong"); pb.textContent = "问题："; problem.appendChild(pb);
    problem.appendChild(document.createTextNode(record.problem || ""));
    card.appendChild(head); card.appendChild(title); card.appendChild(metaLine);
    var inLibrary = makePaperLink("library.html", record.paper_id, card.id, "在论文库查看", "在论文库查看《" + meta.title + "》");
    inLibrary.className = "analysis-library-link";
    card.appendChild(inLibrary);
    card.appendChild(problem);

    function addList(label, items) {
      if (!items || !items.length) return;
      var h = document.createElement("p"); h.className = "analysis-label"; h.textContent = label;
      var ul = document.createElement("ul"); ul.className = "analysis-points";
      items.forEach(function (item) { var li = document.createElement("li"); li.textContent = item; ul.appendChild(li); });
      card.appendChild(h); card.appendChild(ul);
    }
    addList("特征点", record.features);
    addList("创新点", record.innovation);

    var limitation = document.createElement("p"); limitation.className = "analysis-limit";
    var lb = document.createElement("strong"); lb.textContent = "局限："; limitation.appendChild(lb);
    limitation.appendChild(document.createTextNode(record.limitations || ""));
    card.appendChild(limitation);

    var flags = analysisFlagList(record);
    if (flags.length) {
      var flagBox = document.createElement("p"); flagBox.className = "analysis-flags";
      flags.forEach(function (flag) {
        var chip = document.createElement("span");
        chip.className = "analysis-flag" + (flag.indexOf("direction_mismatch") === 0 ? " analysis-flag-warn" : "");
        chip.textContent = flag;
        flagBox.appendChild(chip);
      });
      card.appendChild(flagBox);
    }
    var quote = document.createElement("blockquote"); quote.className = "analysis-quote";
    quote.textContent = record.quote || "";
    card.appendChild(quote);
    return card;
  }

  function renderAnalyses(stateMode) {
    if (!analysesBox || !analyses.length) return;
    var list = filteredAnalyses();
    analysesBox.innerHTML = "";
    var order = dirList.length ? dirList : Object.keys(list.reduce(function (acc, r) { acc[r.direction] = true; return acc; }, {}));
    var groups = {};
    var firstVisibleGroup = true;
    list.forEach(function (record) { (groups[record.direction] = groups[record.direction] || []).push(record); });
    order.forEach(function (direction, index) {
      var records = groups[direction];
      if (!records || !records.length) return;
      var details = document.createElement("details");
      details.className = "analysis-group";
      details.dataset.direction = direction;
      var requestedOpen = (new URLSearchParams(window.location.search).get("open") || "").split(",");
      var hasPaper = records.some(function (record) { return record.paper_id === anState.paper; });
      if (requestedOpen.indexOf(direction) !== -1 || (anState.paper && hasPaper) || firstVisibleGroup) details.open = true;
      if (details.open) firstVisibleGroup = false;
      var summary = document.createElement("summary");
      summary.textContent = direction + " · " + records.length + " 篇";
      details.appendChild(summary);
      var body = document.createElement("div");
      body.className = "analysis-group-body";
      var rendered = false;
      function renderGroup() {
        if (rendered) return;
        rendered = true;
        records.forEach(function (record) { body.appendChild(analysisCard(record)); });
        if (anState.paper && records.some(function (record) { return record.paper_id === anState.paper; })) focusPaperTarget("analysis-" + anState.paper);
      }
      details.addEventListener("toggle", function () {
        if (details.open) renderGroup();
        writeAnalysisState("replace");
      });
      details.appendChild(body);
      analysesBox.appendChild(details);
      if (details.open) renderGroup();
    });
    if (!list.length) {
      var empty = document.createElement("p"); empty.className = "ai-unavailable";
      empty.textContent = "没有符合条件的分析。请调整关键词或筛选条件。";
      analysesBox.appendChild(empty);
    }
    if (anCount) anCount.textContent = "共 " + list.length + " 条" + (list.length !== analyses.length ? "（分析总计 " + analyses.length + " 条）" : "");
    if (anSummary) {
      var high = list.filter(function (r) { return r.evidence_strength === "high"; }).length;
      var medium = list.filter(function (r) { return r.evidence_strength === "medium"; }).length;
      var low = list.filter(function (r) { return r.evidence_strength === "low"; }).length;
      var flagged = list.filter(function (r) { return (r.flags || []).length; }).length;
      var mismatch = list.filter(function (r) {
        return (r.flags || []).some(function (f) { return String(f).indexOf("direction_mismatch") === 0; });
      }).length;
      anSummary.textContent = "当前 " + list.length + " 条 · 摘要信息充分度 高 " + high + " / 中 " + medium + " / 低 " + low +
        " · 有质量标记 " + flagged + " 条（其中方向错配 " + mismatch + " 条）";
    }
    if (anClear) anClear.hidden = !(anState.q || anState.paper || anState.direction || anState.strength || anState.flag);
    renderReturnContext();
    writeAnalysisState(stateMode || "replace");
    if (anState.paper && list.length) focusPaperTarget("analysis-" + anState.paper);
  }

  function initAnalysisControls() {
    if (!analysesBox || !anSearch || !anDirection) return;
    var seen = {};
    analyses.forEach(function (record) { if (!seen[record.direction]) { seen[record.direction] = true; } });
    Object.keys(seen).sort(function (a, b) { return dirList.indexOf(a) - dirList.indexOf(b); }).forEach(function (direction) {
      var option = document.createElement("option"); option.value = direction; option.textContent = direction;
      anDirection.appendChild(option);
    });
    anSearch.addEventListener("input", function () { anState.q = anSearch.value; anState.paper = ""; writeAnalysisState("replace"); renderAnalyses(); });
    anDirection.addEventListener("change", function () { anState.direction = anDirection.value; anState.paper = ""; writeAnalysisState("push"); renderAnalyses(); });
    if (anStrength) anStrength.addEventListener("change", function () { anState.strength = anStrength.value; anState.paper = ""; writeAnalysisState("push"); renderAnalyses(); });
    if (anFlag) anFlag.addEventListener("change", function () { anState.flag = anFlag.value; anState.paper = ""; writeAnalysisState("push"); renderAnalyses(); });
    if (anClear) anClear.addEventListener("click", function () {
      anState = { q: "", direction: "", strength: "", flag: "", paper: "" };
      anSearch.value = ""; anDirection.value = "";
      if (anStrength) anStrength.value = "";
      if (anFlag) anFlag.value = "";
      writeAnalysisState("push");
      renderAnalyses();
      anSearch.focus();
    });
  }

  function renderStats() {
    var total = $("stat-total");
    if (!total) return;
    var c = (meta && meta.counts) || {};
    total.textContent = c.total != null ? c.total : papers.length;
    $("stat-featured").textContent = c.featured != null ? c.featured : papers.filter(function (p) { return p.featured; }).length;
    $("stat-directions").textContent = (c.by_direction ? Object.keys(c.by_direction).length : 8);
    var langs = c.by_language ? Object.keys(c.by_language).length : 2;
    $("stat-langs").textContent = langs;
  }

  // Prefer the generated classic-script bundle so file:// pages do not rely on fetch.
  var OFFLINE = (typeof window !== "undefined" && window.__LIBRARY_DATA__) || null;
  function loadJSON(path) {
    var key = path.replace(/^data\//, "").replace(/\.json$/, "").replace(/-/g, "_");
    if (OFFLINE && Object.prototype.hasOwnProperty.call(OFFLINE, key)) return Promise.resolve(OFFLINE[key]);
    return fetch(path, { cache: "no-store" }).then(function (response) {
      if (!response.ok) throw new Error(path + " HTTP " + response.status);
      return response.json();
    });
  }

  function pageDataPaths() {
    var paths = ["data/papers.json"];
    if (deepReadBox) paths.push("data/deep-reads.json");
    if (careerBox) paths.push("data/career-topic.json");
    if (analysesBox) paths.push("data/paper-analyses.json");
    return paths;
  }

  function loadOptionalPageData() {
    var optional = [];
    if (aiSupplementBox) optional.push(["data/ai-supplement.json", renderAISupplement]);
    if (mathSupplementBox) optional.push(["data/math-supplement.json", renderMathSupplement]);
    if (mathModelingBox) optional.push(["data/math-modeling-papers.json", renderMathModeling]);
    if (cybersecurityBox) optional.push(["data/cybersecurity-papers.json", renderCybersecurity]);
    optional.forEach(function (entry) {
      loadJSON(entry[0]).then(entry[1]).catch(function () { entry[1](null); });
    });
  }

  function fail(err) {
    if (appError) appError.hidden = false;
    if (appErrorMessage) appErrorMessage.textContent = "页面数据加载失败：" + ((err && err.message) || "未知错误") + "。请检查离线数据包是否随页面复制，或通过 HTTP 服务重新打开后重试。";
    if (appRetry) appRetry.hidden = false;
    if (window.console && console.error) console.error("Paper library data load failed", err);
  }

  function loadPageData() {
    var paths = pageDataPaths();
    Promise.all(paths.map(loadJSON)).then(function (values) {
      var data = { papers: [], meta: {}, directions: [], deepReads: [], careerTopic: null, paperAnalyses: [] };
      paths.forEach(function (path, index) {
        var key = path.replace(/^data\//, "").replace(/\.json$/, "").replace(/-/g, "_");
        var value = values[index];
        if (key === "papers") {
          data.papers = value.papers || [];
          data.meta = value.meta || {};
          data.directions = value.directions || [];
        }
        else if (key === "deep_reads") data.deepReads = value.papers || [];
        else if (key === "career_topic") data.careerTopic = value;
        else if (key === "paper_analyses") data.paperAnalyses = value.analyses || [];
      });
      if (!data.papers) throw new Error("Missing required paper data");
      if (appError) appError.hidden = true;
      boot(data);
    }).catch(fail);
  }

  window.addEventListener("popstate", handlePagePopState);
  window.addEventListener("hashchange", restoreHashTarget);
  if (appRetry) appRetry.addEventListener("click", loadPageData);
  loadPageData();
  function boot(data) {
    papers = data.papers || [];
    paperById = Object.create(null);
    papers.forEach(function (paper) { paperById[paper.id] = paper; });
    meta = data.meta || {};
    dirList = data.directions || [];
    deepReads = data.deepReads || [];
    deepReadById = Object.create(null);
    deepReads.forEach(function (item) { deepReadById[item.paper_id] = item; });
    careerTopic = data.careerTopic || null;
    analyses = data.paperAnalyses || [];
    analysisById = Object.create(null);
    analyses.forEach(function (record) { analysisById[record.paper_id] = record; });
    renderStats();
    renderFeatured();
    initControls();
    initAnalysisControls();
    restoreLibraryState();
    restoreAnalysisState();
    renderReturnContext();
    renderLibrary();
    renderDeepReads();
    renderCareerTopic();
    renderAnalyses();
    loadOptionalPageData();
    restoreHashTarget();
  }

  function initHeroParticles() {
    var canvas = $("hero-particles");
    if (!canvas || !canvas.getContext) return;
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) { canvas.style.display = "none"; return; }
    var ctx = canvas.getContext("2d");
    if (!ctx) return;
    var hero = canvas.closest(".hero");
    var pointer = { x: -1000, y: -1000 };
    var points = [];
    var frame = 0;
    var visible = true;
    var dpr = 1;
    var lowPower = (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 4) || window.innerWidth < 640;
    var count = lowPower ? 22 : 48;
    var linkDistance = lowPower ? 112 : 145;
    var palette = ["32,87,199", "11,116,133", "73,124,174"];

    function resize() {
      var rect = hero.getBoundingClientRect();
      dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      canvas.width = Math.max(1, Math.floor(rect.width * dpr));
      canvas.height = Math.max(1, Math.floor(rect.height * dpr));
      canvas.style.width = rect.width + "px";
      canvas.style.height = rect.height + "px";
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      if (!points.length) {
        for (var i = 0; i < count; i++) points.push({
          x: Math.random() * rect.width, y: Math.random() * rect.height,
          vx: (Math.random() - .5) * .16, vy: (Math.random() - .5) * .16,
          r: Math.random() * 1.4 + .7, c: palette[i % palette.length]
        });
      }
    }
    function draw() {
      if (!visible) { frame = 0; return; }
      var rect = hero.getBoundingClientRect();
      ctx.clearRect(0, 0, rect.width, rect.height);
      points.forEach(function (p) {
        p.x += p.vx; p.y += p.vy;
        if (p.x < -20 || p.x > rect.width + 20) p.vx *= -1;
        if (p.y < -20 || p.y > rect.height + 20) p.vy *= -1;
        var dx = pointer.x - p.x, dy = pointer.y - p.y, dist = Math.sqrt(dx * dx + dy * dy);
        if (dist < 150 && dist > 0) { p.x += dx / dist * .08; p.y += dy / dist * .08; }
      });
      for (var i = 0; i < points.length; i++) {
        var a = points[i];
        for (var j = i + 1; j < points.length; j++) {
          var b = points[j], dx = a.x - b.x, dy = a.y - b.y, dist = Math.sqrt(dx * dx + dy * dy);
          if (dist < linkDistance) {
            ctx.strokeStyle = "rgba(" + a.c + "," + ((1 - dist / linkDistance) * .17) + ")";
            ctx.lineWidth = .7; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
          }
        }
      }
      points.forEach(function (p) {
        ctx.fillStyle = "rgba(" + p.c + ",.42)"; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2); ctx.fill();
      });
      frame = requestAnimationFrame(draw);
    }
    canvas.addEventListener("pointermove", function (e) { var r = canvas.getBoundingClientRect(); pointer.x = e.clientX - r.left; pointer.y = e.clientY - r.top; });
    canvas.addEventListener("pointerleave", function () { pointer.x = -1000; pointer.y = -1000; });
    document.addEventListener("visibilitychange", function () { visible = !document.hidden; if (visible && !frame) frame = requestAnimationFrame(draw); });
    window.addEventListener("resize", resize, { passive: true });
    resize(); draw();
  }
})();

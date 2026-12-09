/* Independent innovation-site interaction; no paper-site runtime imports. */
(function () {
  "use strict";
  var data = window.__INNOVATION_DATA__;
  var $ = function (id) { return document.getElementById(id); };
  var panelByView = {
    records: $("view-records"),
    opportunities: $("view-opportunities"),
    pilot: $("view-pilot")
  };
  var state = { view: "records", q: "", direction: "", year: "", strength: "", flag: "", paper: "", page: 1 };
  var pageSize = 24;
  var recordsById = Object.create(null);

  function setUrl(mode) {
    var query = window.InnovationUrlState.serialize(state);
    var next = location.pathname + (query ? "?" + query : "") + location.hash;
    var current = location.pathname + location.search + location.hash;
    if (next === current) return;
    if (mode === "push") history.pushState({}, "", next);
    else history.replaceState({}, "", next);
  }


  function readUrl() {
    var parsed = window.InnovationUrlState.parse(location.search);
    state.view = parsed.view;
    state.q = parsed.q;
    state.direction = parsed.direction;
    state.year = parsed.year;
    state.strength = parsed.strength;
    state.flag = parsed.flag;
    state.paper = parsed.paper;
    state.page = parsed.page;
    $("search-records").value = state.q;
    $("filter-direction").value = state.direction;
    $("filter-year").value = state.year;
    $("filter-strength").value = state.strength;
    $("filter-flag").value = state.flag;
  }

  function node(tag, className, text) {
    var element = document.createElement(tag);
    if (className) element.className = className;
    element.textContent = text == null ? "" : String(text);
    return element;
  }

  function appendSection(parent, heading, content) {
    if (content == null || content === "" || (Array.isArray(content) && !content.length)) return;
    var section = document.createElement("section"); section.className = "detail-section";
    section.appendChild(node("h4", "", heading));
    if (Array.isArray(content)) {
      var list = document.createElement("ul");
      content.forEach(function (item) { list.appendChild(node("li", "", item)); });
      section.appendChild(list);
    } else section.appendChild(node("p", "", content));
    parent.appendChild(section);
  }

  function renderScope() {
    var scope = $("scope-line"); scope.replaceChildren();
    [
      data.meta.records_count + " 条非模板逐篇分析",
      data.meta.template_excluded + " 条模板已排除",
      data.opportunities.length + " 条待核查候选",
      data.meta.direction_corrections + " 条领域修正"
    ].forEach(function (label) { scope.appendChild(node("span", "", label)); });
    $("opportunity-nav-count").textContent = data.opportunities.length;
  }

  function filteredRecords() {
    var q = state.q.trim().toLocaleLowerCase();
    return data.records.filter(function (record) {
      if (state.direction && record.effective_domain !== state.direction) return false;
      if (state.year && String(record.year) !== state.year) return false;
      if (state.strength && record.evidence_strength !== state.strength) return false;
      if (state.flag === "flagged" && !record.flags.length) return false;
      if (state.flag === "mismatch" && !record.direction_note) return false;
      if (!q) return true;
      var haystack = [record.paper_id, record.title, record.venue, record.doi,
        record.problem, record.innovation.join(" "), record.quote].join(" ").toLocaleLowerCase();
      return haystack.indexOf(q) !== -1;
    });
  }

  function renderList(records) {
    var start = (state.page - 1) * pageSize;
    var visible = records.slice(start, start + pageSize);
    var list = $("record-list"); list.replaceChildren();
    visible.forEach(function (record) {
      var button = document.createElement("button");
      button.type = "button";
      button.className = "record-choice";
      button.setAttribute("aria-pressed", String(record.paper_id === state.paper));
      button.setAttribute("aria-label", record.paper_id + " · " + record.title);
      button.appendChild(node("span", "record-choice-title", record.title));
      var meta = document.createElement("span"); meta.className = "record-choice-meta";
      meta.appendChild(node("span", "record-choice-id", record.paper_id));
      meta.appendChild(node("span", "", record.year || "年份未标"));
      meta.appendChild(node("span", "", record.effective_domain));
      var evidence = node("span", "evidence-stamp", "摘要级");
      evidence.title = "摘要信息充分度：" + record.evidence_strength + "；不是论文质量评分";
      meta.appendChild(evidence); button.appendChild(meta);
      button.addEventListener("click", function () {
        state.paper = record.paper_id;
        setUrl("replace");
        renderRecords(false);
      });
      list.appendChild(button);
    });
    var pages = Math.ceil(records.length / pageSize);
    $("result-count").textContent = records.length + " 条记录";
    $("page-count").textContent = records.length ? state.page + " / " + pages : "0 条记录";
    $("previous-page").disabled = state.page <= 1;
    $("next-page").disabled = state.page >= pages;
    $("results-status").textContent = records.length ? "已筛出 " + records.length + " 条摘要级分析" : "没有匹配记录；可放宽筛选条件。";
    return visible;
  }

  function renderDetail(record) {
    var detail = $("record-detail"); detail.replaceChildren();
    if (!record) { detail.appendChild(node("p", "detail-empty", "尚无匹配记录。请调整关键词或筛选条件。")); return; }
    var header = document.createElement("header"); header.className = "detail-header";
    var kicker = document.createElement("div"); kicker.className = "detail-kicker";
    kicker.appendChild(node("span", "detail-id", record.paper_id));
    kicker.appendChild(node("span", "evidence-stamp", "摘要级分析"));
    if (record.direction_note) kicker.appendChild(node("span", "opportunity-status", "领域已修正"));
    header.appendChild(kicker); header.appendChild(node("h3", "", record.title));
    header.appendChild(node("p", "detail-meta", [record.year, record.venue, record.effective_domain].filter(Boolean).join(" · ")));
    detail.appendChild(header);
    var body = document.createElement("div"); body.className = "detail-body";
    appendSection(body, "创新点（摘要级分析记录）", record.innovation);
    appendSection(body, "研究问题", record.problem);
    appendSection(body, "方法 / 设计特征", record.features);
    appendSection(body, "记录的局限与待核查边界", record.limitations);
    appendSection(body, "原始方向", record.direction_note || record.direction);
    var quoteSection = document.createElement("section"); quoteSection.className = "detail-section";
    quoteSection.appendChild(node("h4", "", "可追溯摘要引文"));
    quoteSection.appendChild(node("blockquote", "quote-box", record.quote));
    quoteSection.appendChild(node("p", "pilot-source", "引文可在本地存档摘要中匹配；这不证明全部分析推论由该句充分支持。"));
    body.appendChild(quoteSection);
    if (record.flags.length) appendSection(body, "质量标记", record.flags);
    if (record.url) {
      var links = document.createElement("div"); links.className = "detail-links";
      var source = document.createElement("a"); source.href = record.url; source.target = "_blank"; source.rel = "noopener noreferrer";
      source.textContent = record.doi ? "打开 DOI / 原文入口" : "打开来源入口";
      links.appendChild(source); body.appendChild(links);
    }
    detail.appendChild(body);
  }

  function renderRecords(resetPage) {
    if (resetPage) state.page = 1;
    var records = filteredRecords();
    var maxPage = Math.max(1, Math.ceil(records.length / pageSize));
    if (state.page > maxPage) state.page = maxPage;
    var visible = renderList(records);
    var chosen = state.paper ? recordsById[state.paper] : null;
    var selectedRecord = chosen && visible.some(function (record) { return record.paper_id === chosen.paper_id; });
    if (!selectedRecord) state.paper = "";
    renderDetail(selectedRecord ? chosen : null);
    setUrl("replace");
  }

  function renderOpportunities() {
    var list = $("opportunity-list"); list.replaceChildren();
    data.opportunities.forEach(function (item) {
      var card = document.createElement("article"); card.className = "opportunity-card";
      card.appendChild(node("span", "opportunity-status", item.status));
      if (item.review_priority) card.appendChild(node("span", "priority-label", "核查次序 " + item.review_priority + " · 非投入排序"));
      card.appendChild(node("h3", "", item.number + "｜" + item.title));
      var fields = document.createElement("dl");
      [["候选命题", item.fields["命题"]], ["摘要线索与待核查前提", item.fields["证据与缺口"]],
        ["拟议的起步实验", item.fields["最小实验"]], ["不支持假设的结果", item.fields["证伪条件"]],
        ["判定边界", item.fields["判定边界"]], ["投入前提", item.fields["投入前提"]],
        ["摘要线索充分度（非新颖性）", item.fields["当前摘要依据"]]].forEach(function (pair) {
        fields.appendChild(node("dt", "", pair[0])); fields.appendChild(node("dd", "", pair[1]));
      });
      card.appendChild(fields);
      if (item.references.length) {
        var refs = document.createElement("div"); refs.className = "opportunity-refs";
        refs.appendChild(node("strong", "", "简报引用记录："));
        item.references.forEach(function (reference) {
          if (!reference.url) return;
          var anchor = document.createElement("a"); anchor.href = reference.url; anchor.target = "_blank"; anchor.rel = "noopener noreferrer";
          anchor.textContent = reference.paper_id + " · " + reference.title; refs.appendChild(anchor);
        });
        card.appendChild(refs);
      }
      list.appendChild(card);
    });
  }

  function renderPilot() {
    var pilot = data.pilot, panel = $("pilot-content"); panel.replaceChildren();
    var article = document.createElement("article"); article.className = "pilot-panel";
    article.appendChild(node("span", "pilot-status", pilot.status));
    article.appendChild(node("h3", "", pilot.title));
    article.appendChild(node("p", "detail-meta", pilot.evidence_level));
    var columns = document.createElement("div"); columns.className = "pilot-columns";
    var results = document.createElement("section"); results.appendChild(node("h3", "", "已记录的试点结果"));
    var resultList = document.createElement("ul"); pilot.results.forEach(function (line) { resultList.appendChild(node("li", "", line)); }); results.appendChild(resultList);
    var limits = document.createElement("section"); limits.appendChild(node("h3", "", "有效性威胁（原记录）"));
    var limitList = document.createElement("ul"); pilot.limitations.forEach(function (line) { limitList.appendChild(node("li", "", line)); }); limits.appendChild(limitList);
    columns.appendChild(results); columns.appendChild(limits); article.appendChild(columns);
    article.appendChild(node("p", "pilot-source", "来源：" + pilot.source + "。这是记录中的试点结果，不是跨引擎、生产负载或全文审查结论。"));
    panel.appendChild(article);
  }

  function setView(view, push) {
    state.view = Object.prototype.hasOwnProperty.call(panelByView, view) ? view : "records";
    Object.keys(panelByView).forEach(function (key) {
      panelByView[key].hidden = key !== state.view;
      document.querySelectorAll("[data-view]").forEach(function (button) {
        if (button.dataset.view === key) button.setAttribute("aria-pressed", String(key === state.view));
      });
    });
    setUrl(push ? "push" : "replace");
  }

  function bind() {
    var search = $("search-records");
    search.addEventListener("input", function () { state.q = search.value; state.page = 1; setUrl("replace"); renderRecords(false); });
    [["filter-direction", "direction"], ["filter-year", "year"], ["filter-strength", "strength"], ["filter-flag", "flag"]].forEach(function (pair) {
      $(pair[0]).addEventListener("change", function (event) {
        state[pair[1]] = event.currentTarget.value; state.page = 1; state.paper = "";
        setUrl("push"); renderRecords(false);
      });
    });
    $("clear-filters").addEventListener("click", function () {
      state.q = ""; state.direction = ""; state.year = ""; state.strength = ""; state.flag = ""; state.paper = ""; state.page = 1;
      search.value = ""; $("filter-direction").value = ""; $("filter-year").value = "";
      $("filter-strength").value = ""; $("filter-flag").value = "";
      setUrl("push"); renderRecords(false); search.focus();
    });
    $("previous-page").addEventListener("click", function () { state.page = Math.max(1, state.page - 1); setUrl("push"); renderRecords(false); });
    $("next-page").addEventListener("click", function () { state.page += 1; setUrl("push"); renderRecords(false); });
    document.querySelectorAll("[data-view]").forEach(function (button) {
      button.addEventListener("click", function () { setView(button.dataset.view, true); });
    });
    window.addEventListener("popstate", function () { readUrl(); setView(state.view, false); renderRecords(false); });
  }

  function populateFilters() {
    data.directions.forEach(function (direction) {
      var option = document.createElement("option"); option.value = direction; option.textContent = direction; $("filter-direction").appendChild(option);
    });
    data.years.forEach(function (year) {
      var option = document.createElement("option"); option.value = String(year); option.textContent = String(year); $("filter-year").appendChild(option);
    });
  }

  function fail(message) {
    var error = $("site-error"); error.hidden = false; error.textContent = message;
  }

  if (!data || !Array.isArray(data.records) || !Array.isArray(data.opportunities) || !data.pilot) {
    fail("创新点数据未能加载。请确认本目录中的 data/innovation-data.js 与页面一起发布。");
    return;
  }
  data.records.forEach(function (record) { recordsById[record.paper_id] = record; });
  populateFilters(); readUrl(); renderScope(); renderOpportunities(); renderPilot(); bind();
  Object.keys(panelByView).forEach(function (key) { panelByView[key].hidden = true; });
  setView(state.view, false); renderRecords(false);
})();

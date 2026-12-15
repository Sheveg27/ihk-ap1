/* IHK AP1 multi-page sessionStorage trainer controller (hub + card pages). */
(function () {
  "use strict";

  var SESSION_STORAGE_KEY = "ap1.trainer.session.v1";
  var PREFS_STORAGE_KEY = "ap1.trainer.prefs.v1";
  var SCHEMA_VERSION = 1;
  var CARD_KEY_RE = /^[a-z0-9]+(?:-[a-z0-9]+)*\/[a-z0-9]+(?:-[a-z0-9]+)*$/;
  var STYLE_ELEMENT_ID = "ap1-trainer-styles";
  var activeKeydownHandler = null;

  var TRAINER_CSS = [
    ".ap1-trainer-hub { display: flex; flex-direction: column; gap: 0.9rem; margin-top: 0.5rem; }",
    ".ap1-resume-banner {",
    "  display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;",
    "  gap: 0.6rem; padding: 0.65rem 0.85rem; border-radius: 0.35rem;",
    "  border: 1px solid var(--md-primary-fg-color);",
    "  background: var(--md-code-bg-color);",
    "}",
    ".ap1-resume-actions { display: flex; flex-wrap: wrap; gap: 0.5rem; }",
    ".ap1-controls-box {",
    "  display: flex; flex-direction: column; gap: 0.7rem; padding: 0.85rem;",
    "  border: 1px solid var(--md-default-fg-color--lightest);",
    "  border-radius: 0.35rem; background: var(--md-code-bg-color);",
    "}",
    ".ap1-controls-row {",
    "  display: flex; flex-wrap: wrap; align-items: center; gap: 0.6rem;",
    "}",
    ".ap1-controls-row--spread { justify-content: space-between; }",
    ".ap1-input, .ap1-select {",
    "  padding: 0.42rem 0.6rem; border-radius: 0.25rem;",
    "  border: 1px solid var(--md-default-fg-color--lighter);",
    "  background: var(--md-default-bg-color); color: var(--md-default-fg-color);",
    "  font-size: 0.78rem; line-height: 1.3;",
    "}",
    ".ap1-input { flex: 1 1 15rem; min-width: 12rem; }",
    ".ap1-select { flex: 0 1 12rem; min-width: 9.5rem; }",
    ".ap1-checkbox-group { display: flex; flex-wrap: wrap; align-items: center; gap: 0.9rem; }",
    ".ap1-checkbox-label {",
    "  display: inline-flex; align-items: center; gap: 0.35rem;",
    "  font-size: 0.78rem; cursor: pointer; user-select: none;",
    "}",
    ".ap1-launch-group { display: flex; flex-wrap: wrap; align-items: center; gap: 0.65rem; }",
    ".ap1-count-label { font-size: 0.78rem; color: var(--md-default-fg-color--light); }",
    ".ap1-btn {",
    "  display: inline-flex; align-items: center; justify-content: center; gap: 0.3rem;",
    "  padding: 0.4rem 0.75rem; border-radius: 0.25rem;",
    "  border: 1px solid var(--md-default-fg-color--lighter);",
    "  background: var(--md-default-bg-color); color: var(--md-default-fg-color);",
    "  font-size: 0.76rem; font-weight: 600; text-decoration: none; cursor: pointer;",
    "  transition: border-color 0.15s ease, opacity 0.15s ease;",
    "}",
    ".ap1-btn:hover:not(:disabled) { border-color: var(--md-accent-fg-color); }",
    ".ap1-btn:disabled { opacity: 0.45; cursor: not-allowed; }",
    ".ap1-btn--primary {",
    "  border-color: var(--md-primary-fg-color);",
    "  background: var(--md-primary-fg-color); color: var(--md-primary-bg-color);",
    "}",
    ".ap1-btn--primary:hover:not(:disabled) { opacity: 0.92; }",
    ".ap1-btn--danger:hover:not(:disabled) { border-color: #d32f2f; color: #d32f2f; }",
    ".ap1-table-wrap { width: 100%; overflow-x: auto; }",
    ".ap1-table { width: 100%; border-collapse: collapse; font-size: 0.78rem; }",
    ".ap1-table th, .ap1-table td {",
    "  padding: 0.55rem 0.65rem; text-align: left; vertical-align: top;",
    "  border-bottom: 1px solid var(--md-default-fg-color--lightest);",
    "}",
    ".ap1-sort-btn {",
    "  background: none; border: none; padding: 0; color: inherit;",
    "  font: inherit; font-weight: 700; cursor: pointer; white-space: nowrap;",
    "}",
    ".ap1-sort-btn:hover { color: var(--md-accent-fg-color); }",
    ".ap1-topic-badge {",
    "  display: inline-block; padding: 0.12rem 0.42rem; border-radius: 0.2rem;",
    "  background: var(--md-code-bg-color); font-family: var(--md-code-font-family);",
    "  font-size: 0.72rem; white-space: nowrap;",
    "}",
    ".ap1-tags-cell { display: flex; flex-wrap: wrap; gap: 0.28rem; }",
    ".ap1-tag-chip {",
    "  padding: 0.1rem 0.4rem; border-radius: 0.2rem;",
    "  border: 1px solid var(--md-default-fg-color--lightest);",
    "  background: var(--md-code-bg-color); color: var(--md-default-fg-color);",
    "  font-size: 0.7rem; cursor: pointer;",
    "}",
    ".ap1-tag-chip:hover, .ap1-tag-chip--active {",
    "  border-color: var(--md-primary-fg-color); color: var(--md-primary-fg-color);",
    "  font-weight: 600;",
    "}",
    ".ap1-empty-cell {",
    "  text-align: center; padding: 1.2rem; color: var(--md-default-fg-color--light);",
    "}",
    ".ap1-card-bar {",
    "  display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;",
    "  gap: 0.6rem; padding: 0.65rem 0.8rem; margin-bottom: 0.9rem;",
    "  border: 1px solid var(--md-primary-fg-color); border-radius: 0.35rem;",
    "  background: var(--md-code-bg-color);",
    "}",
    ".ap1-card-bar__main, .ap1-card-bar__side {",
    "  display: flex; flex-wrap: wrap; align-items: center; gap: 0.5rem;",
    "}",
    ".ap1-card-bar__status { font-size: 0.78rem; font-weight: 600; padding: 0 0.25rem; }",
    ".ap1-answer-placeholder {",
    "  margin: 1rem 0; padding: 1.25rem 1rem; text-align: center;",
    "  border: 1.5px dashed var(--md-default-fg-color--lighter); border-radius: 0.35rem;",
    "  color: var(--md-default-fg-color--light); font-size: 0.82rem; cursor: pointer;",
    "  user-select: none;",
    "}",
    ".ap1-answer-placeholder:hover { border-color: var(--md-accent-fg-color); }",
    ".ap1-hidden { display: none !important; }"
  ].join("\n");

  function ensureStyles() {
    if (document.getElementById(STYLE_ELEMENT_ID)) {
      return;
    }
    var styleEl = document.createElement("style");
    styleEl.id = STYLE_ELEMENT_ID;
    styleEl.textContent = TRAINER_CSS;
    document.head.appendChild(styleEl);
  }

  function isValidCardKey(value) {
    return typeof value === "string" && CARD_KEY_RE.test(value);
  }

  function safeReadJson(key) {
    try {
      var raw = window.sessionStorage.getItem(key);
      if (!raw) {
        return null;
      }
      return JSON.parse(raw);
    } catch (_err) {
      return null;
    }
  }

  function safeWriteJson(key, payload) {
    try {
      window.sessionStorage.setItem(key, JSON.stringify(payload));
    } catch (_err) {
      /* Ignore storage quota or privacy-mode errors. */
    }
  }

  function safeRemoveItem(key) {
    try {
      window.sessionStorage.removeItem(key);
    } catch (_err) {
      /* Ignore storage errors. */
    }
  }

  function readSession() {
    var data = safeReadJson(SESSION_STORAGE_KEY);
    if (!data || typeof data !== "object") {
      return null;
    }
    if (data.version !== SCHEMA_VERSION) {
      return null;
    }
    if (
      typeof data.siteRoot !== "string" ||
      !data.siteRoot.startsWith("/") ||
      !data.siteRoot.endsWith("/")
    ) {
      return null;
    }
    if (typeof data.hubUrl !== "string" || !data.hubUrl.startsWith("/")) {
      return null;
    }
    if (typeof data.hideAnswer !== "boolean") {
      return null;
    }
    if (!Array.isArray(data.keys) || data.keys.length === 0) {
      return null;
    }
    for (var i = 0; i < data.keys.length; i += 1) {
      if (!isValidCardKey(data.keys[i])) {
        return null;
      }
    }
    if (
      typeof data.index !== "number" ||
      !Number.isInteger(data.index) ||
      data.index < 0 ||
      data.index >= data.keys.length
    ) {
      return null;
    }
    return {
      version: SCHEMA_VERSION,
      siteRoot: data.siteRoot,
      hubUrl: data.hubUrl,
      hideAnswer: data.hideAnswer,
      index: data.index,
      keys: data.keys.slice()
    };
  }

  function writeSession(session) {
    safeWriteJson(SESSION_STORAGE_KEY, session);
  }

  function clearSession() {
    safeRemoveItem(SESSION_STORAGE_KEY);
  }

  function resolveHubLocations(pathname) {
    if (pathname.endsWith("/trainer/index.html")) {
      var rootFromIndex = pathname.slice(0, -("trainer/index.html".length));
      return { siteRoot: rootFromIndex, hubUrl: rootFromIndex + "trainer/" };
    }
    if (pathname.endsWith("/trainer.html")) {
      var rootFromHtml = pathname.slice(0, -("trainer.html".length));
      return { siteRoot: rootFromHtml, hubUrl: rootFromHtml + "trainer.html" };
    }
    if (pathname.endsWith("/trainer/")) {
      var rootFromDir = pathname.slice(0, -("trainer/".length));
      return { siteRoot: rootFromDir, hubUrl: rootFromDir + "trainer/" };
    }
    if (pathname.endsWith("/trainer")) {
      var rootFromBare = pathname.slice(0, -("trainer".length));
      return { siteRoot: rootFromBare, hubUrl: rootFromBare + "trainer/" };
    }
    var normalized = pathname.endsWith("/") ? pathname : pathname + "/";
    return { siteRoot: normalized, hubUrl: normalized };
  }

  function buildCardUrl(siteRoot, hubUrl, cardKey) {
    if (hubUrl.endsWith(".html") && !hubUrl.endsWith("/index.html")) {
      return siteRoot + cardKey + ".html";
    }
    return siteRoot + cardKey + "/";
  }

  function extractCardKeyFromPath(pathname, siteRoot) {
    if (!pathname.startsWith(siteRoot)) {
      return null;
    }
    var rel = pathname.slice(siteRoot.length);
    rel = rel
      .replace(/\/index\.html$/, "")
      .replace(/\.html$/, "")
      .replace(/^\/+|\/+$/g, "");
    return isValidCardKey(rel) ? rel : null;
  }

  function fisherYatesShuffle(items) {
    var copy = items.slice();
    for (var i = copy.length - 1; i > 0; i -= 1) {
      var j = Math.floor(Math.random() * (i + 1));
      var tmp = copy[i];
      copy[i] = copy[j];
      copy[j] = tmp;
    }
    return copy;
  }

  function detachKeydownHandler() {
    if (activeKeydownHandler !== null) {
      document.removeEventListener("keydown", activeKeydownHandler);
      activeKeydownHandler = null;
    }
  }

  function isInteractiveFocus(event) {
    var searchToggle = document.getElementById("__search");
    if (searchToggle && searchToggle.checked) {
      return true;
    }
    var target = event.target || document.activeElement;
    if (!target || typeof target.tagName !== "string") {
      return false;
    }
    var tag = target.tagName.toUpperCase();
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") {
      return true;
    }
    if (target.isContentEditable) {
      return true;
    }
    if (typeof target.closest === "function" && target.closest(".md-search")) {
      return true;
    }
    return false;
  }

  function parseCatalogData() {
    var scriptEl = document.getElementById("ap1-trainer-data");
    if (!scriptEl || !scriptEl.textContent) {
      return null;
    }
    try {
      var parsed = JSON.parse(scriptEl.textContent);
      if (!parsed || !Array.isArray(parsed.cards)) {
        return null;
      }
      return parsed;
    } catch (_err) {
      return null;
    }
  }

  function loadPrefs(topics, tags) {
    var defaults = {
      query: "",
      topic: "",
      tag: "",
      hideAnswer: true,
      shuffle: false,
      sortBy: "question",
      sortDir: "asc"
    };
    var saved = safeReadJson(PREFS_STORAGE_KEY);
    if (!saved || typeof saved !== "object") {
      return defaults;
    }
    if (typeof saved.query === "string") {
      defaults.query = saved.query;
    }
    if (typeof saved.topic === "string" && topics.indexOf(saved.topic) !== -1) {
      defaults.topic = saved.topic;
    }
    if (typeof saved.tag === "string" && tags.indexOf(saved.tag) !== -1) {
      defaults.tag = saved.tag;
    }
    if (typeof saved.hideAnswer === "boolean") {
      defaults.hideAnswer = saved.hideAnswer;
    }
    if (typeof saved.shuffle === "boolean") {
      defaults.shuffle = saved.shuffle;
    }
    if (
      saved.sortBy === "question" ||
      saved.sortBy === "topic" ||
      saved.sortBy === "tags"
    ) {
      defaults.sortBy = saved.sortBy;
    }
    if (saved.sortDir === "asc" || saved.sortDir === "desc") {
      defaults.sortDir = saved.sortDir;
    }
    return defaults;
  }

  function mountTrainerHub(rootEl) {
    var catalog = parseCatalogData();
    if (!catalog) {
      rootEl.textContent = "Ошибка загрузки каталога карточек.";
      return;
    }

    var topics = Array.isArray(catalog.topics) ? catalog.topics : [];
    var tags = Array.isArray(catalog.tags) ? catalog.tags : [];
    var allCards = catalog.cards;
    var locations = resolveHubLocations(window.location.pathname);
    var prefs = loadPrefs(topics, tags);
    var collator = new Intl.Collator("de", { sensitivity: "base", numeric: true });

    rootEl.textContent = "";
    var container = document.createElement("div");
    container.className = "ap1-trainer-hub";

    var resumeWrap = document.createElement("div");
    container.appendChild(resumeWrap);

    function renderResumeBanner() {
      resumeWrap.textContent = "";
      var existingSession = readSession();
      if (!existingSession) {
        return;
      }
      var banner = document.createElement("div");
      banner.className = "ap1-resume-banner";

      var label = document.createElement("span");
      var stepText = (existingSession.index + 1) + " / " + existingSession.keys.length;
      label.textContent = "Незавершённая сессия тренировки (" + stepText + ")";
      banner.appendChild(label);

      var actions = document.createElement("div");
      actions.className = "ap1-resume-actions";

      var continueBtn = document.createElement("button");
      continueBtn.type = "button";
      continueBtn.className = "ap1-btn ap1-btn--primary";
      continueBtn.textContent = "Продолжить (" + stepText + ")";
      continueBtn.addEventListener("click", function () {
        var targetKey = existingSession.keys[existingSession.index];
        window.location.href = buildCardUrl(
          existingSession.siteRoot,
          existingSession.hubUrl,
          targetKey
        );
      });

      var resetBtn = document.createElement("button");
      resetBtn.type = "button";
      resetBtn.className = "ap1-btn ap1-btn--danger";
      resetBtn.textContent = "Сбросить";
      resetBtn.addEventListener("click", function () {
        clearSession();
        renderResumeBanner();
      });

      actions.appendChild(continueBtn);
      actions.appendChild(resetBtn);
      banner.appendChild(actions);
      resumeWrap.appendChild(banner);
    }

    var controlsBox = document.createElement("div");
    controlsBox.className = "ap1-controls-box";

    var filterRow = document.createElement("div");
    filterRow.className = "ap1-controls-row";

    var searchInput = document.createElement("input");
    searchInput.type = "search";
    searchInput.className = "ap1-input";
    searchInput.placeholder = "Поиск по вопросу/тегу...";
    searchInput.setAttribute("aria-label", "Поиск по вопросу или тегу");
    searchInput.value = prefs.query;

    var topicSelect = document.createElement("select");
    topicSelect.className = "ap1-select";
    topicSelect.setAttribute("aria-label", "Фильтр по теме");
    var allTopicsOpt = document.createElement("option");
    allTopicsOpt.value = "";
    allTopicsOpt.textContent = "Все темы";
    topicSelect.appendChild(allTopicsOpt);
    topics.forEach(function (topic) {
      var opt = document.createElement("option");
      opt.value = topic;
      opt.textContent = topic;
      topicSelect.appendChild(opt);
    });
    topicSelect.value = prefs.topic;

    var tagSelect = document.createElement("select");
    tagSelect.className = "ap1-select";
    tagSelect.setAttribute("aria-label", "Фильтр по тегу");
    var allTagsOpt = document.createElement("option");
    allTagsOpt.value = "";
    allTagsOpt.textContent = "Все теги";
    tagSelect.appendChild(allTagsOpt);
    tags.forEach(function (tag) {
      var opt = document.createElement("option");
      opt.value = tag;
      opt.textContent = tag;
      tagSelect.appendChild(opt);
    });
    tagSelect.value = prefs.tag;

    filterRow.appendChild(searchInput);
    filterRow.appendChild(topicSelect);
    filterRow.appendChild(tagSelect);

    var optionsRow = document.createElement("div");
    optionsRow.className = "ap1-controls-row ap1-controls-row--spread";

    var checkboxGroup = document.createElement("div");
    checkboxGroup.className = "ap1-checkbox-group";

    var hideLabel = document.createElement("label");
    hideLabel.className = "ap1-checkbox-label";
    var hideCheckbox = document.createElement("input");
    hideCheckbox.type = "checkbox";
    hideCheckbox.checked = prefs.hideAnswer;
    var hideText = document.createElement("span");
    hideText.textContent = "Скрывать ответ";
    hideLabel.appendChild(hideCheckbox);
    hideLabel.appendChild(hideText);

    var shuffleLabel = document.createElement("label");
    shuffleLabel.className = "ap1-checkbox-label";
    var shuffleCheckbox = document.createElement("input");
    shuffleCheckbox.type = "checkbox";
    shuffleCheckbox.checked = prefs.shuffle;
    var shuffleText = document.createElement("span");
    shuffleText.textContent = "Перемешать";
    shuffleLabel.appendChild(shuffleCheckbox);
    shuffleLabel.appendChild(shuffleText);

    checkboxGroup.appendChild(hideLabel);
    checkboxGroup.appendChild(shuffleLabel);

    var launchGroup = document.createElement("div");
    launchGroup.className = "ap1-launch-group";

    var countLabel = document.createElement("span");
    countLabel.className = "ap1-count-label";

    var startBtn = document.createElement("button");
    startBtn.type = "button";
    startBtn.className = "ap1-btn ap1-btn--primary";

    launchGroup.appendChild(countLabel);
    launchGroup.appendChild(startBtn);

    optionsRow.appendChild(checkboxGroup);
    optionsRow.appendChild(launchGroup);

    controlsBox.appendChild(filterRow);
    controlsBox.appendChild(optionsRow);
    container.appendChild(controlsBox);

    var tableWrap = document.createElement("div");
    tableWrap.className = "ap1-table-wrap";
    var table = document.createElement("table");
    table.className = "ap1-table";
    var thead = document.createElement("thead");
    var headerRow = document.createElement("tr");
    var tbody = document.createElement("tbody");

    var columns = [
      { id: "question", label: "Вопрос" },
      { id: "topic", label: "Тема" },
      { id: "tags", label: "Теги" }
    ];
    var sortButtons = {};

    columns.forEach(function (col) {
      var th = document.createElement("th");
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ap1-sort-btn";
      btn.addEventListener("click", function () {
        if (prefs.sortBy === col.id) {
          prefs.sortDir = prefs.sortDir === "asc" ? "desc" : "asc";
        } else {
          prefs.sortBy = col.id;
          prefs.sortDir = "asc";
        }
        safeWriteJson(PREFS_STORAGE_KEY, prefs);
        renderHubTable();
      });
      sortButtons[col.id] = { th: th, btn: btn, label: col.label };
      th.appendChild(btn);
      headerRow.appendChild(th);
    });

    thead.appendChild(headerRow);
    table.appendChild(thead);
    table.appendChild(tbody);
    tableWrap.appendChild(table);
    container.appendChild(tableWrap);
    rootEl.appendChild(container);

    var visibleCards = [];

    function getFilteredAndSortedCards() {
      var needle = prefs.query.trim().toLowerCase();
      var matched = allCards.filter(function (card) {
        if (prefs.topic && card.topic !== prefs.topic) {
          return false;
        }
        if (prefs.tag && (!Array.isArray(card.tags) || card.tags.indexOf(prefs.tag) === -1)) {
          return false;
        }
        if (!needle) {
          return true;
        }
        var haystack = (
          card.question +
          " " +
          card.topic +
          " " +
          card.slug +
          " " +
          (Array.isArray(card.tags) ? card.tags.join(" ") : "")
        ).toLowerCase();
        return haystack.indexOf(needle) !== -1;
      });

      var sign = prefs.sortDir === "asc" ? 1 : -1;
      matched.sort(function (a, b) {
        var left = "";
        var right = "";
        if (prefs.sortBy === "topic") {
          left = a.topic;
          right = b.topic;
        } else if (prefs.sortBy === "tags") {
          left = Array.isArray(a.tags) ? a.tags.join(", ") : "";
          right = Array.isArray(b.tags) ? b.tags.join(", ") : "";
        } else {
          left = a.question;
          right = b.question;
        }
        var cmp = collator.compare(left, right);
        if (cmp !== 0) {
          return cmp * sign;
        }
        return collator.compare(a.key, b.key);
      });
      return matched;
    }

    function launchSession(startCardKey) {
      if (visibleCards.length === 0) {
        return;
      }
      var orderedKeys = visibleCards.map(function (c) {
        return c.key;
      });
      var queueKeys;
      var startIndex = 0;

      if (prefs.shuffle) {
        if (startCardKey && orderedKeys.indexOf(startCardKey) !== -1) {
          var remaining = orderedKeys.filter(function (k) {
            return k !== startCardKey;
          });
          queueKeys = [startCardKey].concat(fisherYatesShuffle(remaining));
          startIndex = 0;
        } else {
          queueKeys = fisherYatesShuffle(orderedKeys);
          startIndex = 0;
        }
      } else {
        queueKeys = orderedKeys;
        if (startCardKey) {
          var idx = queueKeys.indexOf(startCardKey);
          startIndex = idx !== -1 ? idx : 0;
        }
      }

      var session = {
        version: SCHEMA_VERSION,
        siteRoot: locations.siteRoot,
        hubUrl: locations.hubUrl,
        hideAnswer: prefs.hideAnswer,
        index: startIndex,
        keys: queueKeys
      };
      writeSession(session);
      window.location.href = buildCardUrl(
        session.siteRoot,
        session.hubUrl,
        session.keys[session.index]
      );
    }

    function updateSortHeaders() {
      columns.forEach(function (col) {
        var entry = sortButtons[col.id];
        if (prefs.sortBy === col.id) {
          var arrow = prefs.sortDir === "asc" ? " \u25b2" : " \u25bc";
          entry.btn.textContent = entry.label + arrow;
          entry.th.setAttribute(
            "aria-sort",
            prefs.sortDir === "asc" ? "ascending" : "descending"
          );
        } else {
          entry.btn.textContent = entry.label;
          entry.th.setAttribute("aria-sort", "none");
        }
      });
    }

    function renderHubTable() {
      visibleCards = getFilteredAndSortedCards();
      updateSortHeaders();

      countLabel.textContent = "Показано: " + visibleCards.length + " / " + allCards.length;
      startBtn.textContent = "Тренировать (" + visibleCards.length + ")";
      startBtn.disabled = visibleCards.length === 0;

      tbody.textContent = "";
      if (visibleCards.length === 0) {
        var emptyTr = document.createElement("tr");
        var emptyTd = document.createElement("td");
        emptyTd.colSpan = 3;
        emptyTd.className = "ap1-empty-cell";
        emptyTd.textContent = "Карточки не найдены — измените поисковый запрос или фильтры.";
        emptyTr.appendChild(emptyTd);
        tbody.appendChild(emptyTr);
        return;
      }

      visibleCards.forEach(function (card) {
        var tr = document.createElement("tr");

        var questionTd = document.createElement("td");
        var link = document.createElement("a");
        link.href = buildCardUrl(locations.siteRoot, locations.hubUrl, card.key);
        link.textContent = card.question;
        link.addEventListener("click", function (event) {
          if (
            event.button !== 0 ||
            event.ctrlKey ||
            event.metaKey ||
            event.shiftKey ||
            event.altKey
          ) {
            return;
          }
          event.preventDefault();
          launchSession(card.key);
        });
        questionTd.appendChild(link);

        var topicTd = document.createElement("td");
        var topicBadge = document.createElement("span");
        topicBadge.className = "ap1-topic-badge";
        topicBadge.textContent = card.topic;
        topicTd.appendChild(topicBadge);

        var tagsTd = document.createElement("td");
        var tagsWrap = document.createElement("div");
        tagsWrap.className = "ap1-tags-cell";
        var cardTags = Array.isArray(card.tags) ? card.tags : [];
        cardTags.forEach(function (tag) {
          var chip = document.createElement("button");
          chip.type = "button";
          chip.className =
            "ap1-tag-chip" + (prefs.tag === tag ? " ap1-tag-chip--active" : "");
          chip.textContent = tag;
          chip.title = "Фильтровать по тегу " + tag;
          chip.addEventListener("click", function () {
            prefs.tag = prefs.tag === tag ? "" : tag;
            tagSelect.value = prefs.tag;
            safeWriteJson(PREFS_STORAGE_KEY, prefs);
            renderHubTable();
          });
          tagsWrap.appendChild(chip);
        });
        tagsTd.appendChild(tagsWrap);

        tr.appendChild(questionTd);
        tr.appendChild(topicTd);
        tr.appendChild(tagsTd);
        tbody.appendChild(tr);
      });
    }

    searchInput.addEventListener("input", function () {
      prefs.query = searchInput.value;
      safeWriteJson(PREFS_STORAGE_KEY, prefs);
      renderHubTable();
    });

    topicSelect.addEventListener("change", function () {
      prefs.topic = topicSelect.value;
      safeWriteJson(PREFS_STORAGE_KEY, prefs);
      renderHubTable();
    });

    tagSelect.addEventListener("change", function () {
      prefs.tag = tagSelect.value;
      safeWriteJson(PREFS_STORAGE_KEY, prefs);
      renderHubTable();
    });

    hideCheckbox.addEventListener("change", function () {
      prefs.hideAnswer = hideCheckbox.checked;
      safeWriteJson(PREFS_STORAGE_KEY, prefs);
    });

    shuffleCheckbox.addEventListener("change", function () {
      prefs.shuffle = shuffleCheckbox.checked;
      safeWriteJson(PREFS_STORAGE_KEY, prefs);
    });

    startBtn.addEventListener("click", function () {
      launchSession(null);
    });

    renderResumeBanner();
    renderHubTable();
  }

  function typesetMathIfPresent() {
    if (
      window.MathJax &&
      typeof window.MathJax.typesetPromise === "function"
    ) {
      window.MathJax.typesetPromise().catch(function () {
        /* Ignore transient MathJax errors. */
      });
    }
  }

  function mountCardTrainer() {
    var session = readSession();
    if (!session) {
      return;
    }
    var currentKey = extractCardKeyFromPath(window.location.pathname, session.siteRoot);
    if (!currentKey) {
      return;
    }
    var currentIndex = session.keys.indexOf(currentKey);
    if (currentIndex === -1) {
      return;
    }

    if (session.index !== currentIndex) {
      session.index = currentIndex;
      writeSession(session);
    }

    var contentRoot =
      document.querySelector(".md-content__inner") || document.querySelector("article");
    if (!contentRoot) {
      return;
    }
    var questionHeading = contentRoot.querySelector("h2");
    if (!questionHeading || !questionHeading.parentNode) {
      return;
    }

    var oldBar = document.getElementById("ap1-card-trainer-bar");
    if (oldBar && oldBar.parentNode) {
      oldBar.parentNode.removeChild(oldBar);
    }
    var oldPlaceholder = document.getElementById("ap1-answer-placeholder");
    if (oldPlaceholder && oldPlaceholder.parentNode) {
      oldPlaceholder.parentNode.removeChild(oldPlaceholder);
    }

    var tabbedSets = Array.prototype.slice.call(
      contentRoot.querySelectorAll(".tabbed-set")
    );
    var answerVisible = !session.hideAnswer;
    var topic = currentKey.split("/")[0];

    var bar = document.createElement("div");
    bar.id = "ap1-card-trainer-bar";
    bar.className = "ap1-card-bar";

    var mainGroup = document.createElement("div");
    mainGroup.className = "ap1-card-bar__main";

    var prevBtn = document.createElement("button");
    prevBtn.type = "button";
    prevBtn.className = "ap1-btn";
    prevBtn.textContent = "\u2190 Предыдущая";
    prevBtn.disabled = currentIndex === 0;

    var statusSpan = document.createElement("span");
    statusSpan.className = "ap1-card-bar__status";
    statusSpan.textContent =
      (currentIndex + 1) + " / " + session.keys.length + " \u00b7 " + topic;

    var toggleBtn = document.createElement("button");
    toggleBtn.type = "button";
    toggleBtn.className = "ap1-btn ap1-btn--primary";

    var nextBtn = document.createElement("button");
    nextBtn.type = "button";
    nextBtn.className = "ap1-btn";
    nextBtn.textContent = "Следующая \u2192";
    nextBtn.disabled = currentIndex >= session.keys.length - 1;

    mainGroup.appendChild(prevBtn);
    mainGroup.appendChild(statusSpan);
    if (tabbedSets.length > 0) {
      mainGroup.appendChild(toggleBtn);
    }
    mainGroup.appendChild(nextBtn);

    var sideGroup = document.createElement("div");
    sideGroup.className = "ap1-card-bar__side";

    var hubLink = document.createElement("a");
    hubLink.className = "ap1-btn";
    hubLink.href = session.hubUrl;
    hubLink.textContent = "К фильтру";

    var closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.className = "ap1-btn ap1-btn--danger";
    closeBtn.textContent = "\u2715";
    closeBtn.title = "Завершить тренировку (Esc)";
    closeBtn.setAttribute("aria-label", "Завершить тренировку");

    sideGroup.appendChild(hubLink);
    sideGroup.appendChild(closeBtn);

    bar.appendChild(mainGroup);
    bar.appendChild(sideGroup);
    questionHeading.parentNode.insertBefore(bar, questionHeading);

    var placeholder = null;
    if (tabbedSets.length > 0 && tabbedSets[0].parentNode) {
      placeholder = document.createElement("div");
      placeholder.id = "ap1-answer-placeholder";
      placeholder.className = "ap1-answer-placeholder";
      placeholder.textContent =
        "Ответ скрыт \u2014 нажмите \u00abПоказать ответ\u00bb или клавишу Space";
      tabbedSets[0].parentNode.insertBefore(placeholder, tabbedSets[0]);
    }

    function applyAnswerVisibility() {
      tabbedSets.forEach(function (el) {
        if (answerVisible) {
          el.classList.remove("ap1-hidden");
        } else {
          el.classList.add("ap1-hidden");
        }
      });
      if (placeholder) {
        if (answerVisible) {
          placeholder.classList.add("ap1-hidden");
        } else {
          placeholder.classList.remove("ap1-hidden");
        }
      }
      toggleBtn.textContent = answerVisible
        ? "Скрыть ответ (Space)"
        : "Показать ответ (Space)";
      if (answerVisible) {
        typesetMathIfPresent();
      }
    }

    function toggleAnswer() {
      if (tabbedSets.length === 0) {
        return;
      }
      answerVisible = !answerVisible;
      applyAnswerVisibility();
    }

    function goAdjacent(delta) {
      var targetIdx = currentIndex + delta;
      if (targetIdx < 0 || targetIdx >= session.keys.length) {
        return;
      }
      session.index = targetIdx;
      writeSession(session);
      window.location.href = buildCardUrl(
        session.siteRoot,
        session.hubUrl,
        session.keys[targetIdx]
      );
    }

    function exitSession() {
      clearSession();
      detachKeydownHandler();
      tabbedSets.forEach(function (el) {
        el.classList.remove("ap1-hidden");
      });
      if (placeholder && placeholder.parentNode) {
        placeholder.parentNode.removeChild(placeholder);
      }
      if (bar.parentNode) {
        bar.parentNode.removeChild(bar);
      }
      typesetMathIfPresent();
    }

    prevBtn.addEventListener("click", function () {
      goAdjacent(-1);
    });
    nextBtn.addEventListener("click", function () {
      goAdjacent(1);
    });
    toggleBtn.addEventListener("click", toggleAnswer);
    if (placeholder) {
      placeholder.addEventListener("click", function () {
        if (!answerVisible) {
          toggleAnswer();
        }
      });
    }
    closeBtn.addEventListener("click", exitSession);

    applyAnswerVisibility();

    activeKeydownHandler = function (event) {
      if (event.ctrlKey || event.altKey || event.metaKey) {
        return;
      }
      if (isInteractiveFocus(event)) {
        return;
      }
      if (event.code === "Space" || event.key === " ") {
        event.preventDefault();
        toggleAnswer();
      } else if (event.key === "ArrowLeft") {
        if (currentIndex > 0) {
          event.preventDefault();
          goAdjacent(-1);
        }
      } else if (event.key === "ArrowRight") {
        if (currentIndex < session.keys.length - 1) {
          event.preventDefault();
          goAdjacent(1);
        }
      } else if (event.key === "Escape") {
        event.preventDefault();
        exitSession();
      }
    };
    document.addEventListener("keydown", activeKeydownHandler);
  }

  function bootstrapTrainer() {
    detachKeydownHandler();
    ensureStyles();
    var hubRoot = document.getElementById("ap1-trainer-root");
    if (hubRoot) {
      mountTrainerHub(hubRoot);
      return;
    }
    mountCardTrainer();
  }

  if (
    window.document$ &&
    typeof window.document$.subscribe === "function"
  ) {
    window.document$.subscribe(bootstrapTrainer);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bootstrapTrainer);
  } else {
    bootstrapTrainer();
  }
})();

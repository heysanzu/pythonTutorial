const REPO = "heysanzu/pythonTutorial";
const SOURCES = ["../", `https://raw.githubusercontent.com/${REPO}/main/`];
const GITHUB_TREE = `https://github.com/${REPO}/blob/main/`;

const els = {
  content: document.getElementById("content"),
  nav: document.getElementById("nav"),
  search: document.getElementById("search"),
  menuBtn: document.getElementById("menuBtn"),
  themeBtn: document.getElementById("themeBtn"),
  scrim: document.getElementById("scrim")
};

const state = { sections: [], flat: [], cache: new Map() };

function initIcons() {
  els.menuBtn.innerHTML = ICONS.menu;
  document.getElementById("githubLink").innerHTML = ICONS.github;
  document.getElementById("ideNavLink").innerHTML = ICONS.terminal;
  document.getElementById("installBtn").innerHTML = ICONS.download;
  document.getElementById("cheatSideLink").innerHTML = `${ICONS.cheat}<span>Cheats</span>`;
  document.querySelectorAll("[data-nav-icon]").forEach((el) => (el.innerHTML = ICONS[el.dataset.navIcon]));
  document.getElementById("ideSideLink").innerHTML = `${ICONS.terminal}<span>IDE</span>`;
  document.getElementById("newsSideLink").innerHTML = `${ICONS.news}<span>News</span>`;
  document.getElementById("searchIcon").innerHTML = ICONS.search;
  applyTheme(localStorage.getItem("theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));
}

function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  els.themeBtn.innerHTML = theme === "dark" ? ICONS.sun : ICONS.moon;
  const themeColor = document.getElementById("themeColor");
  if (themeColor) themeColor.content = theme === "dark" ? "#0b0b0b" : "#ffffff";
  els.themeBtn.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
  try {
    localStorage.setItem("theme", theme);
  } catch (error) {
    /* storage can be blocked; the theme still applies for this visit */
  }
}

function setMenu(open) {
  document.body.classList.toggle("menu-open", open);
  const library = document.querySelector('[data-nav="library"]');
  if (library) library.setAttribute("aria-expanded", String(open));
  els.menuBtn.setAttribute("aria-expanded", String(open));
  els.menuBtn.innerHTML = open ? ICONS.close : ICONS.menu;
  els.menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
}

async function loadText(path) {
  if (state.cache.has(path)) return state.cache.get(path);
  for (const base of SOURCES) {
    try {
      const res = await fetch(base + path);
      if (res.ok) {
        const text = await res.text();
        state.cache.set(path, text);
        return text;
      }
    } catch (error) {
      /* try the next source */
    }
  }
  throw new Error(`Could not load ${path}`);
}

const SECTION_ICONS = {
  basics: "book", "data-structures": "layers", functions: "code", oop: "cube", intermediate: "sliders",
  advanced: "rocket", "data-science": "chart", "machine-learning": "network", projects: "folder",
  algorithms: "branch", "interview-questions": "chat", "viva-questions": "chat", flowcharts: "diagram",
  design: "pen", "cheat-sheets": "cheat"
};

function sectionIcon(id) {
  const key = id.slice(3);
  return ICONS[SECTION_ICONS[key] || (key.startsWith("practice") ? "code" : "folder")];
}

function buildNav(filter = "") {
  const query = filter.trim().toLowerCase();
  const current = location.hash.replace("#/", "").split("/").slice(0, 2).join("/");
  let html = "";

  for (const section of state.sections) {
    const topics = section.topics.filter((t) => !query || t.title.toLowerCase().includes(query));
    if (!topics.length) continue;

    const open = query || current.startsWith(section.id) || (!current && section === state.sections[0]);
    const items = topics
      .map((t) => {
        const id = `${section.id}/${t.id}`;
        return `<li><a href="#/${id}" class="${id === current ? "active" : ""}">${t.title}</a></li>`;
      })
      .join("");

    html += `
      <div class="nav-section ${open ? "open" : ""} ${current.startsWith(section.id) ? "current" : ""}">
        <button type="button" title="${section.title}" aria-expanded="${Boolean(open)}"><span class="sec-icon">${sectionIcon(section.id)}</span><span>${section.title}</span>${ICONS.chevron}</button>
        <ul>${items}</ul>
      </div>`;
  }

  els.nav.innerHTML = html || '<p class="nav-empty">No topic matches that search.</p>';
}

function renderHome() {
  const topicCount = state.flat.length;
  const first = state.flat[0];

  const cards = state.sections
    .map((section, i) => {
      const files = section.topics
        .slice(0, 3)
        .map((t) => `<li>${ICONS.file}<span>${t.title}</span></li>`)
        .join("");
      const more = section.topics.length > 3 ? `<li><span>and ${section.topics.length - 3} more</span></li>` : "";

      return `
      <a class="card" href="#/${section.id}/${section.topics[0].id}">
        <span class="f-back" aria-hidden="true"></span>
        <span class="f-paper one" aria-hidden="true"></span>
        <span class="f-paper two" aria-hidden="true"></span>
        <span class="f-paper three" aria-hidden="true"></span>
        <div class="f-front">
          <span class="card-tab">Part ${String(i + 1).padStart(2, "0")}</span>
          <h3>${section.title}</h3>
          <ul class="card-files">${files}${more}</ul>
          <div class="card-foot"><span>${section.topics.length} topics</span>${ICONS.right}</div>
        </div>
      </a>`;
    })
    .join("");

  els.content.innerHTML = `
    <section class="hero">
      <h1>Learn Python, <span>zero to hero</span></h1>
      <p>Start with your first print statement and finish with machine learning. Every topic is one folder with a short explanation and code you can run yourself.</p>
      <div class="stats">
        <span class="stat">${topicCount} topics</span>
        <span class="stat">${state.sections.length} parts</span>
        <span class="stat">Online Python IDE</span>
        <span class="stat">Step by step visualizer</span>
        <span class="stat">Free and open source</span>
      </div>
      <a class="btn" href="#/${first.path}">${ICONS.play}<span>Start learning</span></a>
      <a class="btn ghost" href="#/ide">${ICONS.terminal}<span>Open IDE</span></a>
      <a class="btn ghost" href="https://github.com/${REPO}" target="_blank" rel="noopener">${ICONS.github}<span>View on GitHub</span></a>
    </section>
    <section class="cards">${cards}</section>`;
  document.title = "Python Tutorial: Zero to Hero | Basics to Machine Learning, Online Python IDE";
}

function codeBox(topic, file, text) {
  const chips =
    topic.files.length > 1
      ? topic.files
          .map((f) => `<button type="button" class="chip" data-file="${f}" aria-pressed="${f === file}">${f}</button>`)
          .join("")
      : `<span class="name">${file}</span>`;

  return `
    <div class="codebox">
      <div class="codebar">
        ${topic.files.length > 1 ? `<span class="name">${topic.path.split("/").pop()}/</span>` : ""}
        ${chips}
        <a class="bar-btn" href="${GITHUB_TREE}${topic.path}/${file}" target="_blank" rel="noopener">${ICONS.external}<span>GitHub</span></a>
        <button type="button" class="bar-btn" data-ide>${ICONS.play}<span>Try in IDE</span></button>
        <button type="button" class="bar-btn" data-download>${ICONS.download}<span>Download</span></button>
        <button type="button" class="bar-btn" data-image>${ICONS.image}<span>Image</span></button>
        <button type="button" class="bar-btn" data-copy>${ICONS.copy}<span>Copy</span></button>
      </div>
      <pre class="code">${highlightPython(text.replace(/\n$/, ""))}</pre>
    </div>`;
}

async function renderTopic(sectionId, topicId, tab) {
  const index = state.flat.findIndex((t) => t.path === `${sectionId}/${topicId}`);
  if (index < 0) return renderMissing();

  const topic = state.flat[index];
  const prev = state.flat[index - 1];
  const next = state.flat[index + 1];
  const hasCode = topic.files.length > 0;
  const run = topic.files[0] || "main.py";
  if (!hasCode) tab = "learn";

  const tabs = hasCode
    ? `<div class="tabs" role="tablist">
      <button class="tab" role="tab" data-tab="learn" aria-selected="${tab === "learn"}">${ICONS.book}<span>Tutorial</span></button>
      <button class="tab" role="tab" data-tab="code" aria-selected="${tab === "code"}">${ICONS.code}<span>Code</span></button>
      <button class="tab" role="tab" data-tab="visualize" aria-selected="${tab === "visualize"}">${ICONS.eye}<span>Visualize</span></button>
    </div>`
    : '<div class="tabs-gap"></div>';

  els.content.innerHTML = `
    <div class="crumbs"><a href="#/">Home</a> / ${topic.sectionTitle}</div>
    ${tabs}
    <div id="panel"><p>Loading...</p></div>
    <nav class="pager" aria-label="Previous and next topic">
      ${prev ? `<a class="prev" href="#/${prev.path}"><small>${ICONS.left}Previous</small><span>${prev.title}</span></a>` : '<span class="gap"></span>'}
      ${next ? `<a class="next" href="#/${next.path}"><small>Next${ICONS.right}</small><span>${next.title}</span></a>` : '<span class="gap"></span>'}
    </nav>`;
  document.title = `${topic.title} | Python Tutorial`;

  const panel = document.getElementById("panel");
  try {
    if (tab === "learn") {
      const md = await loadText(`${topic.path}/README.md`);
      const runLine = hasCode
        ? `<p class="runline">${ICONS.terminal}<span>cd ${topic.path} &amp;&amp; python ${run}</span></p>`
        : "";
      panel.innerHTML = `<article class="prose">${renderMarkdown(md)}${runLine}</article>`;
      renderDiagrams(panel);
    } else if (tab === "visualize") {
      const file = topic.activeFile && topic.files.includes(topic.activeFile) ? topic.activeFile : run;
      const text = await loadText(`${topic.path}/${file}`);
      mountVisualizer(panel, {
        code: text,
        name: file.split("/").pop(),
        onEdit: (seed) => {
          state.ideSeed = seed;
          location.hash = "#/ide";
        }
      });
    } else {
      const file = topic.activeFile && topic.files.includes(topic.activeFile) ? topic.activeFile : run;
      const text = await loadText(`${topic.path}/${file}`);
      panel.innerHTML = `<div class="prose" style="max-width:980px">${codeBox(topic, file, text)}
        <p class="runline">${ICONS.terminal}<span>cd ${topic.path} &amp;&amp; python ${run}</span></p></div>`;
      bindCodeBox(topic, text);
    }
  } catch (error) {
    panel.innerHTML = `<div class="notice">This lesson could not be loaded. Check your connection and refresh the page.</div>`;
  }
}

function bindCodeBox(topic, text) {
  const panel = document.getElementById("panel");

  panel.querySelectorAll(".chip").forEach((chip) =>
    chip.addEventListener("click", () => {
      topic.activeFile = chip.dataset.file;
      route();
    })
  );

  panel.querySelector("[data-ide]").addEventListener("click", () => {
    const file = topic.activeFile || topic.files[0];
    state.ideSeed = { code: text, name: file.split("/").pop() };
    location.hash = "#/ide";
  });

  const slug = topic.id.replace(/^\d+-/, "");
  const activeFile = topic.activeFile || topic.files[0];
  const baseName = activeFile.split("/").pop();
  const downloadName = baseName === "main.py" ? `${slug}.py` : baseName;

  panel.querySelector("[data-download]").addEventListener("click", () => downloadPython(text, downloadName));
  panel.querySelector("[data-image]").addEventListener("click", () => downloadImage(text, downloadName));

  const copyBtn = panel.querySelector("[data-copy]");
  copyBtn.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(text);
      copyBtn.innerHTML = `${ICONS.check}<span>Copied</span>`;
    } catch (error) {
      copyBtn.innerHTML = `<span>Press Ctrl+C</span>`;
    }
    setTimeout(() => (copyBtn.innerHTML = `${ICONS.copy}<span>Copy</span>`), 1600);
  });
}

function renderMissing() {
  els.content.innerHTML = `<div class="notice"><h2>Page not found</h2><p>That topic does not exist. <a href="#/">Go back home</a>.</p></div>`;
}

const TITLES = {
  news: "Python and Machine Learning News | Python Tutorial",
  ide: "Online Python IDE: Run Python in Your Browser | Python Tutorial",
  visualize: "Visualize Python Code Step by Step | Python Tutorial",
  cheats: "Python Cheat Sheets | Python Tutorial"
};

function visualizeSeed() {
  const seed = window.vizSeed;
  if (seed) return { ...seed, standalone: true };
  return { code: storeGet(IDE_STORE) || IDE_DEFAULT, name: "main.py", standalone: true };
}

function markNavigation(sectionId, topicId) {
  const key = !sectionId
    ? "home"
    : ["ide", "visualize"].includes(sectionId)
      ? "ide"
      : ["cheats", "16-cheat-sheets"].includes(sectionId)
        ? "cheats"
        : sectionId === "news" || !topicId
          ? "other"
          : "library";

  const menuOpen = document.body.classList.contains("menu-open");
  document.querySelectorAll("[data-nav]").forEach((el) => {
    const active = menuOpen ? el.dataset.nav === "library" : el.dataset.nav === key;
    el.classList.toggle("active", active);
    if (active) el.setAttribute("aria-current", "page");
    else el.removeAttribute("aria-current");
  });
}

function route() {
  const [sectionId, topicId, tab] = location.hash.replace(/^#\/?/, "").split("/");
  document.getElementById("ideSideLink").classList.toggle("active", sectionId === "ide");
  document.getElementById("newsSideLink").classList.toggle("active", sectionId === "news");
  document.getElementById("cheatSideLink").classList.toggle("active", sectionId === "cheats");

  if (sectionId === "news") {
    mountNews(els.content);
  } else if (sectionId === "ide") {
    mountIde(els.content, state.ideSeed);
    state.ideSeed = null;
  } else if (sectionId === "visualize") {
    mountVisualizer(els.content, {
      ...visualizeSeed(),
      onEdit: (seed) => {
        state.ideSeed = seed;
        location.hash = "#/ide";
      }
    });
  } else if (sectionId === "cheats") {
    mountCheats(els.content, state.sections, loadText);
  } else if (sectionId && topicId) {
    renderTopic(sectionId, topicId, ["code", "visualize"].includes(tab) ? tab : "learn");
  } else {
    renderHome();
  }

  if (TITLES[sectionId]) document.title = TITLES[sectionId];

  buildNav(els.search.value);
  setMenu(false);
  markNavigation(sectionId, topicId);
  if (document.activeElement && document.getElementById("sidebar").contains(document.activeElement)) document.activeElement.blur();
  window.scrollTo(0, 0);
}

function initPin() {
  const sidebar = document.getElementById("sidebar");
  const button = document.getElementById("pinBtn");
  button.innerHTML = ICONS.pin;

  const apply = (pinned) => {
    sidebar.classList.toggle("pinned", pinned);
    button.setAttribute("aria-pressed", String(pinned));
    button.setAttribute("aria-label", pinned ? "Let the sidebar minimise" : "Keep the sidebar open");
    storeSet("sidebar-pinned", pinned ? "1" : "0");
  };

  apply(storeGet("sidebar-pinned") === "1");
  button.addEventListener("click", () => apply(!sidebar.classList.contains("pinned")));
}

function bindEvents() {
  window.addEventListener("hashchange", route);
  els.search.addEventListener("input", () => buildNav(els.search.value));
  els.menuBtn.addEventListener("click", () => setMenu(!document.body.classList.contains("menu-open")));
  els.scrim.addEventListener("click", () => setMenu(false));
  els.themeBtn.addEventListener("click", () => {
    applyTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark");
    if (document.querySelector(".diagram")) route();
  });
  document.addEventListener("keydown", (e) => e.key === "Escape" && setMenu(false));

  document.querySelector('[data-nav="library"]').addEventListener("click", () => {
    const open = !document.body.classList.contains("menu-open");
    setMenu(open);
    const [sectionId, topicId] = location.hash.replace(/^#\/?/, "").split("/");
    markNavigation(sectionId, topicId);
  });

  els.nav.addEventListener("click", (e) => {
    const toggle = e.target.closest(".nav-section > button");
    if (!toggle) return;
    const section = toggle.parentElement;
    section.classList.toggle("open");
    toggle.setAttribute("aria-expanded", section.classList.contains("open"));
  });

  els.content.addEventListener("click", (e) => {
    const tab = e.target.closest(".tab");
    if (!tab) return;
    const base = location.hash.replace(/^#\/?/, "").split("/").slice(0, 2).join("/");
    location.hash = tab.dataset.tab === "learn" ? `#/${base}` : `#/${base}/${tab.dataset.tab}`;
  });
}

async function init() {
  initIcons();
  initPin();
  bindEvents();

  try {
    const res = await fetch("lessons.json");
    state.sections = await res.json();
  } catch (error) {
    els.content.innerHTML = '<div class="notice">Could not load the lesson list.</div>';
    return;
  }

  for (const section of state.sections) {
    for (const topic of section.topics) {
      topic.path = `${section.id}/${topic.id}`;
      topic.sectionTitle = section.title;
      state.flat.push(topic);
    }
  }

  route();
}

init();

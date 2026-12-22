const CHEAT_SECTION = "16-cheat-sheets";

function cheatDescription(markdown) {
  const line = markdown
    .split("\n")
    .slice(1)
    .find((l) => l.trim() && !/^(#|\||```|- |\d+\.)/.test(l.trim()));
  return line ? line.trim() : "";
}

function cheatMatches(markdown, words) {
  const found = [];
  let heading = "";
  let inCode = false;

  for (const raw of markdown.split("\n")) {
    const line = raw.trim();
    if (line.startsWith("```")) {
      inCode = !inCode;
      continue;
    }
    if (line.startsWith("#")) heading = line.replace(/^#+\s*/, "");
    if (!line || /^\|[\s:|-]+\|$/.test(line) || line.startsWith("#")) continue;

    const text = line.toLowerCase();
    if (words.every((w) => text.includes(w) || heading.toLowerCase().includes(w))) {
      found.push({ heading, text: inCode ? "`" + line + "`" : line });
    }
  }
  return found;
}

function cheatLine(text) {
  const cells = text.startsWith("|") ? text.replace(/^\||\|$/g, "").split("|").map((c) => c.trim()) : [text];
  return renderInline(cells.join("  \u2014  "));
}

async function mountCheats(root, sections, loadText) {
  const section = sections.find((s) => s.id === CHEAT_SECTION);
  if (!section) {
    root.innerHTML = '<div class="notice">Cheat sheets are not available yet.</div>';
    return;
  }

  root.innerHTML = `
    <section class="cheats">
      <h1>Cheat sheets</h1>
      <p class="ide-note">Quick answers for everyday Python. Open a sheet, or search every sheet at once.</p>
      <label class="search cheat-search">
        <span id="cheatIcon"></span>
        <input type="search" id="cheatSearch" placeholder="Search: sort, slice, groupby, regex..." autocomplete="off">
      </label>
      <div id="cheatResults"></div>
      <div class="cheat-grid" id="cheatGrid"></div>
    </section>`;

  root.querySelector("#cheatIcon").innerHTML = ICONS.search;
  const grid = root.querySelector("#cheatGrid");
  const results = root.querySelector("#cheatResults");
  const input = root.querySelector("#cheatSearch");
  const link = (topic) => `#/${section.id}/${topic.id}`;

  grid.innerHTML = section.topics
    .map((t) => `<a class="sheet" href="${link(t)}" data-id="${t.id}">${ICONS.cheat}<h3>${escapeHtml(t.title.replace(/ Cheat Sheet$/, ""))}</h3><p></p></a>`)
    .join("");

  const texts = {};
  const loaded = Promise.all(
    section.topics.map((t) =>
      loadText(`${section.id}/${t.id}/README.md`)
        .then((md) => {
          texts[t.id] = md;
          const card = grid.querySelector(`[data-id="${t.id}"] p`);
          if (card) card.textContent = cheatDescription(md);
        })
        .catch(() => {})
    )
  );

  async function search() {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    if (!words.length) {
      results.innerHTML = "";
      grid.hidden = false;
      return;
    }

    grid.hidden = true;
    results.innerHTML = "<p>Searching...</p>";
    await loaded;

    let total = 0;
    const html = section.topics
      .map((t) => {
        const hits = cheatMatches(texts[t.id] || "", words).slice(0, 6);
        total += hits.length;
        if (!hits.length) return "";
        const rows = hits.map((h) => `<li><small>${escapeHtml(h.heading)}</small>${cheatLine(h.text)}</li>`).join("");
        return `<a class="result-group" href="${link(t)}"><h3>${escapeHtml(t.title)}</h3><ul>${rows}</ul></a>`;
      })
      .join("");

    results.innerHTML = total ? html : `<div class="notice">Nothing found for "${escapeHtml(input.value)}". Try a shorter word.</div>`;
  }

  let timer = null;
  input.addEventListener("input", () => {
    clearTimeout(timer);
    timer = setTimeout(search, 160);
  });
}

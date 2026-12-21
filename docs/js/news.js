function timeAgo(iso) {
  const seconds = (Date.now() - new Date(iso).getTime()) / 1000;
  if (!Number.isFinite(seconds)) return "";
  const units = [["day", 86400], ["hour", 3600], ["minute", 60]];
  for (const [name, size] of units) {
    if (seconds >= size) {
      const n = Math.floor(seconds / size);
      return `${n} ${name}${n > 1 ? "s" : ""} ago`;
    }
  }
  return "just now";
}

async function mountNews(root) {
  root.innerHTML = `
    <section class="news">
      <h1>News</h1>
      <p class="ide-note">Headlines from Python and machine learning sites, refreshed automatically every few hours. Each card links to the original article.</p>
      <div class="news-filters" id="newsFilters"></div>
      <div id="newsList"><p>Loading...</p></div>
    </section>`;

  const list = root.querySelector("#newsList");
  const filters = root.querySelector("#newsFilters");
  let data;

  try {
    const res = await fetch("news.json", { cache: "no-cache" });
    data = await res.json();
  } catch (error) {
    list.innerHTML = '<div class="notice">News could not be loaded right now.</div>';
    return;
  }

  if (!data.items || !data.items.length) {
    list.innerHTML = '<div class="notice">No news yet. The first update runs automatically soon.</div>';
    return;
  }

  const sources = [...new Set(data.items.map((item) => item.source))].sort();
  let active = "All";

  function draw() {
    filters.innerHTML = ["All", ...sources]
      .map((name) => `<button type="button" class="chip" aria-pressed="${name === active}" data-source="${name}">${name}</button>`)
      .join("");

    const items = data.items.filter((item) => active === "All" || item.source === active);
    list.innerHTML = items
      .map((item) => {
        const summary = item.summary ? `<p>${escapeHtml(item.summary)}</p>` : "";
        return `
          <a class="news-card" href="${escapeHtml(item.link)}" target="_blank" rel="noopener">
            <div class="news-meta"><span>${escapeHtml(item.source)}</span><span>${timeAgo(item.date)}</span></div>
            <h3>${escapeHtml(item.title)}</h3>
            ${summary}
          </a>`;
      })
      .join("");
  }

  filters.addEventListener("click", (e) => {
    const button = e.target.closest("[data-source]");
    if (!button) return;
    active = button.dataset.source;
    draw();
  });

  draw();
  if (data.updated) {
    list.insertAdjacentHTML("afterend", `<p class="news-updated">Last updated ${timeAgo(data.updated)}</p>`);
  }
}

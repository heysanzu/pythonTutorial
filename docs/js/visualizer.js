const VIZ_POINTERS = /^(i|j|k|l|r|lo|hi|low|high|mid|left|right|start|end|pivot|p|q|idx|index|pos|cur|curr|current|gap)$/i;
const VIZ_SORT_HINT = /sort|swap|bubble|insertion|selection|merge|quick|reverse/i;

let vizTimer = null;

function vizSame(a, b) {
  return JSON.stringify(a) === JSON.stringify(b);
}

function vizShort(d) {
  if (d.t === "str") return `"${d.v}"`;
  if (d.t === "dict") {
    if (!d.items) return d.r;
    return "{" + d.items.map(([k, v]) => `${vizShort(k)}: ${vizShort(v)}`).join(", ") + (d.more ? ", ..." : "") + "}";
  }
  if (d.items) {
    const [open, close] = d.t === "list" ? ["[", "]"] : d.t === "tuple" ? ["(", ")"] : ["{", "}"];
    if (!d.items.length && (d.t === "set" || d.t === "frozenset")) return "set()";
    return open + d.items.map(vizShort).join(", ") + (d.more ? ", ..." : "") + close;
  }
  return d.r;
}

function vizIsNumeric(d) {
  return d.items && d.items.length >= 2 && d.items.every((x) => typeof x.v === "number" && x.t !== "str");
}

function vizCharCells(d, p) {
  const previous = p && p.t === "str" ? p.v : null;
  const cells = [...d.v]
    .map((ch, i) => {
      const changed = previous !== null && previous[i] !== ch;
      return `<span class="cell${changed ? " changed" : ""}"><b>${escapeHtml(ch === " " ? "\u00b7" : ch)}</b><i>${i}</i></span>`;
    })
    .join("");
  return `<div class="cells str">${cells}</div>`;
}

function vizBars(d, p, pointers) {
  const values = d.items.map((x) => x.v);
  const previous = p && p.items ? p.items.map((x) => x.v) : [];
  const max = Math.max(...values.map(Math.abs), 1);
  const height = (v) => Math.max(6, Math.round((Math.abs(v) / max) * 110));

  const bars = values
    .map((v, i) => {
      const changed = previous.length && previous[i] !== v;
      const from = previous[i] === undefined ? height(v) : height(previous[i]);
      const marker = pointers && pointers[i] ? `<em class="ptr">${escapeHtml(pointers[i].join(" "))}</em>` : "";
      return `<span class="bar${changed ? " changed" : ""}" style="--from:${from}px;--to:${height(v)}px"><u>${v}</u><i>${i}</i>${marker}</span>`;
    })
    .join("");
  return `<div class="bars">${bars}</div>`;
}

function vizList(d, p, pointers) {
  const previous = p && p.items ? p.items : [];
  const indexed = d.t === "list" || d.t === "tuple";
  const cells = d.items
    .map((item, i) => {
      const old = previous[i];
      const changed = p && (!old || !vizSame(item, old));
      const label = item.items ? vizShort(item) : item.t === "str" ? `"${item.v}"` : item.r;
      const marker = pointers && pointers[i] ? `<em class="ptr">${escapeHtml(pointers[i].join(" "))}</em>` : "";
      return `<span class="cell${changed ? " changed" : ""}${p && !old ? " new" : ""}"><b>${escapeHtml(label)}</b><i>${indexed ? i : ""}</i>${marker}</span>`;
    })
    .join("");
  const more = d.more ? `<span class="cell more"><b>+${d.more}</b></span>` : "";
  return `<div class="cells ${d.t}">${cells}${more}</div>`;
}

function vizDict(d, p) {
  if (!d.items) return `<span class="v scalar">${escapeHtml(d.r)}</span>`;
  const old = new Map();
  if (p && p.items) p.items.forEach(([k, v]) => old.set(vizShort(k), vizShort(v)));

  const rows = d.items
    .map(([k, v]) => {
      const key = vizShort(k);
      const value = vizShort(v);
      const changed = p && (!old.has(key) || old.get(key) !== value);
      return `<div class="pair${changed ? " changed" : ""}"><span class="key">${escapeHtml(key)}</span><span class="arrow">${"\u2192"}</span><span class="val">${escapeHtml(value)}</span></div>`;
    })
    .join("");
  return `<div class="dict">${rows}${d.more ? `<div class="pair more">+${d.more} more</div>` : ""}</div>`;
}

function vizValue(d, p, options) {
  if (d.t === "str") {
    if (d.n <= 24) return vizCharCells(d, p);
    const changed = !p || !vizSame(d, p);
    return `<span class="v scalar${changed && p ? " changed" : ""}">"${escapeHtml(d.v)}${d.n > 80 ? "..." : ""}"</span>`;
  }
  if (d.t === "dict") return vizDict(d, p);
  if (d.items) {
    if (options.bars && vizIsNumeric(d)) return vizBars(d, p, options.pointers);
    return vizList(d, p, options.pointers);
  }
  const changed = p && !vizSame(d, p);
  return `<span class="v scalar ${d.t}${changed ? " changed" : ""}">${escapeHtml(d.r)}</span>`;
}

function vizPointers(frame, skip) {
  const map = {};
  for (const [name, d] of Object.entries(frame.vars)) {
    if (name === skip || !VIZ_POINTERS.test(name) || typeof d.v !== "number" || d.t !== "int") continue;
    (map[d.v] = map[d.v] || []).push(name);
  }
  return map;
}

function vizFrame(frame, previous, entering, bars) {
  const rows = Object.entries(frame.vars)
    .map(([name, d]) => {
      const p = previous ? previous.vars[name] : undefined;
      const pointers = d.items && d.t !== "dict" ? vizPointers(frame, name) : null;
      return `<div class="var${previous && !p ? " new" : ""}"><div class="var-name">${escapeHtml(name)}</div><div class="var-value">${vizValue(d, p, { bars, pointers })}</div></div>`;
    })
    .join("");

  const title = frame.fn === "<module>" ? "Global variables" : `${escapeHtml(frame.fn)}()`;
  return `<div class="frame${entering ? " entering" : ""}"><div class="frame-title">${title}</div>${rows || '<div class="var-empty">No variables yet</div>'}</div>`;
}

function vizChanges(step, previous) {
  if (!previous) return [];
  const list = [];
  const now = step.frames, before = previous.frames;

  if (now.length > before.length) list.push(`Entered ${now[now.length - 1].fn}()`);
  if (now.length < before.length) {
    const top = now[now.length - 1];
    list.push(`Back in ${top.fn === "<module>" ? "the main program" : top.fn + "()"}`);
  }

  now.forEach((frame, i) => {
    const old = before[i] && before[i].fn === frame.fn ? before[i] : null;
    for (const [name, d] of Object.entries(frame.vars)) {
      const p = old ? old.vars[name] : undefined;
      if (p && vizSame(p, d)) continue;
      list.push(`${name}: ${p ? vizShort(p) + " \u2192 " : ""}${vizShort(d)}`);
    }
  });
  return list.slice(0, 7);
}

function mountVisualizer(root, options) {
  const { code, name = "main.py", stdin = "", standalone = false, onEdit } = options;
  const sourceLines = code.replace(/\s+$/, "").split("\n");
  const lineHtml = highlightLines(code.replace(/\s+$/, ""));

  clearInterval(vizTimer);

  root.innerHTML = `
    <section class="viz">
      ${standalone ? "<h1>Visualize</h1>" : ""}
      <p class="ide-note">Watch the program run one step at a time. The arrow marks the line that runs next, and the right side shows how every variable changes.</p>

      <div class="viz-toolbar" role="group" aria-label="Playback controls">
        <button type="button" class="bar-btn" data-act="restart" aria-label="Back to start">${ICONS.restart}</button>
        <button type="button" class="bar-btn" data-act="prev" aria-label="Previous step">${ICONS.left}</button>
        <button type="button" class="bar-btn primary" data-act="play">${ICONS.play}<span>Play</span></button>
        <button type="button" class="bar-btn" data-act="next" aria-label="Next step">${ICONS.right}</button>
        <input type="range" class="viz-slider" min="0" max="0" value="0" aria-label="Step">
        <label class="viz-speed">Speed
          <select>
            <option value="1400">0.5x</option>
            <option value="700" selected>1x</option>
            <option value="350">2x</option>
            <option value="150">4x</option>
          </select>
        </label>
        <label class="viz-check"><input type="checkbox" data-bars> Bars</label>
        <span class="viz-count">Loading...</span>
      </div>

      <div class="viz-grid">
        <div class="viz-code" aria-label="Program">
          ${lineHtml.map((html, i) => `<div class="vline" data-line="${i + 1}"><span class="no">${i + 1}</span><code>${html || " "}</code></div>`).join("")}
        </div>

        <div class="viz-state">
          <div class="viz-explain" aria-live="polite"></div>
          <div class="viz-frames"></div>
          <h2>Output</h2>
          <pre class="out viz-out"></pre>
        </div>
      </div>

      <details class="viz-input">
        <summary>Input for input() and actions</summary>
        <textarea class="stdin" rows="3" placeholder="One line per input() call" spellcheck="false"></textarea>
        <div class="viz-actions">
          <button type="button" class="bar-btn" data-act="again">${ICONS.restart}<span>Visualize again</span></button>
          ${onEdit ? `<button type="button" class="bar-btn" data-act="edit">${ICONS.terminal}<span>Edit in IDE</span></button>` : ""}
        </div>
      </details>
    </section>`;

  const q = (selector) => root.querySelector(selector);
  const slider = q(".viz-slider");
  const count = q(".viz-count");
  const playBtn = q('[data-act="play"]');
  const stdinBox = q(".stdin");
  const barsBox = q("[data-bars]");
  const codePane = q(".viz-code");
  stdinBox.value = stdin;
  barsBox.checked = VIZ_SORT_HINT.test(code);

  let result = null;
  let index = 0;
  let playing = false;

  function setPlaying(on) {
    playing = on;
    playBtn.innerHTML = on ? `${ICONS.pause}<span>Pause</span>` : `${ICONS.play}<span>Play</span>`;
    clearInterval(vizTimer);
    if (on) {
      vizTimer = setInterval(() => {
        if (!root.isConnected) return clearInterval(vizTimer);
        if (index >= result.steps.length - 1) return setPlaying(false);
        show(index + 1);
      }, Number(q("select").value));
    }
  }

  function show(i) {
    const steps = result.steps;
    index = Math.max(0, Math.min(i, steps.length - 1));
    const step = steps[index];
    const previous = steps[index - 1];
    const last = index === steps.length - 1;
    slider.value = index;
    count.textContent = `Step ${index + 1} of ${steps.length}`;

    root.querySelectorAll(".vline").forEach((el) => el.classList.remove("next", "done"));
    const next = codePane.querySelector(`[data-line="${step.line}"]`);
    if (next) next.classList.add("next");
    if (previous) {
      const done = codePane.querySelector(`[data-line="${previous.line}"]`);
      if (done && done !== next) done.classList.add("done");
    }
    if (next) {
      const top = next.offsetTop - codePane.clientHeight / 2 + next.clientHeight / 2;
      codePane.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
    }

    q(".viz-frames").innerHTML = step.frames
      .map((frame, k) => {
        const old = previous && previous.frames[k] && previous.frames[k].fn === frame.fn ? previous.frames[k] : null;
        const entering = previous ? k >= previous.frames.length : false;
        return vizFrame(frame, old, entering, barsBox.checked);
      })
      .join("");

    const text = (n) => (sourceLines[n - 1] || "").trim();
    const changes = vizChanges(step, previous);
    let message = "";
    if (previous && previous.ev !== "call") message += `<div class="ran"><span>Just ran</span> line ${previous.line}: <code>${escapeHtml(text(previous.line))}</code></div>`;
    if (changes.length) message += `<ul class="changes">${changes.map((c) => `<li>${escapeHtml(c)}</li>`).join("")}</ul>`;

    if (last && result.error) {
      message += `<div class="next-line err"><span>Error</span> ${escapeHtml(result.error.type)}: ${escapeHtml(result.error.msg)}</div>`;
    } else if (last) {
      message += `<div class="next-line"><span>Finished</span> The program ended.</div>`;
    } else if (step.ev === "call") {
      message += `<div class="next-line"><span>Next</span> call <code>${escapeHtml(step.frames[step.frames.length - 1].fn)}()</code></div>`;
    } else if (step.ev === "return") {
      message += `<div class="next-line"><span>Returning</span> <code>${escapeHtml(step.ret ? vizShort(step.ret) : "None")}</code> from ${escapeHtml(step.frames[step.frames.length - 1].fn)}()</div>`;
    } else {
      message += `<div class="next-line"><span>Next</span> line ${step.line}: <code>${escapeHtml(text(step.line))}</code></div>`;
    }
    q(".viz-explain").innerHTML = message;

    const full = last ? result.output : result.output.slice(0, step.out);
    const before = previous ? Math.min(previous.out, full.length) : 0;
    q(".viz-out").innerHTML = `${escapeHtml(full.slice(0, before))}<span class="fresh">${escapeHtml(full.slice(before))}</span>`;
  }

  function load() {
    setPlaying(false);
    count.textContent = "Loading Python...";
    q(".viz-explain").textContent = pythonRuntime.isLoaded() ? "Tracing the program..." : "Loading Python, the first time takes a few seconds...";
    q(".viz-frames").innerHTML = "";
    q(".viz-out").textContent = "";
    playBtn.disabled = true;

    const worker = pythonRuntime.get();
    const id = pythonRuntime.nextId();
    let payload = null;
    let failure = "";

    worker.onerror = () => {
      if (!slider.isConnected) return;
      q(".viz-explain").innerHTML = '<div class="next-line err">The Python runtime could not be loaded. Check your internet connection.</div>';
      count.textContent = "Failed";
      pythonRuntime.kill();
    };

    worker.onmessage = ({ data }) => {
      if (data.id !== id || !slider.isConnected) return;
      if (data.type === "status") q(".viz-explain").textContent = data.text;
      else if (data.type === "ready") q(".viz-explain").textContent = "Tracing the program...";
      else if (data.type === "trace") payload = JSON.parse(data.result);
      else if (data.type === "err") failure += data.text;
      else if (data.type === "done") {
        if (!payload) {
          q(".viz-explain").innerHTML = `<div class="next-line err">${escapeHtml(failure || "Could not trace this program.")}</div>`;
          count.textContent = "Failed";
          return;
        }
        result = payload;
        if (!result.steps.length) {
          const e = result.error;
          q(".viz-explain").innerHTML = `<div class="next-line err"><span>Error</span> ${escapeHtml(e ? e.type + ": " + e.msg : "Nothing to run")}${e && e.line ? ` (line ${e.line})` : ""}</div>`;
          count.textContent = "No steps";
          return;
        }
        slider.max = result.steps.length - 1;
        playBtn.disabled = false;
        if (result.truncated) q(".viz-explain").dataset.note = "Showing the first 1500 steps.";
        show(0);
        setPlaying(true);
      }
    };

    worker.postMessage({ type: "trace", id, code, stdin: stdinBox.value });
  }

  root.addEventListener("click", (e) => {
    const button = e.target.closest("[data-act]");
    if (!button || !result && !["again", "edit"].includes(button.dataset.act)) return;
    const act = button.dataset.act;
    if (act === "play") {
      if (!playing && index >= result.steps.length - 1) show(0);
      setPlaying(!playing);
    } else if (act === "next") {
      setPlaying(false);
      show(index + 1);
    } else if (act === "prev") {
      setPlaying(false);
      show(index - 1);
    } else if (act === "restart") {
      setPlaying(false);
      show(0);
    } else if (act === "again") {
      load();
    } else if (act === "edit" && onEdit) {
      onEdit({ code, name, stdin: stdinBox.value });
    }
  });

  slider.addEventListener("input", () => {
    setPlaying(false);
    show(Number(slider.value));
  });
  barsBox.addEventListener("change", () => result && show(index));
  q("select").addEventListener("change", () => playing && setPlaying(true));

  load();
}

const IDE_STORE = "ide-code";
const IDE_DEFAULT = `# Write Python here, then press Run (Ctrl+Enter)
name = "Python"

for i in range(1, 4):
    print(f"Hello, {name} {i}")
`;

function storeGet(key) {
  try {
    return localStorage.getItem(key);
  } catch (error) {
    return null;
  }
}

function storeSet(key, value) {
  try {
    localStorage.setItem(key, value);
  } catch (error) {
    /* storage can be blocked; the editor still works */
  }
}

function mountIde(root, seed) {
  root.innerHTML = `
    <section class="ide">
      <h1>Python IDE</h1>
      <p class="ide-note">Python runs inside your browser, nothing is uploaded. NumPy, Pandas, Matplotlib and scikit-learn download when you import them.</p>

      <div class="ide-bar">
        <span class="name" id="ideName"></span>
        <button type="button" class="bar-btn primary" id="ideRun">${ICONS.play}<span>Run</span></button>
        <button type="button" class="bar-btn" id="ideStop" disabled>Stop</button>
        <button type="button" class="bar-btn" id="ideVisualize">${ICONS.eye}<span>Visualize</span></button>
        <button type="button" class="bar-btn" id="ideReset">Reset</button>
        <button type="button" class="bar-btn" id="ideDownload">${ICONS.download}<span>Download</span></button>
        <button type="button" class="bar-btn" id="ideImage">${ICONS.image}<span>Image</span></button>
        <button type="button" class="bar-btn" id="ideCopy">${ICONS.copy}<span>Copy</span></button>
        <span class="ide-status" id="ideStatus">Ready</span>
      </div>

      <div class="ide-grid">
        <div class="editor">
          <pre class="gutter" id="ideGutter" aria-hidden="true"></pre>
          <div class="editor-main">
            <pre class="hl" id="ideHl" aria-hidden="true"></pre>
            <textarea id="ideCode" spellcheck="false" autocapitalize="off" autocomplete="off" wrap="off" aria-label="Python code editor"></textarea>
          </div>
        </div>

        <div class="ide-side">
          <h2>Output</h2>
          <pre class="out" id="ideOut" aria-live="polite"></pre>
          <div id="ideImages"></div>
          <h2><label for="ideStdin">Input for input()</label></h2>
          <textarea class="stdin" id="ideStdin" rows="3" placeholder="One line per input() call" spellcheck="false"></textarea>
        </div>
      </div>
    </section>`;

  const el = (id) => root.querySelector(`#${id}`);
  const code = el("ideCode");
  const highlight = el("ideHl");
  const gutter = el("ideGutter");
  const out = el("ideOut");
  const images = el("ideImages");
  const status = el("ideStatus");
  const runBtn = el("ideRun");
  const stopBtn = el("ideStop");

  el("ideName").textContent = seed ? seed.name : "main.py";
  code.value = seed ? seed.code : storeGet(IDE_STORE) || IDE_DEFAULT;

  function paint() {
    const lineCount = code.value.split("\n").length;
    highlight.innerHTML = highlightPython(code.value);
    gutter.textContent = Array.from({ length: lineCount }, (_, i) => i + 1).join("\n");
    storeSet(IDE_STORE, code.value);
  }

  function syncScroll() {
    highlight.scrollTop = gutter.scrollTop = code.scrollTop;
    highlight.scrollLeft = code.scrollLeft;
  }

  function setBusy(busy) {
    runBtn.disabled = busy;
    stopBtn.disabled = !busy;
  }

  function append(text, className) {
    const span = document.createElement("span");
    if (className) span.className = className;
    span.textContent = text;
    out.appendChild(span);
    out.scrollTop = out.scrollHeight;
  }

  function stop() {
    pythonRuntime.kill();
  }

  function run() {
    if (runBtn.disabled) return;
    out.textContent = "";
    images.innerHTML = "";
    setBusy(true);
    status.textContent = pythonRuntime.isLoaded() ? "Running..." : "Loading Python, the first run takes a few seconds...";

    const worker = pythonRuntime.get();
    const id = pythonRuntime.nextId();
    const started = performance.now();

    worker.onerror = () => {
      append("The Python runtime could not be loaded. Check your internet connection.\n", "err");
      status.textContent = "Failed";
      setBusy(false);
      stop();
    };

    worker.onmessage = ({ data }) => {
      if (data.id !== id) return;
      if (data.type === "ready") status.textContent = "Running...";
      else if (data.type === "status") status.textContent = data.text;
      else if (data.type === "out") append(data.text);
      else if (data.type === "err") append(data.text, "err");
      else if (data.type === "image") {
        const img = document.createElement("img");
        img.src = `data:image/png;base64,${data.data}`;
        img.alt = "Plot produced by your code";
        images.appendChild(img);
      } else if (data.type === "done") {
        status.textContent = `Finished in ${((performance.now() - started) / 1000).toFixed(2)}s`;
        setBusy(false);
      }
    };

    worker.postMessage({ type: "run", id, code: code.value, stdin: el("ideStdin").value });
  }

  function insert(text) {
    code.setRangeText(text, code.selectionStart, code.selectionEnd, "end");
    paint();
  }

  code.addEventListener("input", paint);
  code.addEventListener("scroll", syncScroll);

  code.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      run();
    } else if (e.key === "Tab") {
      e.preventDefault();
      insert("    ");
    } else if (e.key === "Enter") {
      e.preventDefault();
      const lineStart = code.value.lastIndexOf("\n", code.selectionStart - 1) + 1;
      const line = code.value.slice(lineStart, code.selectionStart);
      const indent = line.match(/^\s*/)[0] + (line.trimEnd().endsWith(":") ? "    " : "");
      insert("\n" + indent);
    }
  });

  runBtn.addEventListener("click", run);
  el("ideVisualize").addEventListener("click", () => {
    window.vizSeed = { code: code.value, name: exportName(), stdin: el("ideStdin").value };
    location.hash = "#/visualize";
  });
  stopBtn.addEventListener("click", () => {
    stop();
    append("\nStopped.\n", "err");
    status.textContent = "Stopped";
    setBusy(false);
  });

  el("ideReset").addEventListener("click", () => {
    code.value = IDE_DEFAULT;
    out.textContent = "";
    images.innerHTML = "";
    paint();
  });

  const exportName = () => (seed ? seed.name : "main.py");
  el("ideDownload").addEventListener("click", () => downloadPython(code.value, exportName(), true));
  el("ideImage").addEventListener("click", () => downloadImage(code.value, exportName()));

  el("ideCopy").addEventListener("click", async (e) => {
    const button = e.currentTarget;
    try {
      await navigator.clipboard.writeText(code.value);
      button.innerHTML = `${ICONS.check}<span>Copied</span>`;
    } catch (error) {
      button.innerHTML = "<span>Press Ctrl+C</span>";
    }
    setTimeout(() => (button.innerHTML = `${ICONS.copy}<span>Copy</span>`), 1600);
  });

  paint();
}

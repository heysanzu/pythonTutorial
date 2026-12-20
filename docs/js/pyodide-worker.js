importScripts("https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js");

const COLLECT_FIGURES = `
def _collect_figures():
    import sys, io, base64
    images = []
    if "matplotlib.pyplot" in sys.modules:
        import matplotlib.pyplot as plt
        for number in plt.get_fignums():
            buffer = io.BytesIO()
            plt.figure(number).savefig(buffer, format="png", dpi=110, bbox_inches="tight")
            images.append(base64.b64encode(buffer.getvalue()).decode())
        plt.close("all")
    return images
_collect_figures()
`;

let pyodidePromise = null;
let stdinLines = [];

function getPyodide() {
  if (!pyodidePromise) {
    pyodidePromise = loadPyodide().then((py) => {
      py.setStdout({ batched: (text) => postMessage({ type: "out", text: text + "\n" }) });
      py.setStderr({ batched: (text) => postMessage({ type: "err", text: text + "\n" }) });
      py.setStdin({ stdin: () => (stdinLines.length ? stdinLines.shift() : undefined) });
      py.runPython("import os; os.environ['MPLBACKEND'] = 'AGG'");
      return py;
    });
  }
  return pyodidePromise;
}

function cleanError(error) {
  const lines = String(error.message || error).split("\n");
  const start = lines.findIndex((line) => line.includes('File "<exec>"'));
  if (start === -1) return lines.join("\n");
  return ["Traceback (most recent call last):", ...lines.slice(start)].join("\n");
}

onmessage = async ({ data }) => {
  if (data.type !== "run") return;
  stdinLines = data.stdin ? data.stdin.split("\n") : [];

  try {
    const py = await getPyodide();
    postMessage({ type: "ready" });

    await py.loadPackagesFromImports(data.code, {
      messageCallback: (text) => postMessage({ type: "status", text }),
      errorCallback: () => {}
    });

    const scope = py.globals.get("dict")();
    scope.set("__name__", "__main__");
    try {
      await py.runPythonAsync(data.code, { globals: scope });
    } finally {
      scope.destroy();
    }

    for (const image of py.runPython(COLLECT_FIGURES).toJs()) {
      postMessage({ type: "image", data: image });
    }
  } catch (error) {
    postMessage({ type: "err", text: cleanError(error) + "\n" });
  }

  postMessage({ type: "done" });
};

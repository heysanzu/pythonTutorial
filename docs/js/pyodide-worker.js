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

const TRACE_SCRIPT = `
import sys, json, types

def _run_trace(source, limit=1500):
    FILE = "<program>"
    steps = []
    hidden = {"__builtins__", "__name__", "__doc__", "__package__", "__loader__", "__spec__", "__annotations__"}
    skipped = (types.ModuleType, types.FunctionType, types.BuiltinFunctionType, type)

    class Out:
        def __init__(self):
            self.parts = []
            self.n = 0
        def write(self, text):
            self.parts.append(text)
            self.n += len(text)
            return len(text)
        def flush(self):
            pass
        def isatty(self):
            return False

    class StopTrace(BaseException):
        pass

    out = Out()

    def describe(v, depth=0):
        t = type(v).__name__
        if v is None:
            return {"t": "NoneType", "r": "None"}
        if isinstance(v, bool):
            return {"t": "bool", "r": repr(v)}
        if isinstance(v, (int, float, complex)):
            d = {"t": t, "r": repr(v)}
            if isinstance(v, (int, float)) and v == v and abs(v) < 1e15:
                d["v"] = v
            return d
        if isinstance(v, str):
            return {"t": "str", "v": v[:80], "n": len(v)}
        if isinstance(v, (list, tuple, set, frozenset)):
            if depth >= 2:
                return {"t": t, "r": repr(v)[:40], "n": len(v)}
            items = list(v)
            if isinstance(v, (set, frozenset)):
                try:
                    items = sorted(items)
                except Exception:
                    pass
            shown = items[:30]
            return {"t": t, "n": len(v), "items": [describe(x, depth + 1) for x in shown], "more": len(items) - len(shown)}
        if isinstance(v, dict):
            if depth >= 2:
                return {"t": "dict", "r": repr(v)[:40], "n": len(v)}
            pairs = list(v.items())[:20]
            return {"t": "dict", "n": len(v), "items": [[describe(k, depth + 1), describe(x, depth + 1)] for k, x in pairs], "more": len(v) - len(pairs)}
        try:
            text = repr(v)
        except Exception:
            text = "<" + t + ">"
        return {"t": t, "r": text[:60]}

    def snapshot(frame):
        chain = []
        f = frame
        while f is not None:
            if f.f_code.co_filename == FILE:
                chain.append(f)
            f = f.f_back
        chain.reverse()
        result = []
        for fr in chain:
            variables = {}
            for key, value in list(fr.f_locals.items()):
                if key in hidden or key.startswith("__") or isinstance(value, skipped):
                    continue
                variables[key] = describe(value)
            result.append({"fn": fr.f_code.co_name, "line": fr.f_lineno, "vars": variables})
        return result

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != FILE:
            return None
        if event in ("call", "line", "return", "exception"):
            if len(steps) >= limit:
                raise StopTrace()
            step = {"ev": event, "line": frame.f_lineno, "out": out.n, "frames": snapshot(frame)}
            if event == "return":
                step["ret"] = describe(arg)
            elif event == "exception":
                step["exc"] = repr(arg[1])[:100]
            steps.append(step)
        return tracer

    try:
        code = compile(source, FILE, "exec")
    except SyntaxError as e:
        return json.dumps({"steps": [], "output": "", "truncated": False,
                           "error": {"type": "SyntaxError", "msg": e.msg, "line": e.lineno}})

    error = None
    old_out, old_trace = sys.stdout, sys.gettrace()
    sys.stdout = out
    sys.settrace(tracer)
    try:
        exec(code, {"__name__": "__main__"})
    except StopTrace:
        pass
    except SystemExit:
        pass
    except BaseException as e:
        line = None
        tb = e.__traceback__
        while tb is not None:
            if tb.tb_frame.f_code.co_filename == FILE:
                line = tb.tb_lineno
            tb = tb.tb_next
        error = {"type": type(e).__name__, "msg": str(e), "line": line}
    finally:
        sys.settrace(old_trace)
        sys.stdout = old_out

    return json.dumps({"steps": steps, "output": "".join(out.parts), "error": error, "truncated": len(steps) >= limit})

_run_trace(_trace_source)
`;

let pyodidePromise = null;
let stdinLines = [];
let activeId = 0;
let queue = Promise.resolve();

function getPyodide() {
  if (!pyodidePromise) {
    pyodidePromise = loadPyodide().then((py) => {
      py.setStdout({ batched: (text) => postMessage({ type: "out", text: text + "\n", id: activeId }) });
      py.setStderr({ batched: (text) => postMessage({ type: "err", text: text + "\n", id: activeId }) });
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

async function handle(data) {
  activeId = data.id;
  const send = (message) => postMessage({ ...message, id: data.id });
  stdinLines = data.stdin ? data.stdin.split("\n") : [];

  try {
    const py = await getPyodide();
    send({ type: "ready" });

    await py.loadPackagesFromImports(data.code, {
      messageCallback: (text) => send({ type: "status", text }),
      errorCallback: () => {}
    });

    if (data.type === "trace") {
      py.globals.set("_trace_source", data.code);
      send({ type: "trace", result: py.runPython(TRACE_SCRIPT) });
    } else {
      const scope = py.globals.get("dict")();
      scope.set("__name__", "__main__");
      try {
        await py.runPythonAsync(data.code, { globals: scope });
      } finally {
        scope.destroy();
      }

      for (const image of py.runPython(COLLECT_FIGURES).toJs()) {
        send({ type: "image", data: image });
      }
    }
  } catch (error) {
    send({ type: "err", text: cleanError(error) + "\n" });
  }

  send({ type: "done" });
}

onmessage = ({ data }) => {
  if (data.type !== "run" && data.type !== "trace") return;
  queue = queue.then(() => handle(data));
};

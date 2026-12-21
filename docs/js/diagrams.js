const MERMAID_URL = "https://cdn.jsdelivr.net/npm/mermaid@10.9.3/dist/mermaid.min.js";
let mermaidLoading = null;

function loadMermaid() {
  if (window.mermaid) return Promise.resolve(window.mermaid);
  if (!mermaidLoading) {
    mermaidLoading = new Promise((resolve, reject) => {
      const script = document.createElement("script");
      script.src = MERMAID_URL;
      script.onload = () => resolve(window.mermaid);
      script.onerror = () => {
        mermaidLoading = null;
        reject(new Error("Could not load the diagram library"));
      };
      document.head.appendChild(script);
    });
  }
  return mermaidLoading;
}

function diagramTheme() {
  const css = getComputedStyle(document.documentElement);
  const v = (name) => css.getPropertyValue(name).trim();
  return {
    background: v("--bg"),
    primaryColor: v("--bg"),
    primaryBorderColor: v("--ink"),
    primaryTextColor: v("--fg"),
    secondaryColor: v("--soft"),
    tertiaryColor: v("--soft"),
    lineColor: v("--fg"),
    textColor: v("--fg"),
    mainBkg: v("--bg"),
    nodeBorder: v("--ink"),
    clusterBkg: v("--soft"),
    clusterBorder: v("--line"),
    edgeLabelBackground: v("--bg"),
    noteBkgColor: v("--soft"),
    noteTextColor: v("--fg"),
    noteBorderColor: v("--ink"),
    actorBkg: v("--bg"),
    actorBorder: v("--ink"),
    actorTextColor: v("--fg"),
    signalColor: v("--fg"),
    signalTextColor: v("--fg"),
    labelBoxBkgColor: v("--soft"),
    labelTextColor: v("--fg"),
    fontFamily: '"Sanzu Comic", "Comic Sans MS", cursive',
    fontSize: "15px"
  };
}

async function renderDiagrams(root) {
  const nodes = [...root.querySelectorAll("pre.mermaid")];
  if (!nodes.length) return;

  try {
    const mermaid = await loadMermaid();
    mermaid.initialize({
      startOnLoad: false,
      theme: "base",
      themeVariables: diagramTheme(),
      securityLevel: "strict",
      flowchart: { curve: "basis", htmlLabels: true, useMaxWidth: true },
      sequence: { useMaxWidth: true }
    });
    await mermaid.run({ nodes });
  } catch (error) {
    nodes.forEach((node) => {
      if (!node.dataset.processed) {
        node.classList.remove("mermaid");
        node.classList.add("code", "diagram-fallback");
        node.insertAdjacentHTML("beforebegin", '<p class="notice">The diagram could not be drawn. Its source is shown below.</p>');
      }
    });
  }
}

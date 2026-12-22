const PY_KEYWORDS = new Set(
  "and as assert async await break case class continue def del elif else except finally for from global if import in is lambda match nonlocal not or pass raise return try while with yield".split(" ")
);
const PY_CONSTANTS = new Set(["True", "False", "None"]);
const PY_BUILTINS = new Set(
  "abs all any bin bool bytes callable chr dict dir divmod enumerate filter float format frozenset getattr hasattr hash int isinstance issubclass iter len list map max min next object open ord pow print property range repr reversed round set setattr slice sorted staticmethod str sum super tuple type vars zip".split(" ")
);

const PY_TOKEN = new RegExp(
  [
    "(?<doc>(?:[rRfFbB]{0,2})(?:\"\"\"[\\s\\S]*?\"\"\"|'''[\\s\\S]*?'''))",
    "(?<comment>#[^\\n]*)",
    "(?<string>[rRfFbB]{0,2}(?:\"(?:\\\\.|[^\"\\\\\\n])*\"|'(?:\\\\.|[^'\\\\\\n])*'))",
    "(?<number>\\b\\d[\\d_]*(?:\\.\\d+)?(?:[eE][+-]?\\d+)?\\b)",
    "(?<deco>@[A-Za-z_][\\w.]*)",
    "(?<word>[A-Za-z_]\\w*)"
  ].join("|"),
  "g"
);

function pythonTokens(code) {
  const tokens = [];
  let last = 0;
  let prevWord = "";

  for (const match of code.matchAll(PY_TOKEN)) {
    const text = match[0];
    if (match.index > last) tokens.push({ cls: "", text: code.slice(last, match.index) });

    const { doc, comment, string, number, deco, word } = match.groups;
    let cls = "";

    if (doc || string) cls = "s";
    else if (comment) cls = "c";
    else if (number) cls = "n";
    else if (deco) cls = "d";
    else if (word) {
      const isCall = code[match.index + text.length] === "(";
      if (code[match.index - 1] === ".") cls = isCall ? "p" : "";
      else if (prevWord === "def" || prevWord === "class") cls = "f";
      else if (PY_KEYWORDS.has(word)) cls = "k";
      else if (word === "self" || word === "cls") cls = "v";
      else if (PY_CONSTANTS.has(word)) cls = "m";
      else if (PY_BUILTINS.has(word)) cls = "b";
      else if (isCall) cls = "p";
      prevWord = word;
    }

    tokens.push({ cls, text });
    last = match.index + text.length;
  }

  if (last < code.length) tokens.push({ cls: "", text: code.slice(last) });
  return tokens;
}

function tokensToLines(tokens) {
  const lines = [[]];
  for (const token of tokens) {
    token.text.split("\n").forEach((part, i) => {
      if (i > 0) lines.push([]);
      if (part) lines[lines.length - 1].push({ cls: token.cls, text: part });
    });
  }
  return lines;
}

function highlightLines(code) {
  return tokensToLines(pythonTokens(code)).map((line) =>
    line.map((t) => (t.cls ? `<span class="tok-${t.cls}">${escapeHtml(t.text)}</span>` : escapeHtml(t.text))).join("")
  );
}

function highlightPython(code) {
  return highlightLines(code)
    .map((inner) => `<span class="ln">${inner}</span>`)
    .join("");
}

function plainLines(code) {
  return code
    .split("\n")
    .map((line) => `<span class="ln">${escapeHtml(line)}</span>`)
    .join("");
}

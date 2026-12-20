const PY_KEYWORDS = new Set(
  "and as assert async await break case class continue def del elif else except finally for from global if import in is lambda match nonlocal not or pass raise return try while with yield".split(" ")
);
const PY_CONSTANTS = new Set(["True", "False", "None", "self", "cls"]);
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

function wrapToken(cls, text) {
  return escapeHtml(text)
    .split("\n")
    .map((part) => (cls ? `<span class="tok-${cls}">${part}</span>` : part))
    .join("\n");
}

function highlightPython(code) {
  let out = "";
  let last = 0;
  let prevWord = "";

  for (const match of code.matchAll(PY_TOKEN)) {
    out += escapeHtml(code.slice(last, match.index));
    const { doc, comment, string, number, deco, word } = match.groups;
    const text = match[0];
    let cls = "";

    if (doc || string) cls = "s";
    else if (comment) cls = "c";
    else if (number) cls = "n";
    else if (deco) cls = "d";
    else if (word) {
      if (PY_KEYWORDS.has(word) || PY_CONSTANTS.has(word)) cls = "k";
      else if (prevWord === "def" || prevWord === "class") cls = "f";
      else if (PY_BUILTINS.has(word)) cls = "b";
      prevWord = word;
    }

    out += wrapToken(cls, text);
    last = match.index + text.length;
  }

  out += escapeHtml(code.slice(last));
  return out
    .split("\n")
    .map((line) => `<span class="ln">${line}</span>`)
    .join("");
}

(() => {
  const root = document.documentElement;
  const themeBtn = document.getElementById("themeBtn");

  function applyTheme(theme) {
    root.dataset.theme = theme;
    const meta = document.getElementById("themeColor");
    if (meta) meta.content = theme === "dark" ? "#0b0b0b" : "#ffffff";
    themeBtn.innerHTML = theme === "dark" ? ICONS.sun : ICONS.moon;
    themeBtn.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
  }

  let saved = null;
  try {
    saved = localStorage.getItem("theme");
  } catch (error) {
    /* storage can be blocked; fall back to the system theme */
  }
  applyTheme(saved || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));

  themeBtn.addEventListener("click", () => {
    const next = root.dataset.theme === "dark" ? "light" : "dark";
    try {
      localStorage.setItem("theme", next);
    } catch (error) {
      /* the theme still changes for this visit */
    }
    if (document.querySelector(".diagram")) location.reload();
    else applyTheme(next);
  });

  document.querySelectorAll("[data-icon]").forEach((el) => {
    el.insertAdjacentHTML("afterbegin", ICONS[el.dataset.icon] || "");
  });

  document.querySelectorAll("pre.code[data-lang]").forEach((pre) => {
    const code = [...pre.querySelectorAll(".ln")].map((line) => line.textContent).join("\n");
    pre.innerHTML = pre.dataset.lang === "python" ? highlightPython(code) : plainLines(code);
  });

  renderDiagrams(document);
})();

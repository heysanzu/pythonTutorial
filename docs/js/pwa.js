(() => {
  const root = new URL("../", document.currentScript.src);

  if ("serviceWorker" in navigator) {
    window.addEventListener("load", () => {
      navigator.serviceWorker.register(new URL("sw.js", root)).catch(() => {});
    });
  }

  const button = document.getElementById("installBtn");
  if (!button) return;

  const standalone = matchMedia("(display-mode: standalone)").matches || navigator.standalone;
  if (standalone) return;

  const isIos =
    /iphone|ipad|ipod/i.test(navigator.userAgent) ||
    (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);

  let promptEvent = null;

  function showIosHelp() {
    const dialog = document.createElement("dialog");
    dialog.className = "install-dialog";
    dialog.innerHTML = `
      <h2>Install Python Tutorial</h2>
      <ol>
        <li>Tap the <strong>Share</strong> button in Safari.</li>
        <li>Choose <strong>Add to Home Screen</strong>.</li>
        <li>Tap <strong>Add</strong>.</li>
      </ol>
      <button type="button" class="bar-btn primary">Got it</button>`;
    dialog.querySelector("button").addEventListener("click", () => dialog.close());
    dialog.addEventListener("close", () => dialog.remove());
    document.body.appendChild(dialog);
    dialog.showModal();
  }

  window.addEventListener("beforeinstallprompt", (event) => {
    event.preventDefault();
    promptEvent = event;
    button.hidden = false;
  });

  window.addEventListener("appinstalled", () => {
    promptEvent = null;
    button.hidden = true;
  });

  if (isIos) button.hidden = false;

  button.addEventListener("click", async () => {
    if (!promptEvent) {
      showIosHelp();
      return;
    }
    promptEvent.prompt();
    await promptEvent.userChoice;
    promptEvent = null;
    button.hidden = true;
  });
})();

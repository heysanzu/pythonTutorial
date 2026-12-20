const SOURCE_URL = "https://github.com/heysanzu/pythonTutorial";
const IDE_URL = "https://heysanzu.github.io/pythonTutorial/#/ide";

const WATERMARK_SOURCE = `# Source: ${SOURCE_URL}\n# Author: @heysanzu (https://github.com/heysanzu)\n\n`;
const WATERMARK_IDE = `# Written in the @heysanzu Python IDE: ${IDE_URL}\n\n`;

function saveBlob(blob, fileName) {
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = fileName;
  document.body.appendChild(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function downloadPython(code, fileName, fromIde = false) {
  const header = fromIde ? WATERMARK_IDE : WATERMARK_SOURCE;
  saveBlob(new Blob([header + code.replace(/\s+$/, "") + "\n"], { type: "text/x-python" }), fileName);
}

const IMAGE_COLORS = {
  k: "--c-kw", s: "--c-str", c: "--c-com", n: "--c-num", d: "--c-deco",
  f: "--c-def", p: "--c-call", b: "--c-builtin", m: "--c-const", v: "--c-self"
};

function roundedRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

async function renderCodeImage(code, fileName) {
  await document.fonts.load('18px "Sanzu Comic"');

  const css = getComputedStyle(document.documentElement);
  const color = (name) => css.getPropertyValue(name).trim();
  const mono = '15px ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace';
  const hand = (size) => `${size}px "Sanzu Comic", "Comic Sans MS", cursive`;

  const MAX_LINES = 120;
  const MAX_COLUMNS = 110;
  const allLines = tokensToLines(pythonTokens(code.replace(/\t/g, "    ").replace(/\s+$/, "")));
  const lines = allLines.slice(0, MAX_LINES);
  const cut = allLines.length > MAX_LINES;

  const probe = document.createElement("canvas").getContext("2d");
  probe.font = mono;
  const charWidth = probe.measureText("M").width;

  const lineHeight = 24, pad = 26, margin = 36, headerH = 48, footerH = 44;
  const gutterW = String(lines.length).length * charWidth + 26;
  const widest = Math.min(Math.max(30, ...lines.map((l) => l.reduce((n, t) => n + t.text.length, 0))), MAX_COLUMNS);
  const cardW = Math.max(Math.ceil(gutterW + pad * 2 + widest * charWidth), 480);
  const cardH = headerH + lines.length * lineHeight + pad * 2 + footerH;
  const scale = 2;

  const canvas = document.createElement("canvas");
  canvas.width = (cardW + margin * 2) * scale;
  canvas.height = (cardH + margin * 2) * scale;
  const ctx = canvas.getContext("2d");
  ctx.scale(scale, scale);

  ctx.fillStyle = color("--soft");
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  const x = margin, y = margin;
  ctx.fillStyle = color("--ink");
  roundedRect(ctx, x + 6, y + 6, cardW, cardH, 12);
  ctx.fill();

  ctx.fillStyle = color("--bg");
  roundedRect(ctx, x, y, cardW, cardH, 12);
  ctx.fill();

  ctx.save();
  roundedRect(ctx, x, y, cardW, cardH, 12);
  ctx.clip();
  ctx.fillStyle = color("--soft");
  ctx.fillRect(x, y, cardW, headerH);
  ctx.fillRect(x, y + cardH - footerH, cardW, footerH);
  ctx.fillStyle = color("--ink");
  ctx.fillRect(x, y + headerH - 2, cardW, 2);
  ctx.fillRect(x, y + cardH - footerH, cardW, 2);
  ctx.restore();

  ctx.lineWidth = 2;
  ctx.strokeStyle = color("--ink");
  roundedRect(ctx, x, y, cardW, cardH, 12);
  ctx.stroke();

  ctx.textBaseline = "middle";
  ctx.font = mono;
  ctx.fillStyle = color("--muted");
  ctx.textAlign = "left";
  ctx.fillText(fileName, x + pad, y + headerH / 2);

  ctx.font = hand(19);
  ctx.fillStyle = color("--fg");
  ctx.textAlign = "right";
  ctx.fillText("@heysanzu", x + cardW - pad, y + headerH / 2);

  const codeTop = y + headerH + pad;
  ctx.textAlign = "left";
  lines.forEach((line, row) => {
    const baseline = codeTop + row * lineHeight + lineHeight / 2;

    ctx.font = mono;
    ctx.fillStyle = color("--muted");
    ctx.textAlign = "right";
    ctx.globalAlpha = 0.65;
    ctx.fillText(String(row + 1), x + gutterW - 12, baseline);
    ctx.globalAlpha = 1;
    ctx.textAlign = "left";

    let column = 0;
    let px = x + gutterW + pad - 8;
    for (const token of line) {
      let text = token.text;
      let clipped = false;
      if (column + text.length > MAX_COLUMNS) {
        text = text.slice(0, Math.max(0, MAX_COLUMNS - column - 1)) + "\u2026";
        clipped = true;
      }
      ctx.fillStyle = color(IMAGE_COLORS[token.cls] || "--fg");
      ctx.fillText(text, px, baseline);
      px += text.length * charWidth;
      column += text.length;
      if (clipped) break;
    }
  });

  if (cut) {
    ctx.fillStyle = color("--muted");
    ctx.font = mono;
    ctx.fillText("\u2026", x + gutterW + pad - 8, codeTop + lines.length * lineHeight - 4);
  }

  ctx.font = hand(14);
  ctx.fillStyle = color("--muted");
  ctx.textAlign = "left";
  ctx.fillText("github.com/heysanzu/pythonTutorial", x + pad, y + cardH - footerH / 2 + 1);
  ctx.textAlign = "right";
  ctx.fillText("Python Tutorial", x + cardW - pad, y + cardH - footerH / 2 + 1);

  return canvas;
}

async function downloadImage(code, fileName) {
  const canvas = await renderCodeImage(code, fileName);
  canvas.toBlob((blob) => blob && saveBlob(blob, fileName.replace(/\.py$/, "") + ".png"), "image/png");
}

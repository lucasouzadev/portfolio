// Monta a palavra em destaque do título com blocos de pixels.
// O texto real fica no HTML (leitores de tela e tradução continuam funcionando);
// o canvas é só um efeito por cima, desligado quando o sistema pede menos movimento.
const word = document.querySelector(".pixel-word");
const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
const palette = ["#8c8ef5", "#b9baf9", "#e3e3fd", "#6466e6", "#a5a6f8", "#ffffff"];
let canvas;
let frame = 0;

function draw() {
  if (!word || reduce.matches) return;
  cancelAnimationFrame(frame);
  const rect = word.getBoundingClientRect();
  if (!rect.width) return;
  const style = getComputedStyle(word);
  const ratio = Math.min(window.devicePixelRatio || 1, 2);
  const cell = Math.max(4, Math.round(parseFloat(style.fontSize) / 11));
  const width = Math.ceil(rect.width) + cell * 2;
  const height = Math.ceil(rect.height) + cell;

  // Desenha o texto fora da tela para descobrir quais células formam as letras.
  const probe = document.createElement("canvas");
  probe.width = width;
  probe.height = height;
  const pctx = probe.getContext("2d", { willReadFrequently: true });
  pctx.font = `${style.fontWeight} ${style.fontSize} ${style.fontFamily}`;
  pctx.letterSpacing = style.letterSpacing;
  pctx.textBaseline = "alphabetic";
  pctx.fillStyle = "#fff";
  const metrics = pctx.measureText(word.textContent);
  const baseline = (height + metrics.actualBoundingBoxAscent - metrics.actualBoundingBoxDescent) / 2;
  pctx.fillText(word.textContent, 0, baseline);
  const pixels = pctx.getImageData(0, 0, width, height).data;

  const cells = [];
  for (let y = 0; y < height; y += cell) {
    for (let x = 0; x < width; x += cell) {
      const cx = Math.min(width - 1, x + (cell >> 1));
      const cy = Math.min(height - 1, y + (cell >> 1));
      if (pixels[(cy * width + cx) * 4 + 3] > 110) {
        cells.push({ x, y, at: Math.random() * 700 + (x / width) * 500, color: palette[(Math.random() * palette.length) | 0] });
      }
    }
  }

  if (!canvas) {
    canvas = document.createElement("canvas");
    canvas.className = "pixel-canvas";
    canvas.setAttribute("aria-hidden", "true");
    word.append(canvas);
  }
  canvas.width = width * ratio;
  canvas.height = height * ratio;
  canvas.style.width = `${width}px`;
  canvas.style.height = `${height}px`;
  canvas.style.top = `${(rect.height - height) / 2}px`;
  canvas.style.opacity = "1";
  const ctx = canvas.getContext("2d");
  ctx.scale(ratio, ratio);
  word.classList.add("is-assembling");

  const start = performance.now();
  const total = 1500;
  function step(now) {
    const t = now - start;
    ctx.clearRect(0, 0, width, height);
    for (const c of cells) {
      if (t < c.at) continue;
      const settle = Math.min(1, (t - c.at) / 260);
      ctx.fillStyle = settle < 1 ? c.color : palette[0];
      ctx.globalAlpha = 0.35 + settle * 0.65;
      ctx.fillRect(c.x, c.y, cell - 1, cell - 1);
    }
    if (t < total) {
      frame = requestAnimationFrame(step);
    } else {
      word.classList.remove("is-assembling");
      canvas.style.transition = "opacity .5s";
      canvas.style.opacity = "0";
    }
  }
  frame = requestAnimationFrame(step);
}

if (word) {
  const start = () => (document.fonts?.ready ?? Promise.resolve()).then(draw);
  start();
  word.addEventListener("pointerenter", draw);
  document.addEventListener("portfolio:language", draw);
  document.addEventListener("portfolio:view", event => { if (event.detail === "inicio") draw(); });
}

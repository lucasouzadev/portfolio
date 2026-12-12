// Arte em pixels das bordas: quadrados à esquerda, pontos à direita, como uma
// paisagem feita de blocos. É só decoração (o canvas fica escondido de leitores
// de tela) e fica parada quando o sistema pede menos movimento.
const canvases = [...document.querySelectorAll("canvas.pixel-field")];
const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
const PALETTE = ["#7c7ef2", "#9a9cf6", "#b9baf9", "#e3e3fd"];
const WEIGHTS = [0.46, 0.26, 0.17, 0.11];

function random(seed) {
  return () => {
    seed |= 0;
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function pick(rand) {
  let r = rand();
  for (let i = 0; i < WEIGHTS.length; i++) {
    if ((r -= WEIGHTS[i]) <= 0) return PALETTE[i];
  }
  return PALETTE[0];
}

function layout(width, height, quiet) {
  const rand = random(Math.round(width) * 7 + Math.round(height));
  const narrow = width < 720;
  const cell = Math.round(Math.min(22, Math.max(12, width / 62)));
  const cols = Math.ceil(width / cell);
  const rows = Math.ceil(height / cell);
  const scale = (quiet ? 0.4 : 1) * (narrow ? 0.42 : 1);
  const leftEnd = narrow ? 0.5 : 0.42;
  const rightStart = narrow ? 0.52 : 0.6;
  const cells = [];
  const wave = x => Math.sin(x * 0.45) * 0.035 + Math.sin(x * 0.17 + 1.3) * 0.05;

  for (let x = 0; x < cols; x++) {
    const fx = x / cols;
    let shape = null;
    let level = 0;
    if (fx < leftEnd) {
      shape = "square";
      level = 0.66 * Math.pow(1 - fx / leftEnd, 1.25) + wave(x);
    } else if (fx > rightStart) {
      shape = "dot";
      level = 0.56 * Math.pow((fx - rightStart) / (1 - rightStart), 1.1) + wave(x + 9);
    }
    if (!shape) continue;
    const top = Math.max(0, level * scale) * rows;
    for (let y = 0; y < rows; y++) {
      const fromBottom = rows - 1 - y;
      const inside = fromBottom < top - 2;
      const edge = !inside && fromBottom < top + 3;
      if (!inside && !(edge && rand() < 0.35 * (top + 3 - fromBottom) / 5)) continue;
      cells.push({
        x: x * cell,
        y: y * cell,
        shape,
        color: pick(rand),
        at: (fromBottom / Math.max(1, top)) * 650 + rand() * 350,
      });
    }
  }
  return { cell, cells };
}

function paint(ctx, c, cell, alpha = 1) {
  ctx.globalAlpha = alpha;
  ctx.fillStyle = c.color;
  if (c.shape === "square") {
    ctx.fillRect(c.x, c.y, cell, cell);
  } else {
    ctx.beginPath();
    ctx.arc(c.x + cell / 2, c.y + cell / 2, cell * 0.42, 0, Math.PI * 2);
    ctx.fill();
  }
}

const state = new Map();

function draw(canvas) {
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  if (!width || !height) return;
  const ratio = Math.min(window.devicePixelRatio || 1, 2);
  canvas.width = Math.round(width * ratio);
  canvas.height = Math.round(height * ratio);
  const ctx = canvas.getContext("2d");
  ctx.scale(ratio, ratio);
  const { cell, cells } = layout(width, height, canvas.classList.contains("pixel-field-quiet"));
  const previous = state.get(canvas);
  if (previous) cancelAnimationFrame(previous.frame);
  const entry = { frame: 0, cells, cell, ctx };
  state.set(canvas, entry);

  if (reduce.matches) {
    for (const c of cells) paint(ctx, c, cell);
    return;
  }
  const start = performance.now();
  const step = now => {
    const t = now - start;
    ctx.clearRect(0, 0, width, height);
    for (const c of cells) {
      if (t < c.at) continue;
      paint(ctx, c, cell, Math.min(1, (t - c.at) / 220));
    }
    if (t < 1300) entry.frame = requestAnimationFrame(step);
  };
  entry.frame = requestAnimationFrame(step);
}

// Um bloco troca de tom de vez em quando, para a arte parecer viva.
function twinkle() {
  if (reduce.matches || document.hidden) return;
  for (const [canvas, entry] of state) {
    if (!canvas.clientWidth || !entry.cells.length) continue;
    for (let i = 0; i < 3; i++) {
      const c = entry.cells[(Math.random() * entry.cells.length) | 0];
      c.color = PALETTE[(Math.random() * PALETTE.length) | 0];
      entry.ctx.clearRect(c.x, c.y, entry.cell, entry.cell);
      paint(entry.ctx, c, entry.cell);
    }
  }
}

function drawVisible() {
  for (const canvas of canvases) if (canvas.clientWidth) draw(canvas);
}

let resizeTimer = 0;
window.addEventListener("resize", () => {
  clearTimeout(resizeTimer);
  resizeTimer = setTimeout(drawVisible, 150);
});
document.addEventListener("portfolio:view", () => requestAnimationFrame(drawVisible));
drawVisible();
setInterval(twinkle, 140);

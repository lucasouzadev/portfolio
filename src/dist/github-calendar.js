import { t, locale } from "./i18n.js";

const calendar = document.querySelector("#github-calendar");
const viewport = calendar.parentElement;
const total = document.querySelector("#calendar-total");
const status = document.querySelector(".calendar-status");
const viewSwitch = document.querySelector(".calendar-view");
const viewButtons = [...viewSwitch.querySelectorAll("button")];
let dateFormat;
let monthFormat;
let numberFormat;

function updateFormatters() {
  dateFormat = new Intl.DateTimeFormat(locale(), { dateStyle: "long", timeZone: "UTC" });
  monthFormat = new Intl.DateTimeFormat(locale(), { month: "short", timeZone: "UTC" });
  numberFormat = new Intl.NumberFormat(locale());
}
updateFormatters();
let currentDays = [];
let view = "flat";
let pendingDays;

function formattedCount(count) {
  return t("count", { count, number: numberFormat.format(count) });
}

function dayLabel([day, count]) {
  return `${dateFormat.format(new Date(day + "T00:00:00Z"))} · ${formattedCount(count)}`;
}

function renderFlat(days) {
  const months = document.createElement("div");
  months.className = "calendar-months";
  const grid = document.createElement("div");
  grid.className = "calendar-weeks";
  const first = new Date(days[0][0] + "T00:00:00Z").getUTCDay();
  const columns = Math.ceil((first + days.length) / 7);
  calendar.style.setProperty("--calendar-columns", columns);
  let month = "";

  days.forEach((entry, index) => {
    const [day, , level] = entry;
    const date = new Date(day + "T00:00:00Z");
    const week = Math.floor((index + first) / 7) + 1;
    const monthKey = day.slice(0, 7);
    if (monthKey !== month && columns - week >= 2) {
      const label = document.createElement("span");
      label.textContent = monthFormat.format(date).replace(".", "");
      label.style.gridColumn = week;
      months.append(label);
      month = monthKey;
    }
    const cell = document.createElement("div");
    cell.className = "calendar-day";
    cell.dataset.level = level;
    cell.style.gridColumn = week;
    cell.style.gridRow = (index + first) % 7 + 1;
    cell.title = dayLabel(entry);
    grid.append(cell);
  });
  calendar.replaceChildren(months, grid);
}

function render3D(days) {
  const canvas = document.createElement("canvas");
  canvas.className = "calendar-3d";
  canvas.width = 1800;
  canvas.height = 720;
  const context = canvas.getContext("2d");
  if (!context) {
    renderFlat(days);
    return;
  }
  const hint = document.createElement("span");
  hint.className = "terrain-detail";
  hint.textContent = t("height");
  hint.setAttribute("aria-live", "polite");
  canvas.setAttribute("role", "img");
  canvas.tabIndex = 0;
  const first = new Date(days[0][0] + "T00:00:00Z").getUTCDay();
  const columns = Math.ceil((first + days.length) / 7);
  const maximum = Math.max(1, ...days.map(day => day[1]));
  const scale = 730 / (columns + 5);
  const colors = [
    ["#e9dfcf", "#cebfae", "#dfd2bf"],
    ["#bae5c6", "#7caf8d", "#9bcca7"],
    ["#7ecc99", "#508f68", "#61aa7d"],
    ["#359d6b", "#235e41", "#367b56"],
    ["#006344", "#123b27", "#075033"],
  ];
  const boxes = [];
  let selected = days.length - 1;

  function polygon(points, color) {
    context.beginPath();
    points.forEach(([x, y], index) => index ? context.lineTo(x, y) : context.moveTo(x, y));
    context.closePath();
    context.fillStyle = color;
    context.fill();
    context.strokeStyle = "#ffffff55";
    context.lineWidth = 0.45;
    context.stroke();
  }

  let yaw = -0.28;
  let tilt = 0.55;
  let zoom = 1;
  let panX = 0;
  let panY = 0;
  const pointers = new Map();
  let dragged = false;
  const cells = days.map(([, count, level], index) => ({
    x: (Math.floor((index + first) / 7) - (columns - 1) / 2) * scale,
    y: ((index + first) % 7 - 3) * scale,
    height: count ? 6 + 76 * Math.log1p(count) / Math.log1p(maximum) : 0,
    level,
    index,
  }));

  function paint() {
    const sin = Math.sin(yaw);
    const cos = Math.cos(yaw);
    const depth = (x, y) => x * sin + y * cos;
    const project = (x, y, h) => [
      450 + panX + zoom * (x * cos - y * sin),
      200 + panY + zoom * (depth(x, y) * tilt - h),
    ];
    context.setTransform(2, 0, 0, 2, 0, 0);
    context.clearRect(0, 0, 900, 360);
    boxes.length = 0;
    for (const { x, y, height, level, index } of [...cells].sort((a, b) => depth(a.x, a.y) - depth(b.x, b.y))) {
      const edge = scale * 0.86;
      const corners = [[x,y], [x+edge,y], [x+edge,y+edge], [x,y+edge]];
      const base = corners.map(([a,b]) => project(a,b,0));
      const top = corners.map(([a,b]) => project(a,b,height));
      const [cap, side, front] = colors[level];
      if (height) {
        const faces = [cos >= 0 ? [2,3,front] : [0,1,front], sin >= 0 ? [1,2,side] : [3,0,side]];
        for (const [i,j,color] of faces) polygon([base[i],base[j],top[j],top[i]],color);
      }
      polygon(top, cap);
      const points = [...top,...base];
      boxes.push({index, left:Math.min(...points.map(p=>p[0])), right:Math.max(...points.map(p=>p[0])), top:Math.min(...points.map(p=>p[1])), bottom:Math.max(...points.map(p=>p[1]))});
    }
  }

  function changeZoom(factor) {
    zoom = Math.min(3, Math.max(0.6, zoom * factor));
    paint();
  }

  const instructions = document.createElement("p");
  instructions.className = "terrain-instructions";
  instructions.textContent = t("gesture");
  canvas.setAttribute("aria-label", t("canvas"));
  canvas.addEventListener("pointerdown", event => {
    if (event.button !== 0 || pointers.size === 2) return;
    if (!pointers.size) dragged = false;
    pointers.set(event.pointerId, { x: event.clientX, y: event.clientY });
    canvas.setPointerCapture(event.pointerId);
  });
  for (const type of ["pointerup", "pointercancel", "lostpointercapture"]) {
    canvas.addEventListener(type, event => pointers.delete(event.pointerId));
  }

  function pan(dx, dy) {
    panX = Math.min(500, Math.max(-500, panX + dx));
    panY = Math.min(280, Math.max(-280, panY + dy));
  }

  function reset() {
    yaw = -0.28;
    tilt = 0.55;
    zoom = 1;
    panX = panY = 0;
    paint();
  }

  canvas.addEventListener("wheel", event => {
    if (document.activeElement !== canvas || event.ctrlKey) return;
    event.preventDefault();
    changeZoom(event.deltaY < 0 ? 1.1 : 1 / 1.1);
  }, { passive: false });
  paint();

  function describe(index) {
    selected = Math.max(0, Math.min(index, days.length - 1));
    hint.textContent = dayLabel(days[selected]);
  }
  canvas.addEventListener("pointermove", event => {
    const rect = canvas.getBoundingClientRect();
    const previous = pointers.get(event.pointerId);
    if (previous) {
      const dx = (event.clientX - previous.x) * 900 / rect.width;
      const dy = (event.clientY - previous.y) * 360 / rect.height;
      const other = [...pointers.entries()].find(([id]) => id !== event.pointerId)?.[1];
      pointers.set(event.pointerId, { x: event.clientX, y: event.clientY });
      dragged ||= Math.abs(dx) + Math.abs(dy) > 1;
      if (other) {
        const oldDistance = Math.hypot(previous.x - other.x, previous.y - other.y);
        const newDistance = Math.hypot(event.clientX - other.x, event.clientY - other.y);
        pan(dx / 2, dy / 2);
        if (oldDistance > 2) changeZoom(newDistance / oldDistance);
        else paint();
      } else {
        if (event.shiftKey) pan(dx, dy);
        else {
          yaw += dx * 0.006;
          tilt = Math.min(0.9, Math.max(0.15, tilt + dy * 0.005));
        }
        paint();
      }
      canvas.removeAttribute("title");
      return;
    }
    const x = (event.clientX - rect.left) * 900 / rect.width;
    const y = (event.clientY - rect.top) * 360 / rect.height;
    const hit = boxes.findLast(box => x >= box.left && x <= box.right && y >= box.top && y <= box.bottom);
    canvas.title = hit ? dayLabel(days[hit.index]) : "";
  });
  canvas.addEventListener("click", event => {
    if (dragged) return;
    const rect = canvas.getBoundingClientRect();
    const x = (event.clientX - rect.left) * 900 / rect.width;
    const y = (event.clientY - rect.top) * 360 / rect.height;
    const hit = boxes.findLast(box => x >= box.left && x <= box.right && y >= box.top && y <= box.bottom);
    if (hit) describe(hit.index);
  });
  canvas.addEventListener("keydown", event => {
    const deltas = { ArrowLeft: -7, ArrowRight: 7, ArrowUp: -1, ArrowDown: 1 };
    if (event.key === "Home") {
      event.preventDefault();
      reset();
      return;
    }
    if (event.key === "+" || event.key === "-") {
      event.preventDefault();
      changeZoom(event.key === "+" ? 1.2 : 1 / 1.2);
      return;
    }
    if (!(event.key in deltas)) return;
    event.preventDefault();
    const dx = event.key === "ArrowLeft" ? -1 : event.key === "ArrowRight" ? 1 : 0;
    const dy = event.key === "ArrowUp" ? -1 : event.key === "ArrowDown" ? 1 : 0;
    if (event.shiftKey) {
      pan(dx * 25, dy * 25);
      paint();
    } else if (event.altKey) {
      yaw += dx * 0.2;
      tilt = Math.min(0.9, Math.max(0.15, tilt + dy * 0.1));
      paint();
    } else describe(selected + deltas[event.key]);
  });
  canvas.addEventListener("dblclick", reset);
  canvas.addEventListener("focus", () => describe(selected));
  calendar.replaceChildren(canvas, instructions, hint);
}

function draw() {
  calendar.classList.toggle("is-3d", view === "3d");
  viewport.classList.toggle("is-3d", view === "3d");
  calendar.setAttribute("role", view === "flat" ? "img" : "group");
  viewButtons.forEach(button => button.setAttribute("aria-pressed", String(button.dataset.view === view)));
  if (view === "3d") render3D(currentDays);
  else renderFlat(currentDays);
  viewport.scrollLeft = viewport.scrollWidth;
}

function render(days) {
  if (!Array.isArray(days) || days.length < 300 || days.some(day =>
    !Array.isArray(day) || !/^\d{4}-\d{2}-\d{2}$/.test(day[0]) ||
    !Number.isFinite(day[1]) || day[1] < 0 || !Number.isInteger(day[2]) || day[2] < 0 || day[2] > 4
  )) throw new Error("Calendário inválido");
  currentDays = days;
  const contributions = days.reduce((sum, day) => sum + day[1], 0);
  const from = new Date(days[0][0] + "T00:00:00Z");
  const to = new Date(days.at(-1)[0] + "T00:00:00Z");
  const range = dateFormat.formatRange ? dateFormat.formatRange(from, to) : `${dateFormat.format(from)} – ${dateFormat.format(to)}`;
  calendar.setAttribute("aria-label", `${formattedCount(contributions)} · ${range}`);
  total.textContent = formattedCount(contributions);
  status.hidden = true;
  viewSwitch.hidden = false;
  draw();
}

viewButtons.forEach(button => {
  button.addEventListener("click", () => {
    if (view === button.dataset.view) return;
    view = button.dataset.view;
    if (view === "flat" && pendingDays) {
      const updated = pendingDays;
      pendingDays = undefined;
      try { render(updated); return; } catch { /* Keep the current calendar. */ }
    }
    draw();
  });
});

document.addEventListener("portfolio:language", () => {
  updateFormatters();
  if (currentDays.length) render(currentDays);
});

async function readJson(url) {
  const response = await fetch(url, { signal: AbortSignal.timeout(8000) });
  if (!response.ok) throw new Error("Calendário indisponível");
  return response.json();
}

try {
  render(await readJson("./github-calendar.json"));
} catch {
  status.hidden = false;
}

try {
  const data = await readJson("https://github-contributions-api.jogruber.de/v4/lucasouzadev?y=last");
  const updated = data.contributions.map(({ date, count, level }) => [date, count, level]);
  if (view === "3d") pendingDays = updated;
  else render(updated);
} catch {
  // Keep the bundled profile snapshot if the live mirror is unavailable.
}

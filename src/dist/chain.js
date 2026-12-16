// Corrente 3D da página inicial (dez. 2026).
// Uma corrente de elos cromados atravessa a tela e cada pingente leva a uma página:
// a moeda com o retrato vai para "sobre", o celular para "projetos", o caderno
// para "diário" e o "oi!" para "contato". Os pingentes balançam como molas,
// seguem o mouse no computador e a inclinação do celular.
// Os links de verdade ficam no HTML (nav.charm-nav); este arquivo só desenha por cima.
import * as THREE from "three";
import { RoomEnvironment } from "three/addons/RoomEnvironment.js";
import { createChain } from "./chain-scene.js";

const stage = document.querySelector("#chain-stage");
const nav = document.querySelector(".charm-nav");
const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const coarse = window.matchMedia("(pointer: coarse)");
const debug = new URLSearchParams(location.search).has("debug");

function report(message) {
  if (!debug || !stage) return;
  const note = document.createElement("pre");
  note.className = "chain-error";
  note.textContent = message;
  stage.append(note);
}

let renderer = null;
try {
  renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance" });
} catch (error) {
  report("Sem WebGL: " + (error?.message || error));
}

if (renderer && stage && nav) {
  try {
    start();
  } catch (error) {
    // Se o 3D falhar, os links continuam como uma lista simples.
    document.documentElement.classList.remove("has-chain");
    renderer.domElement.remove();
    console.error(error);
    report(String(error?.stack || error));
  }
}

function start() {
  document.documentElement.classList.add("has-chain");
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.domElement.setAttribute("aria-hidden", "true");
  stage.prepend(renderer.domElement);

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  const key = new THREE.DirectionalLight(0xffffff, 1.6);
  key.position.set(-4, 6, 8);
  const rim = new THREE.DirectionalLight(0xbfd2ff, 0.9);
  rim.position.set(6, -2, -4);
  scene.add(key, rim);

  const camera = new THREE.PerspectiveCamera(26, 1, 0.1, 200);
  const root = new THREE.Group();
  scene.add(root);

  const base = new URL("./", import.meta.url);
  const links = [...nav.querySelectorAll("a[data-charm]")];
  const model = createChain({
    kinds: links.map(link => link.dataset.charm),
    avatarTexture: pixelTexture(new URL("images/dither/avatar.png", base).href),
    screenTexture: screenCanvas(new URL("images/dither/dialetto.png", base).href),
    coverTexture: coverCanvas(),
  });
  model.charms.forEach((charm, index) => { charm.link = links[index]; });
  root.add(model.chain);

  // ---------- Câmera e tamanho ----------
  function fit() {
    const width = stage.clientWidth;
    const height = stage.clientHeight;
    if (!width || !height) return;
    renderer.setSize(width, height, false);
    camera.aspect = width / height;
    const { x, y } = model.layouts[model.current()].bounds;
    const span = Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * 2;
    const distance = Math.max((y[1] - y[0]) / span, (x[1] - x[0]) / (span * camera.aspect)) * 1.04;
    camera.position.set(0, (y[0] + y[1]) / 2, distance);
    camera.lookAt(0, (y[0] + y[1]) / 2, 0);
    camera.updateProjectionMatrix();
  }
  function chooseLayout() {
    const aspect = stage.clientWidth / Math.max(stage.clientHeight, 1);
    model.layout(aspect < 0.85 ? "tall" : "wide");
    fit();
  }
  new ResizeObserver(chooseLayout).observe(stage);
  chooseLayout();

  // ---------- Mouse, toque e inclinação ----------
  const pointer = new THREE.Vector2();
  const look = { x: 0, y: 0, tx: 0, ty: 0 };
  const tilt = { x: 0, y: 0, baseBeta: null, lastX: 0 };
  const raycaster = new THREE.Raycaster();
  let hovered = null;
  let down = null;

  function hit(event) {
    const rect = renderer.domElement.getBoundingClientRect();
    pointer.set(((event.clientX - rect.left) / rect.width) * 2 - 1, -((event.clientY - rect.top) / rect.height) * 2 + 1);
    raycaster.setFromCamera(pointer, camera);
    const active = model.pendants.filter(p => p.charm);
    const found = raycaster.intersectObjects(active.flatMap(p => p.built.hits), false)[0];
    return found ? active.find(p => p.built.hits.includes(found.object)) : null;
  }

  function setHovered(next) {
    if (next === hovered) return;
    hovered = next;
    for (const p of model.pendants) p.charm?.link.classList.toggle("is-active", p === next);
    renderer.domElement.style.cursor = next ? "pointer" : "";
    if (next) next.vz += 0.9 * (Math.random() > 0.5 ? 1 : -1);
  }

  const canvas = renderer.domElement;
  canvas.addEventListener("pointermove", event => {
    const rect = canvas.getBoundingClientRect();
    look.tx = ((event.clientX - rect.left) / rect.width - 0.5) * 2;
    look.ty = ((event.clientY - rect.top) / rect.height - 0.5) * 2;
    if (down) {
      for (const p of model.pendants) p.vz += (event.movementX || 0) * 0.012;
      if (Math.hypot(event.clientX - down.x, event.clientY - down.y) > 8) down.moved = true;
    }
    if (event.pointerType === "mouse") {
      const found = hit(event);
      if (found) stage.classList.add("is-touched");
      setHovered(found);
    }
  });
  canvas.addEventListener("pointerleave", () => { setHovered(null); look.tx = 0; look.ty = 0; });
  canvas.addEventListener("pointerdown", event => {
    down = { x: event.clientX, y: event.clientY, moved: false, target: hit(event) };
    stage.classList.add("is-touched");
  });
  canvas.addEventListener("pointerup", event => {
    const start = down;
    down = null;
    if (!start || start.moved) return;
    const target = hit(event);
    if (target && target === start.target) {
      target.vz += 2.2;
      target.charm.link.classList.add("is-active");
      window.setTimeout(() => { window.location.href = target.charm.link.href; }, 220);
    } else {
      for (const p of model.pendants) p.vz += (Math.random() - 0.5) * 1.6;
      askTilt?.();
    }
  });

  // No iPhone o acesso à inclinação precisa de permissão. Em vez de um botão na tela,
  // ela é pedida no primeiro toque fora dos pingentes, para a tela inicial ficar limpa.
  let askTilt = null;
  function onOrientation(event) {
    if (event.gamma == null || event.beta == null) return;
    if (tilt.baseBeta == null) tilt.baseBeta = event.beta;
    tilt.x = THREE.MathUtils.clamp(event.gamma / 35, -1, 1);
    tilt.y = THREE.MathUtils.clamp((event.beta - tilt.baseBeta) / 35, -1, 1);
  }
  if (!reduceMotion.matches && "DeviceOrientationEvent" in window) {
    if (typeof DeviceOrientationEvent.requestPermission === "function") {
      if (coarse.matches) {
        askTilt = async () => {
          askTilt = null;
          try {
            if (await DeviceOrientationEvent.requestPermission() === "granted") {
              window.addEventListener("deviceorientation", onOrientation);
            }
          } catch { /* Sem permissão, a corrente segue o toque. */ }
        };
      }
    } else {
      window.addEventListener("deviceorientation", onOrientation);
    }
  }

  // ---------- Etiquetas: os links do HTML acompanham cada pingente ----------
  const projected = new THREE.Vector3();
  function placeLabels() {
    const width = stage.clientWidth;
    const height = stage.clientHeight;
    const pixelsPerUnit = height / (camera.position.z * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * 2);
    for (const p of model.pendants) {
      if (!p.charm) continue;
      p.built.group.localToWorld(projected.copy(p.built.center));
      projected.project(camera);
      const x = (projected.x * 0.5 + 0.5) * width;
      const y = (-projected.y * 0.5 + 0.5) * height + p.built.size * 0.5 * p.inner.scale.x * pixelsPerUnit + 10;
      p.charm.link.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px) translateX(-50%)`;
    }
  }

  // ---------- Laço de animação ----------
  const clock = new THREE.Clock();
  let running = true;
  document.addEventListener("visibilitychange", () => {
    running = !document.hidden;
    if (running) { clock.getDelta(); frame(); }
  });

  function frame() {
    if (!running) return;
    const dt = Math.min(clock.getDelta(), 1 / 30);
    const still = reduceMotion.matches;
    look.x += (look.tx + tilt.x * 1.2 - look.x) * Math.min(dt * 4, 1);
    look.y += (look.ty + tilt.y - look.y) * Math.min(dt * 4, 1);
    root.rotation.y = still ? 0 : look.x * 0.22;
    root.rotation.x = still ? 0 : look.y * 0.1;
    const kick = (tilt.x - tilt.lastX) * 6;
    tilt.lastX = tilt.x;
    model.step(dt, clock.elapsedTime, { tiltX: tilt.x, tiltY: tilt.y, lookX: look.x, kick, still, hovered });
    renderer.render(scene, camera);
    placeLabels();
    requestAnimationFrame(frame);
  }
  frame();
  stage.classList.add("is-ready");
}

// ---------- Texturas ----------
function pixelTexture(url) {
  const texture = new THREE.TextureLoader().load(url);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.magFilter = THREE.NearestFilter;
  texture.minFilter = THREE.LinearFilter;
  texture.generateMipmaps = false;
  return texture;
}

// Tela do celular: o Dialetto em dithering, recortado na vertical.
function screenCanvas(url) {
  const canvas = document.createElement("canvas");
  canvas.width = 512;
  canvas.height = 1024;
  const context = canvas.getContext("2d");
  context.fillStyle = "#1d2bd8";
  context.fillRect(0, 0, 512, 1024);
  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  const image = new Image();
  image.onload = () => {
    context.imageSmoothingEnabled = false;
    const side = Math.min(image.width, image.height);
    const crop = side * 0.5;
    context.drawImage(image, (image.width - crop) / 2, 0, crop, side, 0, 0, 512, 1024);
    texture.needsUpdate = true;
  };
  image.src = url;
  return texture;
}

// Capa do caderno: a estrela vermelha do Monologue e a palavra "diário".
function coverCanvas() {
  const canvas = document.createElement("canvas");
  canvas.width = 512;
  canvas.height = 604;
  const context = canvas.getContext("2d");
  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  function paint() {
    context.clearRect(0, 0, 512, 604);
    context.fillStyle = "#f1ebdd";
    roundRect(context, 0, 0, 512, 604, 28);
    context.fill();
    context.fillStyle = "#c72a20";
    star(context, 256, 250, 150, 66, 9);
    context.fillStyle = "#1b1b1d";
    context.font = "700 74px 'Inter Tight', system-ui, sans-serif";
    context.textAlign = "center";
    context.fillText("diário", 256, 530);
    texture.needsUpdate = true;
  }
  paint();
  document.fonts?.load("700 74px 'Inter Tight'").then(paint).catch(() => {});
  return texture;
}

function roundRect(context, x, y, w, h, r) {
  context.beginPath();
  context.moveTo(x + r, y);
  context.arcTo(x + w, y, x + w, y + h, r);
  context.arcTo(x + w, y + h, x, y + h, r);
  context.arcTo(x, y + h, x, y, r);
  context.arcTo(x, y, x + w, y, r);
  context.closePath();
}

function star(context, cx, cy, outer, inner, points) {
  context.beginPath();
  for (let i = 0; i < points * 2; i += 1) {
    const radius = i % 2 ? inner : outer;
    const angle = (Math.PI * i) / points - Math.PI / 2;
    context.lineTo(cx + Math.cos(angle) * radius, cy + Math.sin(angle) * radius);
  }
  context.closePath();
  context.fill();
}

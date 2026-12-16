// Corrente 3D da página inicial (dez. 2026).
// Uma corrente de elos cromados atravessa a tela e cada pingente leva a uma página:
// a moeda com o retrato vai para "sobre", o celular para "projetos", o caderno
// para "diário" e o "oi!" para "contato". Os pingentes balançam como molas,
// seguem o mouse no computador e a inclinação do celular.
// Os links de verdade ficam no HTML (nav.charm-nav); este arquivo só desenha por cima.
import * as THREE from "three";
import { RoomEnvironment } from "three/addons/RoomEnvironment.js";
import { RoundedBoxGeometry } from "three/addons/RoundedBoxGeometry.js";

const stage = document.querySelector("#chain-stage");
const nav = document.querySelector(".charm-nav");
const tiltButton = document.querySelector(".tilt-button");
const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const coarse = window.matchMedia("(pointer: coarse)");

let renderer;
try {
  renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance" });
} catch {
  renderer = null;
}

if (renderer && stage && nav) {
  try {
    start();
  } catch (error) {
    // Se o 3D falhar, os links continuam como uma lista simples.
    document.documentElement.classList.remove("has-chain");
    renderer.domElement.remove();
    console.error(error);
    if (new URLSearchParams(location.search).has("debug")) {
      const note = document.createElement("pre");
      note.className = "chain-error";
      note.textContent = String(error && error.stack || error);
      stage.append(note);
    }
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
  scene.add(key);
  const rim = new THREE.DirectionalLight(0xbfd2ff, 0.9);
  rim.position.set(6, -2, -4);
  scene.add(rim);

  const camera = new THREE.PerspectiveCamera(26, 1, 0.1, 200);
  const root = new THREE.Group();
  scene.add(root);

  // Materiais e geometrias reaproveitados por todos os elos.
  const mat = {
    chrome: new THREE.MeshStandardMaterial({ color: 0xdadbe0, metalness: 1, roughness: 0.16 }),
    graphite: new THREE.MeshPhysicalMaterial({ color: 0x2c2e33, metalness: 0.75, roughness: 0.28, clearcoat: 1, clearcoatRoughness: 0.1 }),
    red: new THREE.MeshPhysicalMaterial({ color: 0xe2321c, metalness: 0.55, roughness: 0.26, clearcoat: 0.9, clearcoatRoughness: 0.12 }),
    leather: new THREE.MeshPhysicalMaterial({ color: 0xc72a20, metalness: 0, roughness: 0.55, clearcoat: 0.35, clearcoatRoughness: 0.4 }),
    paper: new THREE.MeshStandardMaterial({ color: 0xf1ebdd, metalness: 0, roughness: 0.85 }),
    band: new THREE.MeshStandardMaterial({ color: 0x18181a, metalness: 0, roughness: 0.6 }),
    puffy: new THREE.MeshPhysicalMaterial({ color: 0xf4f2ee, metalness: 0.05, roughness: 0.22, clearcoat: 1, clearcoatRoughness: 0.06 }),
  };
  const linkGeo = new THREE.TubeGeometry(stadium(0.17, 0.19), 72, 0.064, 14, true);
  const ringGeo = new THREE.TorusGeometry(0.14, 0.04, 12, 32);
  const PITCH = 0.56;
  const SMALL = 0.56;
  const SMALL_PITCH = PITCH * SMALL;

  const loader = new THREE.TextureLoader();
  function pixelTexture(url) {
    const texture = loader.load(url);
    texture.colorSpace = THREE.SRGBColorSpace;
    texture.magFilter = THREE.NearestFilter;
    texture.minFilter = THREE.LinearFilter;
    texture.generateMipmaps = false;
    return texture;
  }
  const base = new URL("./", import.meta.url);
  const avatarTexture = pixelTexture(new URL("images/dither/avatar.png", base).href);
  const screenTexture = screenCanvas(new URL("images/dither/dialetto.png", base).href);
  const coverTexture = coverCanvas();

  // Cada pingente vem de um link do HTML; data-charm diz qual modelo desenhar.
  const builders = { coin: buildCoin, phone: buildPhone, notebook: buildNotebook, hello: buildHello };
  const links = [...nav.querySelectorAll("a[data-charm]")];
  const charms = links.map(link => {
    const built = builders[link.dataset.charm]();
    built.link = link;
    return built;
  });

  // Duas composições: larga para computador e paisagem, em U para celular em pé.
  const layouts = {
    wide: {
      a: [-7.4, 3.9, -0.6], c: [0.2, -0.9, 0.9], b: [7.0, 4.4, -0.6],
      clip: { u: 0.17 }, scale: 1,
      charms: [{ u: 0.31, drop: 2 }, { u: 0.46, drop: 1 }, { u: 0.62, drop: 3 }, { u: 0.78, drop: 1 }],
      bounds: { x: [-5.6, 5.6], y: [-3.9, 2.4] },
    },
    tall: {
      a: [-3.3, 5.6, -0.6], c: [0, -2.6, 0.8], b: [3.4, 5.9, -0.6],
      clip: { u: 0.12 }, scale: 0.82,
      charms: [{ u: 0.3, drop: 1 }, { u: 0.44, drop: 5 }, { u: 0.6, drop: 1 }, { u: 0.75, drop: 5 }],
      bounds: { x: [-2.65, 2.65], y: [-5.4, 3.4] },
    },
  };

  const chain = new THREE.Group();
  root.add(chain);
  const clip = buildCarabiner();
  let layoutName = "";
  const pendants = [];

  function layout(name) {
    if (name === layoutName) return;
    layoutName = name;
    const spec = layouts[name];
    chain.clear();
    pendants.length = 0;

    const curve = new THREE.QuadraticBezierCurve3(v(spec.a), v(spec.c), v(spec.b));
    const length = curve.getLength();
    const count = Math.floor(length / PITCH);
    const centers = [];
    for (let i = 0; i <= count; i += 1) {
      const u = (i * PITCH) / length;
      const point = curve.getPointAt(u);
      const tangent = curve.getTangentAt(u);
      const link = new THREE.Mesh(linkGeo, mat.chrome);
      link.position.copy(point);
      orientLink(link, tangent, i % 2 ? Math.PI / 2 + 0.25 : 0.25);
      chain.add(link);
      centers.push({ u, point, odd: i % 2 === 1 });
    }

    // Prende cada pingente no elo deitado mais perto da posição pedida.
    function anchorAt(u) {
      let best = centers[0];
      for (const center of centers) {
        if (center.odd) continue;
        if (Math.abs(center.u - u) < Math.abs(best.u - u) || best.odd) best = center;
      }
      return best.point;
    }

    pendant(anchorAt(spec.clip.u), clip, 0, spec.scale, null);
    charms.forEach((charm, index) => {
      const item = spec.charms[index] || spec.charms[spec.charms.length - 1];
      pendant(anchorAt(item.u), charm, item.drop, spec.scale, charm);
    });
    fit();
  }

  // Um pingente: ponto de giro no elo, uma correntinha vertical e o modelo na ponta.
  function pendant(anchor, built, drop, scale, charm) {
    const pivot = new THREE.Group();
    pivot.position.copy(anchor).add(new THREE.Vector3(0, -0.14, 0));
    pivot.rotation.order = "ZXY";
    chain.add(pivot);
    const inner = new THREE.Group();
    inner.scale.setScalar(scale);
    pivot.add(inner);
    let y = -0.06;
    for (let i = 0; i < drop; i += 1) {
      const link = new THREE.Mesh(linkGeo, mat.chrome);
      link.scale.setScalar(SMALL);
      link.rotation.set(0, i % 2 ? 0 : Math.PI / 2, Math.PI / 2);
      link.position.y = y - SMALL_PITCH / 2;
      inner.add(link);
      y -= SMALL_PITCH;
    }
    const ring = new THREE.Mesh(ringGeo, mat.chrome);
    ring.rotation.y = drop % 2 ? Math.PI / 2 : 0;
    ring.position.y = y - 0.08;
    inner.add(ring);
    built.group.position.y = y - 0.16;
    inner.add(built.group);
    const state = {
      pivot, built, charm,
      ax: 0, az: 0, vx: 0, vz: 0,
      seed: Math.random() * 10,
      hover: 0,
      inner,
    };
    pendants.push(state);
    return state;
  }

  // ---------- Modelos ----------
  function buildCoin() {
    const group = new THREE.Group();
    const radius = 0.86;
    const body = new THREE.Mesh(new THREE.CylinderGeometry(radius, radius, 0.16, 64), mat.chrome);
    body.rotation.x = Math.PI / 2;
    const face = new THREE.Mesh(
      new THREE.CircleGeometry(radius * 0.86, 64),
      new THREE.MeshPhysicalMaterial({ map: avatarTexture, roughness: 0.42, metalness: 0.1, clearcoat: 1, clearcoatRoughness: 0.05 }),
    );
    face.position.z = 0.085;
    const bezel = new THREE.Mesh(new THREE.TorusGeometry(radius * 0.93, 0.07, 16, 96), mat.chrome);
    bezel.position.z = 0.07;
    const bail = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.05, 12, 32), mat.chrome);
    bail.rotation.y = Math.PI / 2;
    bail.position.y = radius + 0.1;
    const holder = new THREE.Group();
    holder.add(body, face, bezel, bail);
    holder.position.y = -(radius + 0.22);
    group.add(holder);
    return { group, center: new THREE.Vector3(0, -(radius + 0.22), 0), hits: [body, face, bezel], size: radius * 2.3 };
  }

  function buildPhone() {
    const group = new THREE.Group();
    const w = 1.12, h = 2.22, d = 0.17;
    const body = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 6, 0.17), mat.graphite);
    const screenGeo = roundedPlane(w - 0.1, h - 0.1, 0.13);
    const screen = new THREE.Mesh(screenGeo, new THREE.MeshPhysicalMaterial({
      color: 0x000000, emissive: 0xffffff, emissiveMap: screenTexture, emissiveIntensity: 0.95,
      roughness: 0.08, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.02,
    }));
    screen.position.z = d / 2 + 0.002;
    const island = new THREE.Mesh(new RoundedBoxGeometry(0.3, 0.08, 0.01, 2, 0.04), mat.band);
    island.position.set(0, h / 2 - 0.14, d / 2 + 0.006);
    const buttons = new THREE.Mesh(new RoundedBoxGeometry(0.04, 0.32, 0.06, 2, 0.02), mat.graphite);
    buttons.position.set(w / 2 + 0.01, 0.45, 0);
    const loop = new THREE.Mesh(new THREE.TorusGeometry(0.13, 0.045, 12, 32), mat.chrome);
    loop.rotation.y = Math.PI / 2;
    loop.position.y = h / 2 + 0.07;
    const holder = new THREE.Group();
    holder.add(body, screen, island, buttons, loop);
    holder.position.y = -(h / 2 + 0.2);
    holder.rotation.y = -0.12;
    group.add(holder);
    return { group, center: new THREE.Vector3(0, -(h / 2 + 0.2), 0), hits: [body, screen], size: h * 1.1 };
  }

  function buildNotebook() {
    const group = new THREE.Group();
    const w = 1.36, h = 1.78;
    const pages = new THREE.Mesh(new RoundedBoxGeometry(w - 0.08, h - 0.1, 0.24, 2, 0.03), mat.paper);
    const front = new THREE.Mesh(new RoundedBoxGeometry(w, h, 0.05, 3, 0.022), mat.leather);
    front.position.z = 0.145;
    const back = front.clone();
    back.position.z = -0.145;
    const spine = new THREE.Mesh(new RoundedBoxGeometry(0.1, h, 0.34, 3, 0.04), mat.leather);
    spine.position.x = -w / 2 + 0.03;
    const label = new THREE.Mesh(
      new THREE.PlaneGeometry(w - 0.3, (w - 0.3) * 1.18),
      new THREE.MeshStandardMaterial({ map: coverTexture, roughness: 0.7, transparent: true }),
    );
    label.position.set(0.04, 0.04, 0.172);
    const strap = new THREE.Mesh(new THREE.BoxGeometry(0.07, h + 0.02, 0.36), mat.band);
    strap.position.x = w / 2 - 0.2;
    const loop = new THREE.Mesh(new THREE.TorusGeometry(0.13, 0.045, 12, 32), mat.chrome);
    loop.rotation.y = Math.PI / 2;
    loop.position.set(0, h / 2 + 0.08, 0);
    const holder = new THREE.Group();
    holder.add(pages, front, back, spine, label, strap, loop);
    holder.position.y = -(h / 2 + 0.2);
    holder.rotation.y = 0.18;
    group.add(holder);
    return { group, center: new THREE.Vector3(0, -(h / 2 + 0.2), 0), hits: [pages, front, label, spine], size: h * 1.1 };
  }

  // "oi!" inflado, feito de toro, cápsulas e esferas, sem fonte 3D.
  function buildHello() {
    const group = new THREE.Group();
    const o = new THREE.Mesh(new THREE.TorusGeometry(0.4, 0.21, 28, 56), mat.puffy);
    o.position.set(-0.72, -0.58, 0);
    o.scale.set(1, 1.08, 1);
    const iStem = new THREE.Mesh(new THREE.CapsuleGeometry(0.19, 0.5, 10, 24), mat.puffy);
    iStem.position.set(0.18, -0.66, 0);
    const iDot = new THREE.Mesh(new THREE.SphereGeometry(0.2, 32, 24), mat.puffy);
    iDot.position.set(0.18, 0.02, 0);
    const bang = new THREE.Mesh(new THREE.CapsuleGeometry(0.19, 0.62, 10, 24), mat.puffy);
    bang.position.set(0.74, -0.42, 0);
    bang.rotation.z = -0.08;
    const bangDot = new THREE.Mesh(new THREE.SphereGeometry(0.2, 32, 24), mat.puffy);
    bangDot.position.set(0.78, -1.08, 0);
    const word = new THREE.Group();
    word.add(o, iStem, iDot, bang, bangDot);
    word.rotation.z = -0.1;
    word.position.y = -0.3;
    const holder = new THREE.Group();
    holder.add(word);
    group.add(holder);
    return { group, center: new THREE.Vector3(0, -0.9, 0), hits: [o, iStem, iDot, bang, bangDot], size: 1.9 };
  }

  function buildCarabiner() {
    const group = new THREE.Group();
    const points = [
      [0, 0.1], [0.32, 0.02], [0.52, -0.3], [0.56, -1.1], [0.46, -1.68], [0.18, -1.92],
      [-0.16, -1.9], [-0.38, -1.62], [-0.42, -0.9], [-0.36, -0.3], [-0.24, 0.02],
    ].map(([x, y]) => new THREE.Vector3(x, y, 0));
    const curve = new THREE.CatmullRomCurve3(points, true, "centripetal");
    const loop = new THREE.Mesh(new THREE.TubeGeometry(curve, 160, 0.1, 16, true), mat.red);
    const gate = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 1.05, 16), mat.chrome);
    gate.position.set(-0.3, -0.98, 0.02);
    gate.rotation.z = 0.06;
    const pin = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.075, 0.16, 16), mat.graphite);
    pin.position.set(-0.34, -0.42, 0.02);
    const holder = new THREE.Group();
    holder.add(loop, gate, pin);
    holder.rotation.z = 0.32;
    holder.position.y = 0.12;
    group.add(holder);
    group.rotation.y = 0.4;
    return { group, center: new THREE.Vector3(0, -1, 0), hits: [], size: 2 };
  }

  // ---------- Texturas ----------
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

  function coverCanvas() {
    const canvas = document.createElement("canvas");
    canvas.width = 512;
    canvas.height = 604;
    const context = canvas.getContext("2d");
    context.fillStyle = "#f1ebdd";
    roundRect(context, 0, 0, 512, 604, 28);
    context.fill();
    context.fillStyle = "#c72a20";
    star(context, 256, 250, 150, 66, 9);
    context.fillStyle = "#1b1b1d";
    context.font = "700 74px 'Inter Tight', system-ui, sans-serif";
    context.textAlign = "center";
    context.fillText("diário", 256, 530);
    const texture = new THREE.CanvasTexture(canvas);
    texture.colorSpace = THREE.SRGBColorSpace;
    document.fonts?.load("700 74px 'Inter Tight'").then(() => {
      context.fillStyle = "#f1ebdd";
      context.fillRect(40, 450, 432, 120);
      context.fillStyle = "#1b1b1d";
      context.fillText("diário", 256, 530);
      texture.needsUpdate = true;
    }).catch(() => {});
    return texture;
  }

  // ---------- Câmera, tamanho e movimento ----------
  function fit() {
    const width = stage.clientWidth;
    const height = stage.clientHeight;
    if (!width || !height) return;
    renderer.setSize(width, height, false);
    camera.aspect = width / height;
    const { x, y } = layouts[layoutName].bounds;
    const span = Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * 2;
    const distance = Math.max((y[1] - y[0]) / span, (x[1] - x[0]) / (span * camera.aspect)) * 1.04;
    camera.position.set(0, (y[0] + y[1]) / 2, distance);
    camera.lookAt(0, (y[0] + y[1]) / 2, 0);
    camera.updateProjectionMatrix();
  }

  function chooseLayout() {
    const aspect = stage.clientWidth / Math.max(stage.clientHeight, 1);
    layout(aspect < 0.85 ? "tall" : "wide");
    fit();
  }
  new ResizeObserver(chooseLayout).observe(stage);
  chooseLayout();

  const pointer = new THREE.Vector2(0, 0);
  const look = { x: 0, y: 0, tx: 0, ty: 0 };
  const tilt = { x: 0, y: 0, baseBeta: null, lastX: 0 };
  const raycaster = new THREE.Raycaster();
  let hovered = null;
  let down = null;

  function hit(event) {
    const rect = renderer.domElement.getBoundingClientRect();
    pointer.set(((event.clientX - rect.left) / rect.width) * 2 - 1, -((event.clientY - rect.top) / rect.height) * 2 + 1);
    raycaster.setFromCamera(pointer, camera);
    const meshes = pendants.filter(p => p.charm).flatMap(p => p.built.hits);
    const found = raycaster.intersectObjects(meshes, false)[0];
    if (!found) return null;
    return pendants.find(p => p.charm && p.built.hits.includes(found.object)) || null;
  }

  function setHovered(next) {
    if (next === hovered) return;
    hovered = next;
    for (const p of pendants) p.charm?.link.classList.toggle("is-active", p === next);
    renderer.domElement.style.cursor = next ? "pointer" : "";
    if (next) next.vz += 0.9 * (Math.random() > 0.5 ? 1 : -1);
  }

  renderer.domElement.addEventListener("pointermove", event => {
    const rect = renderer.domElement.getBoundingClientRect();
    look.tx = ((event.clientX - rect.left) / rect.width - 0.5) * 2;
    look.ty = ((event.clientY - rect.top) / rect.height - 0.5) * 2;
    if (down) {
      const dx = event.clientX - down.x;
      for (const p of pendants) p.vz += (event.movementX || 0) * 0.012;
      if (Math.abs(dx) > 6) down.moved = true;
    }
    if (event.pointerType === "mouse") setHovered(hit(event));
  });
  renderer.domElement.addEventListener("pointerleave", () => { setHovered(null); look.tx = 0; look.ty = 0; });
  renderer.domElement.addEventListener("pointerdown", event => {
    down = { x: event.clientX, y: event.clientY, moved: false, target: hit(event) };
  });
  renderer.domElement.addEventListener("pointerup", event => {
    const start = down;
    down = null;
    if (!start || start.moved) return;
    const target = hit(event);
    if (target && target === start.target) {
      target.vz += 2.2;
      target.charm.link.classList.add("is-active");
      window.setTimeout(() => { window.location.href = target.charm.link.href; }, 220);
    }
  });

  // Inclinação do celular. No iPhone precisa de permissão, pedida pelo botão.
  function onOrientation(event) {
    if (event.gamma == null || event.beta == null) return;
    if (tilt.baseBeta == null) tilt.baseBeta = event.beta;
    tilt.x = THREE.MathUtils.clamp(event.gamma / 35, -1, 1);
    tilt.y = THREE.MathUtils.clamp((event.beta - tilt.baseBeta) / 35, -1, 1);
  }
  if (!reduceMotion.matches && "DeviceOrientationEvent" in window) {
    const ask = typeof DeviceOrientationEvent.requestPermission === "function";
    if (ask && coarse.matches && tiltButton) {
      tiltButton.hidden = false;
      tiltButton.addEventListener("click", async () => {
        try {
          if (await DeviceOrientationEvent.requestPermission() === "granted") {
            window.addEventListener("deviceorientation", onOrientation);
          }
        } catch { /* Sem permissão, a corrente segue o toque. */ }
        tiltButton.hidden = true;
      });
    } else if (!ask) {
      window.addEventListener("deviceorientation", onOrientation);
    }
  }

  // Etiquetas: os links do HTML acompanham a posição de cada pingente.
  const projected = new THREE.Vector3();
  function placeLabels() {
    const width = stage.clientWidth;
    const height = stage.clientHeight;
    for (const p of pendants) {
      if (!p.charm) continue;
      p.built.group.localToWorld(projected.copy(p.built.center));
      projected.project(camera);
      const x = (projected.x * 0.5 + 0.5) * width;
      const y = (-projected.y * 0.5 + 0.5) * height;
      const below = (p.built.size * 0.5 * p.inner.scale.x * height) / (camera.position.z * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * 2);
      p.charm.link.style.transform = `translate(${x.toFixed(1)}px, ${(y + below + 10).toFixed(1)}px) translateX(-50%)`;
    }
  }

  const clock = new THREE.Clock();
  let running = true;
  document.addEventListener("visibilitychange", () => {
    running = !document.hidden;
    if (running) { clock.getDelta(); frame(); }
  });

  function frame() {
    if (!running) return;
    const dt = Math.min(clock.getDelta(), 1 / 30);
    const time = clock.elapsedTime;
    const still = reduceMotion.matches;

    look.x += (look.tx + tilt.x * 1.2 - look.x) * Math.min(dt * 4, 1);
    look.y += (look.ty + tilt.y - look.y) * Math.min(dt * 4, 1);
    root.rotation.y = still ? 0 : look.x * 0.22;
    root.rotation.x = still ? 0 : look.y * 0.1;

    const tiltKick = (tilt.x - tilt.lastX) * 6;
    tilt.lastX = tilt.x;
    for (const p of pendants) {
      const grow = p === hovered ? 1 : 0;
      p.hover += (grow - p.hover) * Math.min(dt * 10, 1);
      p.built.group.scale.setScalar(1 + p.hover * 0.06);
      if (still) { p.pivot.rotation.set(0, 0, 0); continue; }
      const idle = Math.sin(time * 0.9 + p.seed) * 0.03;
      const targetZ = tilt.x * 0.5 - look.x * 0.08 + idle;
      const targetX = tilt.y * 0.25 + Math.cos(time * 0.7 + p.seed) * 0.02;
      p.vz += (-(p.az - targetZ) * 16 - p.vz * 1.9) * dt + tiltKick * dt * 8;
      p.vx += (-(p.ax - targetX) * 14 - p.vx * 2.2) * dt;
      p.az += p.vz * dt;
      p.ax += p.vx * dt;
      p.az = THREE.MathUtils.clamp(p.az, -0.9, 0.9);
      p.pivot.rotation.z = p.az;
      p.pivot.rotation.x = p.ax;
    }

    renderer.render(scene, camera);
    placeLabels();
    requestAnimationFrame(frame);
  }
  frame();
  stage.classList.add("is-ready");
}

// ---------- Ajudantes ----------
function v([x, y, z]) {
  return new THREE.Vector3(x, y, z);
}

// Elo em forma de estádio (dois semicírculos ligados por retas), deitado no plano XY.
function stadium(half, radius) {
  class Stadium extends THREE.Curve {
    getPoint(t, target = new THREE.Vector3()) {
      const total = 4 * half + 2 * Math.PI * radius;
      let d = t * total;
      if (d < 2 * half) return target.set(-half + d, -radius, 0);
      d -= 2 * half;
      if (d < Math.PI * radius) {
        const a = -Math.PI / 2 + d / radius;
        return target.set(half + radius * Math.cos(a), radius * Math.sin(a), 0);
      }
      d -= Math.PI * radius;
      if (d < 2 * half) return target.set(half - d, radius, 0);
      d -= 2 * half;
      const a = Math.PI / 2 + d / radius;
      return target.set(-half + radius * Math.cos(a), radius * Math.sin(a), 0);
    }
  }
  return new Stadium();
}

const X = new THREE.Vector3(1, 0, 0);
function orientLink(mesh, tangent, roll) {
  mesh.quaternion.setFromUnitVectors(X, tangent.clone().normalize());
  mesh.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(X, roll));
}

function roundedPlane(w, h, r) {
  const shape = new THREE.Shape();
  const x = -w / 2, y = -h / 2;
  shape.moveTo(x + r, y);
  shape.lineTo(x + w - r, y);
  shape.quadraticCurveTo(x + w, y, x + w, y + r);
  shape.lineTo(x + w, y + h - r);
  shape.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  shape.lineTo(x + r, y + h);
  shape.quadraticCurveTo(x, y + h, x, y + h - r);
  shape.lineTo(x, y + r);
  shape.quadraticCurveTo(x, y, x + r, y);
  const geometry = new THREE.ShapeGeometry(shape, 8);
  const position = geometry.attributes.position;
  const uv = geometry.attributes.uv;
  for (let i = 0; i < position.count; i += 1) {
    uv.setXY(i, (position.getX(i) - x) / w, (position.getY(i) - y) / h);
  }
  return geometry;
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

// Corrente 3D sem DOM: elos, pingentes, composições e a física das molas.
// chain.js cuida da tela; este arquivo também roda no Node para testar a composição.
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/addons/RoundedBoxGeometry.js";

export function createChain({ kinds, avatarTexture = null, screenTexture = null, coverTexture = null }) {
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

  const builders = { coin: buildCoin, phone: buildPhone, notebook: buildNotebook, hello: buildHello };
  const charms = kinds.map(kind => builders[kind]());

  // Duas composições: larga para computador e paisagem, em U para celular em pé.
  // x é onde cada pingente fica pendurado; drop é quantos elos pequenos ele tem.
  const layouts = {
    // Computador: a corrente ocupa o meio da tela, com bastante espaço vazio em volta.
    wide: {
      a: [-5.6, 3.0, -0.6], c: [0, -0.4, 0.8], b: [5.6, 3.3, -0.6],
      clip: { x: -3.9 }, scale: 0.9,
      charms: [{ x: -2.6, drop: 2 }, { x: -0.9, drop: 1 }, { x: 0.9, drop: 2 }, { x: 2.95, drop: 1 }],
      bounds: { x: [-8.2, 8.2], y: [-4.2, 4.6] },
    },
    // Celular em pé: a corrente atravessa a tela de lado a lado, os pingentes ficam pequenos
    // e pendurados quase direto nela, como chaveiros.
    tall: {
      a: [-4.6, 2.6, -0.6], c: [0, -0.2, 0.8], b: [4.6, 2.9, -0.6],
      clip: { x: -3.2 }, scale: 0.62,
      charms: [{ x: -1.55, drop: 1 }, { x: 0.0, drop: 2 }, { x: 1.2, drop: 1 }, { x: 2.6, drop: 2 }],
      bounds: { x: [-3.9, 3.9], y: [-5.6, 6.4] },
    },
  };

  const chain = new THREE.Group();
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

    // Prende cada pingente no elo mais perto da posição pedida.
    function anchorAt(x) {
      let best = null;
      for (const center of centers) {
        if (!best || Math.abs(center.point.x - x) < Math.abs(best.point.x - x)) best = center;
      }
      return best.point;
    }

    pendant(anchorAt(spec.clip.x), clip, 0, spec.scale, null);
    charms.forEach((charm, index) => {
      const item = spec.charms[index] || spec.charms[spec.charms.length - 1];
      pendant(anchorAt(item.x), charm, item.drop, spec.scale, charm);
    });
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
    word.scale.setScalar(0.85);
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


  // Um passo da física: os pingentes procuram a "gravidade" dada pela inclinação e pelo mouse.
  function step(dt, time, input) {
    const { tiltX = 0, tiltY = 0, lookX = 0, kick = 0, still = false, hovered = null } = input;
    for (const p of pendants) {
      const grow = p === hovered ? 1 : 0;
      p.hover += (grow - p.hover) * Math.min(dt * 10, 1);
      p.built.group.scale.setScalar(1 + p.hover * 0.06);
      if (still) { p.pivot.rotation.set(0, 0, 0); continue; }
      const idle = Math.sin(time * 0.9 + p.seed) * 0.03;
      const targetZ = tiltX * 0.5 - lookX * 0.08 + idle;
      const targetX = tiltY * 0.25 + Math.cos(time * 0.7 + p.seed) * 0.02;
      p.vz += (-(p.az - targetZ) * 16 - p.vz * 1.9) * dt + kick * dt * 8;
      p.vx += (-(p.ax - targetX) * 14 - p.vx * 2.2) * dt;
      p.az += p.vz * dt;
      p.ax += p.vx * dt;
      p.az = THREE.MathUtils.clamp(p.az, -0.9, 0.9);
      p.pivot.rotation.z = p.az;
      p.pivot.rotation.x = p.ax;
    }
  }

  return { chain, charms, pendants, layouts, layout, step, current: () => layoutName };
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

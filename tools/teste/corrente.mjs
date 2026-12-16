// Confere a composição da corrente sem navegador: cada pingente cabe na tela e
// nenhum encosta no outro. Rode: node --import ./tools/teste/register.mjs tools/teste/corrente.mjs
import * as THREE from "three";
import { createChain } from "../../src/dist/chain-scene.js";

const kinds = ["coin", "phone", "notebook", "hello"];
const model = createChain({ kinds });
let failures = 0;
for (const name of Object.keys(model.layouts)) {
  model.layout(name);
  model.chain.updateMatrixWorld(true);
  const bounds = model.layouts[name].bounds;
  const boxes = model.pendants.map(p => new THREE.Box3().setFromObject(p.built.group));
  const labels = ["clip", ...kinds];
  console.log(`\n${name}: fit x ${bounds.x} y ${bounds.y}`);
  boxes.forEach((b, i) => {
    const out = b.min.x < bounds.x[0] || b.max.x > bounds.x[1] || b.min.y < bounds.y[0] || b.max.y > bounds.y[1];
    console.log(`  ${labels[i].padEnd(9)} x ${b.min.x.toFixed(2)}..${b.max.x.toFixed(2)}  y ${b.min.y.toFixed(2)}..${b.max.y.toFixed(2)}${out ? "  FORA" : ""}`);
    if (out && i > 0) failures += 1;
  });
  for (let i = 1; i < boxes.length; i += 1) {
    for (let j = i + 1; j < boxes.length; j += 1) {
      const a = boxes[i].clone(), b = boxes[j].clone();
      a.min.z = b.min.z = -9; a.max.z = b.max.z = 9;
      if (a.intersectsBox(b)) { console.log(`  encostam: ${labels[i]} e ${labels[j]}`); failures += 1; }
    }
  }
  // Física: depois de 4 s parados, os pingentes voltam perto de zero.
  for (let t = 0; t < 4; t += 1 / 60) model.step(1 / 60, t, {});
  const rest = Math.max(...model.pendants.map(p => Math.abs(p.az)));
  console.log(`  maior ângulo em repouso: ${rest.toFixed(3)} rad`);
}
console.log(failures ? `\n${failures} problema(s)` : "\nok");
process.exitCode = failures ? 1 : 0;

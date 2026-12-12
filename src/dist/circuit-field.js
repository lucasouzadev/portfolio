const canvas = document.querySelector("#circuit-field");
const context = canvas.getContext("2d");

if (context) {
  const stage = canvas.parentElement;
  const { width, height } = canvas;
  const pixel = 4;
  const grass = ["#314831", "#405234", "#4b5835", "#536239", "#384d33", "#5a6237"];
  const water = ["#285556", "#306260", "#38706a", "#487d72"];
  const gravel = ["#715b43", "#80684a", "#917755", "#a18a62"];
  const blades = ["#fd6847", "#ffad59", "#a6d479", "#60c99b", "#f3cc7e"];

  // Coordinates are stable across reloads, so paths and plants stay in place.
  function grain(x, y) {
    const value = Math.sin(x * 127.1 + y * 311.7) * 43758.5453;
    return value - Math.floor(value);
  }

  function pathCenter(x) {
    return 232 - x * 0.13 + 36 * Math.sin(x / 168);
  }

  function shore(x) {
    return 257 + 21 * Math.sin(x / 75) + x * 0.14;
  }

  function choose(colors, value) {
    return colors[Math.min(colors.length - 1, Math.floor(value * colors.length))];
  }

  function drawGround() {
    for (let y = 0; y < height; y += pixel) {
      for (let x = 0; x < width; x += pixel) {
        const texture = grain(x, y);
        const patch = (Math.sin(x / 57) * Math.cos(y / 44) + 1) / 2;
        const coast = y - shore(x) + texture * 5;
        const trail = Math.abs(y - pathCenter(x)) + texture * 5;
        let color = choose(grass, patch * 0.55 + texture * 0.45);
        if (coast > 0) {
          color = choose(water, (texture + (Math.sin(y / 3 + x / 23) + 1) / 2) / 2);
          if (coast < 8) color = texture > 0.45 ? "#a8b89b" : "#637c6a";
        } else if (coast > -11) {
          color = choose(gravel, texture);
        } else if (trail < 15) {
          color = choose(gravel, texture);
        } else if (trail < 18) {
          color = texture < 0.45 ? "#b8a271" : "#51513a";
        } else if (texture > 0.985) {
          color = "#b3ae64";
        }
        context.fillStyle = color;
        context.fillRect(x, y, pixel, pixel);
      }
    }
  }

  function drawCopse(x, y, radius) {
    const shades = ["#35412b", "#626034", "#817342", "#9b8145", "#b59556"];
    for (let dy = -radius; dy <= radius; dy += pixel) {
      for (let dx = -radius; dx <= radius; dx += pixel) {
        const noise = grain(x + dx, y + dy);
        if (Math.hypot(dx, dy) > radius * (0.78 + noise * 0.25)) continue;
        context.fillStyle = choose(shades, noise * 0.55 + 0.35 - dy / radius * 0.22);
        context.fillRect(x + dx + 5, y + dy + 6, pixel, pixel);
      }
    }
  }

  function drawRotor(index, x, y, size) {
    const rotor = document.createElement("canvas");
    rotor.width = rotor.height = 32;
    const pixels = rotor.getContext("2d");
    const paint = blades[index % blades.length];
    for (let quadrant = 0; quadrant < 4; quadrant++) {
      pixels.save();
      pixels.translate(16, 16);
      pixels.rotate(Math.PI / 2 * quadrant);
      for (let row = 0; row < 6; row++) {
        for (let col = 0; col < 4; col++) {
          if (col + row > 7 || (row === 0 && col < 2)) continue;
          pixels.fillStyle = (row + col) % 5 === 0 ? "#fff0b0" : paint;
          pixels.fillRect(-7 + col * 2 + row, -14 + row * 2, 2, 2);
        }
      }
      pixels.restore();
    }
    pixels.fillStyle = "#241f19";
    pixels.fillRect(12, 12, 8, 8);
    pixels.fillStyle = "#faf0ce";
    pixels.fillRect(14, 14, 4, 4);
    rotor.className = "pinwheel";
    rotor.style.left = `${x / width * 100}%`;
    rotor.style.top = `${y / height * 100}%`;
    rotor.style.width = `${size / width * 100}%`;
    rotor.style.setProperty("--turn-duration", `${7 + index % 5 * 1.2}s`);
    rotor.style.animationDelay = `-${index * 0.84}s`;
    if (index % 2) rotor.style.animationDirection = "reverse";
    stage.append(rotor);
  }

  drawGround();
  for (const [x, y, radius] of [[37, 87, 29], [100, 35, 33], [228, 43, 27], [315, 70, 34], [431, 33, 29], [573, 72, 34], [677, 28, 28], [817, 37, 33], [930, 52, 32], [502, 291, 27], [710, 285, 29], [866, 266, 37], [935, 227, 30]]) {
    drawCopse(x, y, radius);
  }

  for (let index = 0; index < 26; index++) {
    const row = Math.floor(index / 13);
    const x = 48 + (index % 13) * 70 + row * 20;
    const y = pathCenter(x) + (row ? 33 : -35) + 7 * Math.sin(index * 1.7);
    context.fillStyle = "#243328";
    context.fillRect(x + 2, y + 3, 5, 16);
    context.fillStyle = "#b7cd86";
    context.fillRect(x - 1, y, 3, 14);
    drawRotor(index, x, y, 29 + index % 3 * 3);
  }

  let visible = false;
  function syncMotion() {
    stage.classList.toggle("is-moving", visible && !document.hidden);
  }
  const observer = new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    syncMotion();
  });
  observer.observe(stage);
  document.addEventListener("visibilitychange", syncMotion);
}

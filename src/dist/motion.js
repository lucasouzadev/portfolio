const canvas = document.querySelector("#profile-mark");
const context = canvas.getContext("2d");

if (context) {
  const preference = window.matchMedia("(prefers-reduced-motion: reduce)");
  const matrix = [
    [0, 8, 2, 10],
    [12, 4, 14, 6],
    [3, 11, 1, 9],
    [15, 7, 13, 5],
  ];
  const period = 5800;
  const interval = 75;
  const points = [];
  const step = 4;
  const base = -0.65;
  let elapsed = 0;
  let timerId;

  for (let y = 0; y < canvas.height; y += step) {
    for (let x = 0; x < canvas.width; x += step) {
      const dx = 2 * x / canvas.width - 1;
      const dy = 2 * y / canvas.height - 1;
      if (Math.hypot(dx, dy) > 0.94) continue;
      points.push({ x, y, dx, dy, cutoff: (matrix[y / step % 4][x / step % 4] + 0.5) / 16 });
    }
  }

  function draw() {
    const phase = base + 2 * Math.PI * elapsed / period;
    const lightX = Math.cos(phase);
    const lightY = Math.sin(phase);
    context.clearRect(0, 0, canvas.width, canvas.height);
    context.fillStyle = "#1745e7";
    for (const { x, y, dx, dy, cutoff } of points) {
      const shade = 0.58 + 0.58 * (dx * lightX + dy * lightY);
      if (shade > cutoff) context.fillRect(x, y, step - 1, step - 1);
    }
  }

  function sync() {
    window.clearInterval(timerId);
    if (preference.matches || document.hidden) return;
    timerId = window.setInterval(() => {
      elapsed = (elapsed + interval) % period;
      draw();
    }, interval);
  }

  preference.addEventListener("change", sync);
  document.addEventListener("visibilitychange", sync);
  draw();
  canvas.classList.add("is-drawn");
  sync();
}

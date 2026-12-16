// Cabeçalho e rodapé de todas as páginas: botão de tema e os dois relógios.
import { t, locale } from "./i18n.js";

const root = document.documentElement;
const toggle = document.querySelector(".theme-toggle");
const meta = document.querySelector('meta[name="theme-color"]');

function paintTheme() {
  const dark = root.dataset.theme === "dark";
  toggle?.setAttribute("aria-checked", String(dark));
  toggle?.setAttribute("aria-label", t(dark ? "Tema escuro" : "Tema claro"));
  meta?.setAttribute("content", dark ? "#1d1c1a" : "#e9e8e4");
}
toggle?.addEventListener("click", () => {
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  try { localStorage.setItem("portfolio-theme", root.dataset.theme); } catch { /* opcional */ }
  paintTheme();
});
paintTheme();

// "minha hora" é a do Rio; "sua hora" é a de quem visita.
const mine = document.querySelector(".clock-mine");
const yours = document.querySelector(".clock-yours");
function tick() {
  const now = new Date();
  const options = { hour: "2-digit", minute: "2-digit" };
  if (mine) mine.textContent = new Intl.DateTimeFormat(locale(), { ...options, timeZone: "America/Sao_Paulo" }).format(now);
  if (yours) yours.textContent = new Intl.DateTimeFormat(locale(), options).format(now);
}
tick();
window.setInterval(tick, 30_000);
document.addEventListener("portfolio:language", () => { tick(); paintTheme(); });

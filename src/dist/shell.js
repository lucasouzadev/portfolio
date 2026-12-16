// Cabeçalho, menu e rodapé de todas as páginas: botões de tema, menu do celular e os relógios.
import { t, locale } from "./i18n.js";

const root = document.documentElement;
const toggles = [...document.querySelectorAll(".theme-toggle")];
const meta = document.querySelector('meta[name="theme-color"]');

function paintTheme() {
  const dark = root.dataset.theme === "dark";
  for (const toggle of toggles) {
    toggle.setAttribute("aria-checked", String(dark));
    toggle.setAttribute("aria-label", t(dark ? "Tema escuro" : "Tema claro"));
  }
  meta?.setAttribute("content", dark ? "#1d1c1a" : "#e9e8e4");
}
for (const toggle of toggles) {
  toggle.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
    try { localStorage.setItem("portfolio-theme", root.dataset.theme); } catch { /* opcional */ }
    paintTheme();
  });
}
paintTheme();

// ---------- Menu do celular ----------
// O hambúrguer abre um painel com os links grandes, os relógios, o tema e o idioma.
const menu = document.querySelector("#menu");
const openButton = document.querySelector(".menu-button");
const closeButton = menu?.querySelector(".menu-close");
let closeTimer = 0;

function openMenu() {
  if (!menu) return;
  window.clearTimeout(closeTimer);
  menu.hidden = false;
  requestAnimationFrame(() => menu.classList.add("is-open"));
  openButton?.setAttribute("aria-expanded", "true");
  root.classList.add("menu-open");
  closeButton?.focus();
}
function closeMenu() {
  if (!menu || menu.hidden) return;
  menu.classList.remove("is-open");
  openButton?.setAttribute("aria-expanded", "false");
  root.classList.remove("menu-open");
  closeTimer = window.setTimeout(() => { menu.hidden = true; }, 320);
  openButton?.focus();
}
openButton?.addEventListener("click", openMenu);
closeButton?.addEventListener("click", closeMenu);
document.addEventListener("keydown", event => { if (event.key === "Escape") closeMenu(); });
menu?.querySelectorAll(".menu-nav a").forEach(link => link.addEventListener("click", closeMenu));

// No celular o seletor de idioma sai do rodapé e vai para o menu, para o rodapé ficar limpo.
const picker = document.querySelector(".language-picker");
const pickerHome = picker?.parentElement;
const menuLanguage = menu?.querySelector(".menu-language");
const narrow = window.matchMedia("(max-width: 640px)");
function placePicker() {
  if (!picker || !pickerHome || !menuLanguage) return;
  (narrow.matches ? menuLanguage : pickerHome).append(picker);
  if (!narrow.matches) closeMenu();
}
narrow.addEventListener("change", placePicker);
placePicker();

// ---------- Relógios ----------
// "minha hora" é a do Rio; "sua hora" é a de quem visita.
function tick() {
  const now = new Date();
  const options = { hour: "2-digit", minute: "2-digit" };
  const mine = new Intl.DateTimeFormat(locale(), { ...options, timeZone: "America/Sao_Paulo" }).format(now);
  const yours = new Intl.DateTimeFormat(locale(), options).format(now);
  document.querySelectorAll(".clock-mine").forEach(node => { node.textContent = mine; });
  document.querySelectorAll(".clock-yours").forEach(node => { node.textContent = yours; });
}
tick();
window.setInterval(tick, 30_000);
document.addEventListener("portfolio:language", () => { tick(); paintTheme(); });

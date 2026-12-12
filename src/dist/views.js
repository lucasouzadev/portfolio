// Navegação por telas: cada seção do portfólio é uma "tela" e o menu troca entre elas.
// Sem JavaScript, todas as seções aparecem em sequência (a página continua completa).
const ALIASES = { selecionados: "projetos" };
const views = new Map([...document.querySelectorAll(".view")].map(view => [view.id, view]));
const links = [...document.querySelectorAll("[data-view-link]")];
const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
document.body.classList.add("is-routed");

function requested() {
  const hash = decodeURIComponent(location.hash.slice(1));
  const id = ALIASES[hash] || hash;
  return views.has(id) ? id : "inicio";
}

function show(id, moveFocus) {
  for (const [key, view] of views) {
    const active = key === id;
    view.hidden = !active;
    view.classList.toggle("is-active", active);
  }
  document.body.dataset.view = id;
  for (const link of links) {
    if (link.dataset.viewLink === id) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  }
  window.scrollTo({ top: 0, behavior: "instant" });
  if (moveFocus) {
    const heading = views.get(id).querySelector("h1, h2");
    if (heading) {
      heading.tabIndex = -1;
      heading.focus({ preventScroll: true });
    }
  }
  document.dispatchEvent(new CustomEvent("portfolio:view", { detail: id }));
}

window.addEventListener("hashchange", () => show(requested(), true));
show(requested(), false);

// Projetos: uma aba por projeto, um projeto por vez.
const tabs = [...document.querySelectorAll(".project-tabs [role=tab]")];
const slides = tabs.map(tab => document.getElementById(tab.getAttribute("aria-controls")));

function select(index, moveFocus) {
  tabs.forEach((tab, i) => {
    const active = i === index;
    tab.setAttribute("aria-selected", String(active));
    tab.tabIndex = active ? 0 : -1;
    slides[i].hidden = !active;
  });
  const tab = tabs[index];
  tab.parentElement.scrollTo({
    left: tab.offsetLeft - tab.parentElement.clientWidth / 2 + tab.offsetWidth / 2,
    behavior: reduce.matches ? "auto" : "smooth",
  });
  if (moveFocus) tab.focus();
}

tabs.forEach((tab, i) => {
  tab.addEventListener("click", () => select(i, false));
  tab.addEventListener("keydown", event => {
    const last = tabs.length - 1;
    const next = { ArrowRight: i === last ? 0 : i + 1, ArrowLeft: i === 0 ? last : i - 1, Home: 0, End: last }[event.key];
    if (next === undefined) return;
    event.preventDefault();
    select(next, true);
  });
});

// No celular, arrastar a imagem para o lado troca de projeto.
for (const slide of slides) {
  let startX = null;
  slide.addEventListener("touchstart", event => { startX = event.touches[0].clientX; }, { passive: true });
  slide.addEventListener("touchend", event => {
    if (startX === null) return;
    const dx = event.changedTouches[0].clientX - startX;
    startX = null;
    if (Math.abs(dx) < 50) return;
    const current = tabs.findIndex(tab => tab.getAttribute("aria-selected") === "true");
    const next = (current + (dx < 0 ? 1 : -1) + tabs.length) % tabs.length;
    select(next, false);
  });
}

if (tabs.length) select(0, false);

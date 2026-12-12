// Interações da página inicial: tema, pilha de projetos, painéis e atalhos de teclado.
const root = document.documentElement;
const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");

// Tema claro ou escuro, guardado no aparelho.
const themeButtons = [...document.querySelectorAll("[data-theme-choice]")];
function setTheme(theme, save) {
  root.dataset.theme = theme;
  for (const button of themeButtons) button.setAttribute("aria-pressed", String(button.dataset.themeChoice === theme));
  document.querySelector("meta[name=theme-color]")?.setAttribute("content", theme === "dark" ? "#111113" : "#fbfbfa");
  if (save) {
    try { localStorage.setItem("portfolio-theme", theme); } catch { /* opcional */ }
  }
}
setTheme(root.dataset.theme || "light", false);
for (const button of themeButtons) button.addEventListener("click", () => setTheme(button.dataset.themeChoice, true));

// Pilha de projetos: um clique leva o de cima para o fim.
const deck = document.querySelector(".deck");
if (deck) {
  let cards = [...deck.querySelectorAll(".deck-card")];
  const place = () => cards.forEach((card, i) => {
    card.style.setProperty("--i", String(i));
    card.style.zIndex = String(cards.length - i);
    card.setAttribute("aria-hidden", String(i !== 0));
  });
  place();
  deck.addEventListener("click", () => {
    const top = cards[0];
    if (reduce.matches) {
      cards = [...cards.slice(1), top];
      place();
      return;
    }
    top.classList.add("is-leaving");
    setTimeout(() => {
      top.classList.remove("is-leaving");
      cards = [...cards.slice(1), top];
      place();
    }, 260);
  });
}

// Painéis: o resto do conteúdo abre por cima, sem trocar de página.
function openSheet(id) {
  const sheet = document.getElementById(id);
  if (!sheet || sheet.open) return;
  for (const other of document.querySelectorAll("dialog[open]")) other.close();
  sheet.showModal();
}
for (const trigger of document.querySelectorAll("[data-open]")) {
  trigger.addEventListener("click", event => {
    event.stopPropagation();
    if (trigger.matches("a")) event.preventDefault();
    openSheet(trigger.dataset.open);
  });
}
for (const sheet of document.querySelectorAll("dialog.sheet")) {
  sheet.querySelector(".sheet-close")?.addEventListener("click", () => sheet.close());
  sheet.addEventListener("click", event => { if (event.target === sheet) sheet.close(); });
}

// Atalhos: a letra no canto de cada card abre o card.
const byKey = new Map([...document.querySelectorAll("[data-key]")].map(card => [card.dataset.key, card]));
document.addEventListener("keydown", event => {
  if (event.metaKey || event.ctrlKey || event.altKey || event.repeat) return;
  if (event.target.closest("input, textarea, select, [contenteditable]")) return;
  if (document.querySelector("dialog[open]")) return;
  const card = byKey.get(event.key.toLowerCase());
  if (!card) return;
  event.preventDefault();
  if (card.matches("a, button")) card.click();
  else card.querySelector(".card-more")?.click();
});

// Quem chega de uma página de projeto pelo link "Todos os projetos" vê a lista.
if (["#selecionados", "#projetos"].includes(location.hash)) openSheet("sheet-projects");

// Aplica o tema salvo (claro ou escuro) antes da página aparecer, sem piscar.
(function () {
  var saved = null;
  try { saved = localStorage.getItem("portfolio-theme"); } catch (e) { /* sem armazenamento */ }
  var dark = saved ? saved === "dark" : window.matchMedia("(prefers-color-scheme: dark)").matches;
  document.documentElement.dataset.theme = dark ? "dark" : "light";
})();

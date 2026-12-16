// Aplica o tema salvo antes da página aparecer, sem piscar. Sem escolha salva, começa escuro.
(function () {
  var saved = null;
  try { saved = localStorage.getItem("portfolio-theme"); } catch (e) { /* sem armazenamento */ }
  document.documentElement.dataset.theme = saved === "light" ? "light" : "dark";
})();

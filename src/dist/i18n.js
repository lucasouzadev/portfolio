import "./vendor/i18next-25.8.0.min.js";
import { profileAge } from "./profile-age.js";

const languages = {
  "pt-BR": "Português",
  en: "English",
  es: "Español",
  ru: "Русский",
  "zh-Hans": "简体中文",
  ja: "日本語",
};
const defaultLanguage = "pt-BR";
const dynamic = {
  language: "Idioma",
  profile_age: "{{age}} anos",
  gesture: "Arraste para girar. Use dois dedos para mover ou dar zoom. No computador, use Shift para mover e a roda sobre a maquete em foco para dar zoom.",
  canvas: "Contribuições em 3D. Setas consultam os dias, Alt + setas gira, Shift + setas move, mais e menos ajustam o zoom e Home centraliza.",
  height: "A altura representa as contribuições de cada dia.",
  count_one: "{{number}} contribuição",
  count_other: "{{number}} contribuições",
};
const library = globalThis.i18next;

export function t(key, options) {
  return library.isInitialized ? library.t(key, options) : key;
}

export function locale() {
  return library.language || defaultLanguage;
}

const chooser = document.querySelector("#portfolio-language");
const originals = new Map();
const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
while (walker.nextNode()) {
  const node = walker.currentNode;
  if (node.nodeValue.trim() && !node.parentElement.closest("script,style,select")) {
    originals.set(node, node.nodeValue);
  }
}
const attributes = [...document.querySelectorAll("[alt], [aria-label], meta[name=description]")]
  .flatMap(element => ["alt", "aria-label", "content"]
    .filter(name => element.hasAttribute(name) && element.getAttribute(name).trim())
    .map(name => [element, name, element.getAttribute(name)]));
const originalTitle = document.title;

const ageLabel = document.querySelector(".profile-age");

function refreshAge() {
  if (!ageLabel) return;
  const age = new Intl.NumberFormat(locale()).format(profileAge());
  ageLabel.textContent = t("profile_age", { age });
  ageLabel.hidden = false;
}

function refresh() {
  document.documentElement.lang = locale();
  document.title = t(originalTitle);
  for (const [node, original] of originals) {
    node.nodeValue = original.replace(original.trim(), () => t(original.trim()));
  }
  for (const [element, name, original] of attributes) {
    element.setAttribute(name, t(original));
  }
  chooser.setAttribute("aria-label", t("language"));
  chooser.value = locale();
  refreshAge();
  document.dispatchEvent(new Event("portfolio:language"));
}

let requested = defaultLanguage;
try {
  const saved = localStorage.getItem("portfolio-language");
  if (Object.hasOwn(languages, saved)) requested = saved;
} catch { /* Storage can be unavailable in private embeds. */ }

await library.init({
  lng: defaultLanguage,
  fallbackLng: defaultLanguage,
  supportedLngs: Object.keys(languages),
  resources: { [defaultLanguage]: { translation: dynamic } },
  keySeparator: false,
  nsSeparator: false,
  interpolation: { escapeValue: false },
});

let requestNumber = 0;
async function setLanguage(language) {
  const version = ++requestNumber;
  if (!Object.hasOwn(languages, language)) return;
  if (language !== defaultLanguage && !library.hasResourceBundle(language)) {
    const response = await fetch(new URL(`locales/${language}.json`, import.meta.url));
    if (!response.ok) throw new Error("Language file unavailable");
    library.addResourceBundle(language, "translation", await response.json());
  }
  if (version !== requestNumber) return;
  await library.changeLanguage(language);
  if (version !== requestNumber) return;
  refresh();
  try { localStorage.setItem("portfolio-language", language); } catch { /* Optional preference. */ }
}

for (const [code, label] of Object.entries(languages)) {
  const option = new Option(label, code);
  option.lang = code;
  chooser.add(option);
}
chooser.closest(".language-picker").hidden = false;
chooser.addEventListener("change", () => {
  setLanguage(chooser.value).catch(() => { chooser.value = locale(); });
});
try { await setLanguage(requested); } catch { refresh(); }

if (ageLabel) {
  window.addEventListener("pageshow", refreshAge);
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden) refreshAge();
  });
  window.setInterval(refreshAge, 60_000);
}

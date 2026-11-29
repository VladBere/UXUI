// Squadly — ПР1: заставка → головний екран, «Про застосунок», тема
const APP_VERSION = "1.0.0";
const SPLASH_MS = 2500;

document.querySelectorAll(".app-version").forEach(el => (el.textContent = APP_VERSION));

// ---- Тема (зберігається між запусками) ----
const root = document.documentElement;
const toggle = document.getElementById("theme-toggle");
function applyTheme(theme) {
  root.dataset.theme = theme;
  toggle.textContent = theme === "dark" ? "☀️" : "🌙";
}
let saved = null;
try { saved = localStorage.getItem("squadly-theme"); } catch (e) { /* сховище недоступне */ }
applyTheme(saved || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));
toggle.addEventListener("click", () => {
  const next = root.dataset.theme === "dark" ? "light" : "dark";
  applyTheme(next);
  try { localStorage.setItem("squadly-theme", next); } catch (e) { /* ігноруємо */ }
});

// ---- Заставка: прогрес-бар → плавне згасання → головний екран ----
const splash = document.getElementById("splash");
const bar = document.getElementById("splash-progress");
const progress = splash.querySelector("[role=progressbar]");
const app = document.getElementById("app");
const start = performance.now();

function tick(now) {
  const p = Math.min(1, (now - start) / SPLASH_MS);
  bar.style.width = `${p * 100}%`;
  progress.setAttribute("aria-valuenow", Math.round(p * 100));
  if (p < 1) requestAnimationFrame(tick);
  else showMain();
}
function showMain() {
  app.hidden = false;
  splash.classList.add("is-hidden");
  splash.addEventListener("transitionend", () => splash.remove(), { once: true });
  setTimeout(() => splash.remove(), 700); // запасний варіант, якщо анімації вимкнено
}
// ?nosplash — одразу головний екран (для знімків екрана)
if (new URLSearchParams(location.search).has("nosplash")) showMain();
else requestAnimationFrame(tick);

// ---- Діалог «Про застосунок» ----
const about = document.getElementById("about");
document.getElementById("about-open").addEventListener("click", () => about.showModal());
document.getElementById("about-close").addEventListener("click", () => about.close());

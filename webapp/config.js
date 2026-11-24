/**
 * research-visualization — webapp configuration.
 *
 * The ONLY file that names concrete modules. To restyle the app:
 * point these keys at a different style pack (or at your own
 * implementations of the individual contracts in
 * kernel/contracts.js).
 */
import { Registry } from "./kernel/registry.js";
import { App } from "./kernel/app.js";
import { classicPack } from "./stylepacks/classic/index.js";

const PACK = classicPack;          // <- swap the style pack here

const registry = new Registry()
  .register("DataSource", PACK.DataSource)
  .register("Renderer", PACK.Renderer)
  .register("DetailPanel", PACK.DetailPanel)
  .register("Theme", PACK.Theme);
for (const w of PACK.Widgets) registry.register("Widget", w);

// global keyboard: "/" focuses search, Escape clears selection
window.addEventListener("keydown", (ev) => {
  const app = window.__rvApp;
  if (!app) return;
  app.bus.emit("app:keydown",
    { key: ev.key, target: ev.target });
  if (ev.key === "Escape") app.select(null, { fromRenderer: true });
});

new App(registry).boot().then((app) => {
  window.__rvApp = app;
}).catch((err) => {
  document.body.insertAdjacentHTML("afterbegin",
    `<div class="fatal">Failed to start: ${err.message}
     <pre>${err.stack || ""}</pre></div>`);
  console.error(err);
});

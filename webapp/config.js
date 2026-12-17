/**
 * research-visualization — webapp configuration.
 *
 * The single webapp: concrete modules registered into the kernel.
 * The radial canvas, the reading pane, the embedded data source and
 * the rail widgets are one coherent implementation — no swappable
 * style packs.
 */
import { Registry } from "./kernel/registry.js";
import { App } from "./kernel/app.js";
import { Loading } from "./kernel/loading.js";
import { DataSource } from "./ui/datasource.js";
import { Renderer } from "./ui/renderer.js";
import { DetailPanel } from "./ui/detail.js";
import { Theme } from "./ui/theme.js";
import { Layouter } from "./layouts/radial.js";
import { Orderer } from "./layouts/order.js";
import { GraphTabsWidget, TreeWidget } from "./ui/widgets.js";

const registry = new Registry()
  .register("DataSource", DataSource)
  .register("Renderer", Renderer)
  .register("DetailPanel", DetailPanel)
  .register("Theme", Theme)
  .register("Layouter", Layouter)
  .register("Orderer", Orderer);
for (const w of [GraphTabsWidget, TreeWidget]) registry.register("Widget", w);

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
  Loading.fail(err);
  console.error(err);
});

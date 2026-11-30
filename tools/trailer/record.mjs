// Record the reach trailer from the live webapp.
//
//   cp -r webapp /tmp/reach-trailer
//   uv run reach examples/deep-learning -o /tmp/reach-trailer --serve 8740
//   node tools/trailer/record.mjs /tmp/reach-trailer /tmp/trailer-frames
//   python3 tools/trailer/encode.py /tmp/trailer-frames docs/assets/demo
//
// Needs Google Chrome, Node with puppeteer-core, and ffmpeg.
import puppeteer from "puppeteer-core";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, "../..");
const [WEBAPP, DIR, DPR_ARG, URL_ARG] = process.argv.slice(2);
const DPR = parseFloat(DPR_ARG || "2");
const BASE = URL_ARG || "http://127.0.0.1:8740";
fs.rmSync(DIR, { recursive: true, force: true }); fs.mkdirSync(DIR, { recursive: true });

// the stage, with the webapp's own mark, served next to the app it films
const app = fs.readFileSync(path.join(REPO, "webapp/kernel/app.js"), "utf8");
const paths = [...app.match(/const MARK = \[([\s\S]*?)\];/)[1].matchAll(/"([^"]+)"/g)].map((m) => m[1]);
let petals = "";
for (let k = 0; k < 16; k++) petals += `<path d="${paths[[0, 1, 2, 1][k % 4]]}" transform="rotate(${k * 22.5})"/>`;
fs.writeFileSync(path.join(WEBAPP, "trailer.html"),
  fs.readFileSync(path.join(HERE, "stage.html"), "utf8").replace("{{PETALS}}", petals));

const browser = await puppeteer.launch({
  executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  headless: "new", args: ["--window-size=1920,1080", "--force-color-profile=srgb"],
});
const page = await browser.newPage();
await page.setViewport({ width: 1920, height: 1080, deviceScaleFactor: DPR });
const errs = []; page.on("pageerror", (e) => errs.push(e.message));
await page.goto(`${BASE}/trailer.html`, { waitUntil: "networkidle0" });
await page.waitForFunction(() => window.T && T.ready(), { timeout: 30000 });
await page.evaluate(async () => { await document.fonts.ready; await document.getElementById("app").contentDocument.fonts.ready; });
await new Promise((r) => setTimeout(r, 2500));

const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const T = (fn, ...a) => page.evaluate(fn, ...a);
const log = [];
let cur = { x: 1500, y: 900 };
const ease = (t) => (t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
async function glide(x, y, ms = 900) {
  const n = Math.max(8, Math.round(ms / 16)), from = { ...cur };
  for (let i = 1; i <= n; i++) {
    const k = ease(i / n), px = from.x + (x - from.x) * k, py = from.y + (y - from.y) * k;
    await page.mouse.move(px, py);
    await T((px, py) => T.cursorAt(px, py), px, py);
    await wait(10);
  }
  cur = { x, y };
}
async function clickAt(p, { ms = 900, button = "left", settle = 250 } = {}) {
  if (!p) return false;
  await glide(p.x, p.y, ms); await wait(settle);
  await page.mouse.down({ button }); await T(() => T.ripple()); await wait(70); await page.mouse.up({ button });
  return true;
}
const at = (sel, pick = 0) => T((s, k) => T.at(s, k), sel, pick);
const node = (id) => at(`svg.codex g[data-id="${id}"]`);
const byText = (sel, text) => T((s, t) => {
  const d = document.getElementById("app").contentDocument;
  const els = [...d.querySelectorAll(s)].filter((x) => x.getBoundingClientRect().width);
  const e = els.find((x) => x.textContent.trim().toLowerCase() === t.toLowerCase()) || els.find((x) => x.textContent.trim().toLowerCase().includes(t.toLowerCase()));
  if (!e) return null; const b = e.getBoundingClientRect(); return T.map(b.left + b.width / 2, b.top + b.height / 2);
}, sel, text);
const appState = () => T(() => { const d = document.getElementById("app").contentDocument;
  return { pane: d.querySelector("#app-detail .detail-title")?.textContent.trim() || null, katex: d.querySelectorAll("#app-detail .katex").length,
    rail: !d.getElementById("app-main").classList.contains("rail-closed"), pdfPages: d.querySelectorAll(".pdfview-pg canvas, .pdfview-pg img").length,
    winRight: Math.round(document.getElementById("win").getBoundingClientRect().right),
    capBottom: Math.round(document.getElementById("cap").lastElementChild?.getBoundingClientRect().bottom || 0) }; });
const step = async (name) => log.push([name, await appState()]);

// ---- record ----
const cdp = await page.createCDPSession();
const times = [];
cdp.on("Page.screencastFrame", async (f) => {
  times.push(f.metadata.timestamp);
  fs.writeFileSync(`${DIR}/${String(times.length).padStart(5, "0")}.jpg`, Buffer.from(f.data, "base64"));
  await cdp.send("Page.screencastFrameAck", { sessionId: f.sessionId }).catch(() => {});
});
await cdp.send("Page.startScreencast", { format: "jpeg", quality: 92, maxWidth: Math.round(1920 * DPR), maxHeight: Math.round(1080 * DPR), everyNthFrame: 1 });

// 0 — title
await T(() => T.title({ tag: "Stop re-searching — reach for knowledge." }));
await wait(3600);
await T(() => T.titleOut()); await wait(500);

// 1 — overview
await T(() => T.windowIn()); await wait(700);
await T(() => T.cap("01 · Overview", "A whole field, at a glance.", "Topics within topics, laid out as rings around one question. Every family gets its own strand."));
await wait(1200);
await T(() => T.cursorOn());
let p = await node("generative-models"); if (p) { await glide(p.x, p.y, 1000); await wait(1300); }
p = await node("training"); if (p) { await glide(p.x, p.y, 900); await wait(1100); }

// 2 — topics
await T(() => T.cap("02 · Topics", "Every topic, explained.", "Select a node and its page opens beside the graph: the summary, the papers, the connections."));
await clickAt(await node("architectures")); await wait(2100); await step("architectures");
await clickAt(await node("architectures/transformers")); await wait(2000); await step("transformers");
let r = await T(() => T.rect("#app-detail"));
await glide(1180, 980, 700);
await T((x, y) => T.zoom(x, y, 1.42, 640, 545), r.cx, r.cy); await wait(1700); await step("pane zoom");

// 3 — markdown + math
await clickAt(await byText("#app-detail .edge-link", "Attention"), { ms: 900 }); await wait(1900); await step("attention");
const meta = fs.readFileSync(path.join(REPO, "examples/deep-learning/_reach/architectures/transformers/attention/.meta"), "utf8");
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const fileCard = `<div class="card file"><span class="fname">attention/.meta</span>` + esc(meta).split("\n").map((l) =>
  /^---$/.test(l) || /^id:/.test(l) ? `<span class="dim">${l}</span>` : /^# /.test(l) ? `<span class="h">${l}</span>` : l).join("\n").trim() + `</div>`;
await T((c) => T.cap("03 · Markdown", "Write Markdown. Get a graph.", "Each topic is a folder with a short <i>.meta</i> file. Summaries can carry math.", c), fileCard);
await glide(1100, 1000, 800);
await wait(1200); await step("file card"); await wait(3100);

// 4 — literature
await T(() => T.cap("04 · Literature", "The papers, built in.", "BibTeX in. Authors, abstracts and PDFs, one click away."));
await clickAt(await at("#app-detail .lit-row .edge-link")); await wait(2200); await step("paper");
const pdf = await byText("#app-detail .detail-fold-head", "pdf");
if (pdf) { await clickAt(pdf); await wait(3400); } else await wait(1800);
await step("pdf");

// 5 — relations
await T(() => T.home(1300)); await glide(1180, 980, 600); await wait(800);
await clickAt(await node("architectures/transformers/attention")); await wait(2000); await step("attention again");
await T(() => T.cap("05 · Relations", "See how ideas connect.", "Relations declared across branches, such as <i>informs</i> or <i>reuses</i>, drawn as arcs."));
const a = await node("architectures/transformers/attention"), b = await node("architectures/recurrent-networks");
if (a && b) { await T((x, y) => T.zoom(x, y, 1.35, 640, 545), (a.x + b.x) / 2, (a.y + b.y) / 2); await wait(1600); await step("relation zoom");
  const b2 = await node("architectures/recurrent-networks"); if (b2) { await glide(b2.x, b2.y, 1000); await wait(1800); } }
else await wait(2500);

// 6 — search
await T(() => T.home(1300)); await wait(1300);
await T(() => T.cap("06 · Search", "Find anything.", "One search across titles, summaries and abstracts."));
await clickAt(await at("input.gfind-q")); await wait(400);
await page.keyboard.type("diffusion", { delay: 110 }); await wait(1300);
await page.keyboard.press("Enter"); await wait(1900);
await page.keyboard.press("Enter"); await wait(1600);
await page.keyboard.press("Escape"); await wait(700);

// 7 — outline
await T(() => T.cap("07 · Outline", "The whole project, as a tree.", "The rail lists every topic in its folder's nesting."));
await clickAt(await at(".rail-toggle")); await wait(1500); await step("rail");
const row = await byText(".tree-row", "Generative Models");
if (row) { await glide(row.x, row.y, 900); await wait(500); await clickAt(row, { ms: 200 }); await wait(2300); await step("tree row"); }
const diff = await byText(".tree-row", "Diffusion Models");


// 8 — agents
const term = `<div class="card term"><span class="fname">agent · MCP</span>` + [
  `<span class="p">›</span> reach_search("attention")`,
  `<span class="dim">10 nodes match 'attention' (3 shown):</span>`,
  `- architectures/transformers/attention — Attention`,
  `- …/vaswani-2017-attention — Attention Is All You Need`,
  `- …/velickovic-2018-gat — Graph Attention Networks`,
  ``,
  `<span class="p">›</span> reach_neighbors("@attention")`,
  `<span class="dim">## outgoing (1)</span>`,
  `- informs → Recurrent Networks — attention was introduced to relieve the fixed-size bottleneck of recurrent encoder-decoders`,
].join("\n") + `</div>`;
await T((c) => T.cap("08 · Agents", "Built for agents, too.", "An MCP server lets AI agents write, check and query the same graph.", c), term);
await glide(1180, 1010, 800);
await wait(1500); await step("terminal"); await wait(4100);

// 9 — end card
await T(() => { T.capOut(); T.cursorOn(false); document.getElementById("win").classList.remove("in"); });
await wait(1100);
await T(() => T.title({ tag: "Stop re-searching — reach for knowledge.", meta: "Open source · MIT license<b>github.com/yannikheizmann/reach</b>" }));
await wait(4600);

await cdp.send("Page.stopScreencast"); await wait(300);
fs.writeFileSync(`${DIR}/times.json`, JSON.stringify(times));
const g = times.slice(1).map((t, i) => t - times[i]);
console.log(`frames ${times.length} · span ${(times.at(-1) - times[0]).toFixed(1)}s · median gap ${(g.sort((x, y) => x - y)[g.length >> 1] * 1000).toFixed(0)}ms`);
console.log(JSON.stringify(log));
if (errs.length) console.log("ERRORS", errs);
await browser.close();

#!/usr/bin/env node
// Regenerates the logo files and the inline logos in index.html from js/mark.js.
const fs = require("fs");
const path = require("path");
const ReachMark = require("../js/mark.js");

const root = path.join(__dirname, "..");
const INK = "#2A0000";
const CREAM = "#FFEAA5";

const full = { viewBox: ReachMark.viewBox("full"), markup: ReachMark.markup("full") };
const small = { viewBox: ReachMark.viewBox("small"), markup: ReachMark.markup("small") };

fs.writeFileSync(
  path.join(root, "assets", "reach-mark.svg"),
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${full.viewBox}" fill="${INK}">${full.markup}</svg>\n`,
);

const [, , width, height] = small.viewBox.split(" ").map(Number);
const side = Math.max(width, height);
fs.writeFileSync(
  path.join(root, "assets", "favicon.svg"),
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-side / 2} ${-side / 2} ${side} ${side}">` +
    `<style>path{fill:${INK}}@media(prefers-color-scheme:dark){path{fill:${CREAM}}}</style>${small.markup}</svg>\n`,
);

// The mark pressed into paper, as a repeating tile: a shadow along its upper-left edge, a highlight along
// its lower-right, and a face a touch darker than the sheet. Colours are baked in because CSS masks do
// not load from file:// URLs.
const PRESS = { face: "#FCE59B", shadow: "#E3C673", light: "#FFF9E0", depth: 3.2 };
const tile = 240;
const stamp = (fill, shift) => `<g fill="${fill}" transform="translate(${shift} ${shift}) scale(0.4)">${small.markup}</g>`;
fs.writeFileSync(
  path.join(root, "assets", "mark-tile.svg"),
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-tile / 2} ${-tile / 2} ${tile} ${tile}">` +
    `${stamp(PRESS.shadow, -PRESS.depth)}${stamp(PRESS.light, PRESS.depth)}${stamp(PRESS.face, 0)}</svg>\n`,
);

for (const page of ["index.html", "protocol.html"]) {
  const htmlPath = path.join(root, page);
  const html = fs
    .readFileSync(htmlPath, "utf8")
    .replace(/(<!-- mark:start -->)[\s\S]*?(<!-- mark:end -->)/, `$1${full.markup}$2`)
    .replace(/(<!-- mark-small:start -->)[\s\S]*?(<!-- mark-small:end -->)/, `$1${small.markup}$2`)
    .replace(/(<svg[^>]*\bdata-mark="full"[^>]*\bviewBox=")[^"]*(")/g, `$1${full.viewBox}$2`)
    .replace(/(<svg[^>]*\bdata-mark="small"[^>]*\bviewBox=")[^"]*(")/g, `$1${small.viewBox}$2`);
  fs.writeFileSync(htmlPath, html);
}

console.log(`full ${full.viewBox} · small ${small.viewBox}`);

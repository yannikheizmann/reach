#!/usr/bin/env node
// Regenerates the logo files and the inline logo in index.html from js/mark.js.
const fs = require("fs");
const path = require("path");
const ReachMark = require("../js/mark.js");

const root = path.join(__dirname, "..");
const INK = "#2A0000";
const viewBox = ReachMark.viewBox();
const markup = ReachMark.markup();

const standalone = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${viewBox}" fill="${INK}">${markup}</svg>\n`;
fs.writeFileSync(path.join(root, "assets", "reach-mark.svg"), standalone);

const [, , , height] = viewBox.split(" ").map(Number);
const half = height / 2;
const favicon =
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-half} ${-half} ${height} ${height}">` +
  `<style>path{fill:${INK}}@media(prefers-color-scheme:dark){path{fill:#FFEAA5}}</style>${markup}</svg>\n`;
fs.writeFileSync(path.join(root, "assets", "favicon.svg"), favicon);

const htmlPath = path.join(root, "index.html");
if (fs.existsSync(htmlPath)) {
  const html = fs
    .readFileSync(htmlPath, "utf8")
    .replace(/(<!-- mark:start -->)[\s\S]*?(<!-- mark:end -->)/, `$1${markup}$2`)
    .replace(/(<svg[^>]*\bdata-mark\b[^>]*\bviewBox=")[^"]*(")/g, `$1${viewBox}$2`);
  fs.writeFileSync(htmlPath, html);
}

console.log(`mark viewBox: ${viewBox}`);

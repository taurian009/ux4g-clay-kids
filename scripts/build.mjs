#!/usr/bin/env node
// Zero-dependency build: concatenates the theme, the skin and the kids pack into dist/.
// node scripts/build.mjs   ->  dist/ux4g-clay-kids.css, dist/ux4g-kids.js, dist/fonts/Fredoka.ttf
import { readFileSync, writeFileSync, mkdirSync, readdirSync, copyFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const read = (p) => readFileSync(join(root, p), "utf8");
const kidsDir = "src/components/kids";
const kids = readdirSync(join(root, kidsDir)).filter((f) => f.endsWith(".css")).sort().map((f) => `/* ${f} */\n` + read(join(kidsDir, f)));
// the bundle sits next to dist/fonts, so the font url is rewritten from ../fonts to fonts
const theme = read("src/themes/theme-clay.css").replace('url("../fonts/Fredoka.ttf")', 'url("fonts/Fredoka.ttf")');
const css = [theme, read("src/themes/clay-skin.css"), ...kids].join("\n");
const min = css.replace(/\/\*[\s\S]*?\*\//g, "").replace(/\s*\n\s*/g, " ").replace(/\s{2,}/g, " ");
mkdirSync(join(root, "dist/fonts"), { recursive: true });
writeFileSync(join(root, "dist/ux4g-clay-kids.css"), css);
writeFileSync(join(root, "dist/ux4g-clay-kids.min.css"), min);
writeFileSync(join(root, "dist/ux4g-kids.js"), read("src/ux4g-kids.js"));
copyFileSync(join(root, "src/fonts/Fredoka.ttf"), join(root, "dist/fonts/Fredoka.ttf"));
copyFileSync(join(root, "src/fonts/OFL.txt"), join(root, "dist/fonts/OFL.txt"));
console.log(`dist/ux4g-clay-kids.css ${(css.length / 1024).toFixed(1)} KB, min ${(min.length / 1024).toFixed(1)} KB`);

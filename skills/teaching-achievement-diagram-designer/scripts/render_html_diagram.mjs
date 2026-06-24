#!/usr/bin/env node

import fs from "node:fs/promises";
import path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");

function usage() {
  console.error(
    "Usage: node render_html_diagram.mjs input.html output.png [--scale 2] [--selector .diagram]",
  );
}

const args = process.argv.slice(2);
if (args.length < 2) {
  usage();
  process.exit(2);
}

const input = path.resolve(args[0]);
const output = path.resolve(args[1]);
let scale = 2;
let selector = ".diagram";
for (let i = 2; i < args.length; i += 1) {
  if (args[i] === "--scale") scale = Number(args[++i]);
  else if (args[i] === "--selector") selector = args[++i];
}
if (!Number.isFinite(scale) || scale < 1 || scale > 4) {
  throw new Error("--scale must be between 1 and 4");
}

await fs.access(input);
await fs.mkdir(path.dirname(output), { recursive: true });

const launchOptions = { headless: true };
const systemChrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
try {
  await fs.access(systemChrome);
  launchOptions.executablePath = systemChrome;
} catch {
  // Use Playwright's bundled browser when system Chrome is unavailable.
}
const browser = await chromium.launch(launchOptions);
try {
  const page = await browser.newPage({
    viewport: { width: 1600, height: 1200 },
    deviceScaleFactor: scale,
  });
  await page.goto(pathToFileURL(input).href, { waitUntil: "load" });
  await page.evaluate(() => document.fonts?.ready);
  const element = page.locator(selector).first();
  if ((await element.count()) === 0) {
    throw new Error(`Selector not found: ${selector}`);
  }
  await element.screenshot({ path: output, omitBackground: false });
} finally {
  await browser.close();
}

console.log(output);

// Capturas de los reportes generados por las herramientas, para usarlas como evidencia.
import { chromium } from "@playwright/test";
import { pathToFileURL } from "node:url";
import path from "node:path";
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 2 });
for (const [n, f, alto] of [["rep-playwright", "playwright-html/index.html"], ["rep-zap-api", "zap/api.html"], ["rep-zap-web", "zap/web.html"], ["rep-lighthouse", "lighthouse-home.html"]]) {
  await p.goto(pathToFileURL(path.resolve("../reports", f)).href); await p.waitForTimeout(1500); await p.screenshot({ path: `../evidencias/${n}.png` });
}
await p.goto("http://localhost:4445/docs"); await p.waitForTimeout(1500); await p.screenshot({ path: "../evidencias/rep-swagger.png" }); await b.close();

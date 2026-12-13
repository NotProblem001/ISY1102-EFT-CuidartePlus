// Mediana de 3 cargas en frío, Lighthouse móvil con limitación real de red (150 ms RTT, 1,6 Mbps) y CPU ×4.
// Uso: node lighthouse.mjs
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { chromium } from "@playwright/test";
import lighthouse from "lighthouse";
const WEB = process.env.WEB_URL || "http://localhost:3334", port = 9333, out = [];
const perfil = fs.mkdtempSync(path.join(os.tmpdir(), "lh-"));
const ctx = await chromium.launchPersistentContext(perfil, { args: [`--remote-debugging-port=${port}`] });
const page = ctx.pages()[0], cdp = await ctx.newCDPSession(page);
for (const [nombre, ruta, u] of [["Acceso", "/login"], ["Inicio (médico)", "/home", "medico"]]) {
  if (u) {
    await page.goto(WEB + "/login"); await page.waitForTimeout(800); await page.keyboard.press("Escape");
    await page.getByTestId("input-nombre-usuario").fill(u); await page.getByTestId("input-password").fill(u);
    await page.getByTestId("button-login").click(); await page.waitForURL("**/home");
  }
  const L = [];
  for (let i = 0; i < 3; i++) {
    await cdp.send("Network.clearBrowserCache"); // carga en frío sin perder la sesión de localStorage
    L.push(await lighthouse(WEB + ruta, { port, output: "html", disableStorageReset: true, throttlingMethod: "devtools", onlyCategories: ["performance", "accessibility", "best-practices"] }));
  }
  const ms = (r, k) => r.lhr.audits[k].numericValue, m = L.sort((a, b) => ms(a, "largest-contentful-paint") - ms(b, "largest-contentful-paint"))[1], c = m.lhr.categories;
  out.push({ pagina: nombre, url: m.lhr.finalDisplayedUrl, rendimiento: c.performance.score * 100, accesibilidad: c.accessibility.score * 100, practicas: c["best-practices"].score * 100, fcp: ms(m, "first-contentful-paint"), lcp: ms(m, "largest-contentful-paint"), tti: ms(m, "interactive"), tbt: ms(m, "total-blocking-time"), cls: ms(m, "cumulative-layout-shift"), bytes: ms(m, "total-byte-weight"), lcp_corridas: L.map((r) => Math.round(ms(r, "largest-contentful-paint"))) });
  fs.writeFileSync(`../reports/lighthouse-${ruta.slice(1)}.html`, m.report);
}
fs.writeFileSync("../reports/lighthouse.json", JSON.stringify(out, null, 2)); console.log(out); await ctx.close();

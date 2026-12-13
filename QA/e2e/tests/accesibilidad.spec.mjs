import fs from "node:fs";
import AxeBuilder from "@axe-core/playwright";
import { test, expect, cp, entrar, foto } from "./base.mjs";

const PAG = [["Login", "/login", null], ["Registro", "/registro", null], ["Inicio", "/home", "medico"], ["Pacientes", "/pacientes", "medico"], ["Exámenes", "/examenes", "medico"], ["Mis Resultados", "/mis-resultados", "paciente"], ["Usuarios", "/usuarios", "admin"], ["Auditoría", "/auditoria", "admin"]];
cp("CP-71", "Accesibilidad automática WCAG 2.2 AA", { req: "ERS 3.1.1 / NFR-USAB-1", tipo: "Usabilidad", tecnica: "Evaluación con axe-core", entrada: "8 páginas, reglas WCAG 2.0 a 2.2 A y AA", esperado: "0 incumplimientos críticos o serios", sev: "Media", cvss: "—", ref: "WCAG 2.2" }, async ({ page, med }) => {
  const r = []; let rol;
  for (const [nombre, ruta, u] of PAG) {
    if (u && u !== rol) { await page.goto("/login"); await page.evaluate(() => localStorage.clear()); await entrar(page, (rol = u)); }
    await page.goto(ruta); await page.waitForLoadState("networkidle"); await page.waitForTimeout(500);
    const a = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
    for (const v of a.violations) r.push({ pagina: nombre, regla: v.id, impacto: v.impact, nodos: v.nodes.length, ayuda: v.help, ejemplo: v.nodes[0].html.slice(0, 160), detalle: v.nodes[0].any[0]?.message });
  }
  fs.writeFileSync(new URL("../../reports/axe.json", import.meta.url), JSON.stringify(r, null, 2));
  const g = r.filter((x) => ["critical", "serious"].includes(x.impacto)); const porRegla = [...new Set(g.map((x) => x.regla))].map((k) => `${k} (${g.filter((x) => x.regla === k).reduce((s, x) => s + x.nodos, 0)} elementos)`);
  med(`${g.length} incumplimientos críticos o serios en ${new Set(g.map((x) => x.pagina)).size} de 8 páginas: ${porRegla.join(", ")}`, ...r.map((x) => `${x.pagina}: ${x.regla} [${x.impacto}] ×${x.nodos}`)); expect(g).toEqual([]);
});
cp("CP-72", "Tamaño de letra e idioma de la página", { req: "ERS 3.1.1", tipo: "Usabilidad", tecnica: "Medición en el DOM", entrada: "Letra mínima visible en 8 páginas y atributo lang", esperado: "Letra ≥ 12 px y lang = es", sev: "Baja", cvss: "—", ref: "WCAG 3.1.1" }, async ({ page, med }) => {
  let min = 99, donde = ""; let rol;
  for (const [nombre, ruta, u] of PAG) {
    if (u && u !== rol) { await page.goto("/login"); await page.evaluate(() => localStorage.clear()); await entrar(page, (rol = u)); }
    await page.goto(ruta); await page.waitForLoadState("networkidle"); if (ruta === "/pacientes") { await page.getByLabel("Buscar por RUT").fill("16789456-K"); await page.waitForTimeout(400); }
    const m = await page.evaluate(() => { const w = document.createTreeWalker(document.body, 4); let m = 99, t = ""; while (w.nextNode()) { const e = w.currentNode.parentElement; if (w.currentNode.textContent.trim() && e.offsetParent && getComputedStyle(e).visibility === "visible" && !e.closest("legend,script,style")) { const f = Math.round(parseFloat(getComputedStyle(e).fontSize) * (e.offsetHeight ? e.getBoundingClientRect().height / e.offsetHeight : 1) * 10) / 10; if (f >= 1 && f < m) { m = f; t = w.currentNode.textContent.trim().slice(0, 30); } } } return [m, t]; });
    if (m[0] < min) { min = m[0]; donde = `${nombre}: «${m[1]}»`; }
  }
  const lang = await page.evaluate(() => document.documentElement.lang); med(`Letra mínima ${min}px (${donde}); lang="${lang}"`); expect(min).toBeGreaterThanOrEqual(12); expect(lang).toMatch(/^es/);
});
for (const [id, disp, w, h] of [["CP-73", "móvil 360 × 800", 360, 800], ["CP-74", "tableta 768 × 1024", 768, 1024]]) {
  cp(id, `Diseño adaptable en ${disp}`, { req: "NFR-COMPAT-2", tipo: "Compatibilidad", tecnica: "Medición de desborde", entrada: `8 páginas a ${w} px de ancho`, esperado: "Sin desborde horizontal y formulario de acceso utilizable (≥ 80 % del ancho en móvil)", sev: "Media", cvss: "—", ref: "WCAG 1.4.10" }, async ({ page, med }) => {
    await page.setViewportSize({ width: w, height: h }); const mal = []; let rol, campo;
    for (const [nombre, ruta, u] of PAG) {
      if (u && u !== rol) { await page.goto("/login"); await page.evaluate(() => localStorage.clear()); await entrar(page, (rol = u)); }
      await page.goto(ruta); await page.waitForLoadState("networkidle"); await page.waitForTimeout(300);
      if (ruta === "/login") { await page.keyboard.press("Escape"); await page.waitForTimeout(300); campo = (await page.getByTestId("input-nombre-usuario").boundingBox()).width; }
      const d = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (d > 1) mal.push(`${nombre} (+${d}px)`);
      if (["/login", "/pacientes"].includes(ruta)) await foto(page, `resp-${w}-${ruta.slice(1)}`);
    }
    med(`Desborde: ${mal.join(", ") || "ninguno"}; campo de usuario de ${Math.round(campo)} px (${Math.round((campo / w) * 100)} % del ancho)`); expect(mal).toEqual([]); if (w < 400) expect(campo / w).toBeGreaterThanOrEqual(0.8);
  });
}

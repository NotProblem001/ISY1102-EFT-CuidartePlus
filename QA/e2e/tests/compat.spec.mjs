import { test, expect, cp, login, pdf, subir, examenNuevo, limpiar, entrar, foto } from "./base.mjs";
test.afterAll(() => { limpiar(); });
// Mismo recorrido crítico en cada navegador o dispositivo; el proyecto de Playwright define cuál.
cp("CP-75", "Recorrido crítico en navegadores y dispositivos", { req: "NFR-COMPAT-1 / NFR-COMPAT-2", tipo: "Compatibilidad", tecnica: "Prueba por pares navegador-flujo", entrada: "Acceso, búsqueda por RUT y descarga de un resultado", esperado: "Los tres pasos se completan sin errores de consola", sev: "Alta", cvss: "—", ref: "" }, async ({ page, context, info, med }) => {
  const err = []; page.on("pageerror", (e) => err.push(e.message));
  const e = await examenNuevo(await login("medico"), 1); await subir(await login("medico"), e.id, 1, [["compat.pdf", pdf()]]);
  await entrar(page, "medico"); await page.goto("/pacientes"); await page.getByLabel("Buscar por RUT").fill("16789456-K"); await page.getByRole("button", { name: "Buscar", exact: true }).click();
  await expect(page.getByText("Información del Paciente")).toBeVisible(); await page.waitForLoadState("networkidle"); await foto(page, `compat-${info.project.name}`);
  await page.evaluate(() => localStorage.clear()); await entrar(page, "paciente"); await page.goto("/mis-resultados"); await page.locator(".MuiAccordionSummary-root").first().click();
  const [d] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: "compat.pdf" }).click()]);
  med(`${context.browser().browserType().name()} ${context.browser().version()}: 3 de 3 pasos, descarga correcta, ${err.length} errores de página`); expect(await d.failure()).toBeNull(); expect(err).toEqual([]);
});

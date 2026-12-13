# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: ui.spec.mjs >> CP-69 La pantalla de acceso no publica credenciales
- Location: tests\base.mjs:71:3

# Error details

```
Error: expect(received).toBe(expected) // Object.is equality

Expected: false
Received: true
```

# Test source

```ts
  1   | import { test, expect, cp, http, login, sql, unico, rutValido, fichaNueva, pdf, subir, examenNuevo, limpiar, entrar, foto, CLAVE } from "./base.mjs";
  2   | 
  3   | const T = {};
  4   | test.beforeAll(async () => { for (const u of ["admin", "medico", "paciente"]) T[u] = await login(u); });
  5   | test.afterAll(() => { limpiar(); });
  6   | const buscar = async (page, rut) => {
  7   |   await page.goto("/pacientes");
  8   |   await page.getByLabel("Buscar por RUT").fill(rut);
  9   |   await page.getByLabel("Buscar por RUT").blur();
  10  |   await page.getByRole("button", { name: "Buscar", exact: true }).click();
  11  | };
  12  | const menu = async (page) => (await page.getByRole("navigation", { name: "Navegación principal" }).getByRole("link").allInnerTexts()).map((x) => x.trim()).filter(Boolean);
  13  | 
  14  | cp("CP-58", "Menú e inicio diferenciados por rol", { req: "RF-1.1 / NFR-SEG-4", tipo: "Funcional (E2E)", tecnica: "Tabla de decisión", entrada: "Inicio de sesión en la interfaz con los 3 perfiles", esperado: "Auditoría y Usuarios solo para admin; Pacientes para médico y admin; Mis Resultados para paciente", sev: "Alta", cvss: "—", ref: "" }, async ({ page, med }) => {
  15  |   const r = {};
  16  |   for (const u of ["admin", "medico", "paciente"]) { await page.context().clearCookies(); await page.goto("/login"); await page.evaluate(() => localStorage.clear()); await entrar(page, u); await page.waitForLoadState("networkidle"); r[u] = await menu(page); await foto(page, `ui-inicio-${u}`); }
  17  |   med(Object.entries(r).map(([u, m]) => `${u}: ${m.join(", ")}`).join(" · "));
  18  |   const ver = (u, t) => r[u].includes(t);
  19  |   expect([ver("admin", "Auditoría"), ver("admin", "Usuarios"), ver("medico", "Auditoría"), ver("paciente", "Usuarios"), ver("medico", "Pacientes"), ver("paciente", "Pacientes"), ver("paciente", "Mis Resultados")]).toEqual([true, true, false, false, true, false, true]);
  20  | });
  21  | cp("CP-59", "Registro desde la interfaz y acceso como paciente", { req: "RF-2.1 / NFR-USAB-2", tipo: "Funcional (E2E)", tecnica: "Caso de uso", entrada: "Formulario de registro con datos válidos", esperado: "Cuenta creada y acceso con rol paciente", sev: "Alta", cvss: "—", ref: "" }, async ({ page, med }) => {
  22  |   const u = unico("ui");
  23  |   await page.goto("/registro");
  24  |   await page.getByTestId("input-registro-nombre-usuario").fill(u); await page.getByTestId("input-registro-correo").fill(`${u}@cuidarte.test`);
  25  |   await page.getByTestId("input-registro-rut").fill(rutValido()); await page.locator("input[name=password]").fill(CLAVE);
  26  |   await foto(page, "ui-registro");
  27  |   await page.locator("form button[type=submit]").click(); await page.waitForURL("**/login");
  28  |   await entrar(page, u, CLAVE); const m = await menu(page);
  29  |   med(`Cuenta creada; menú: ${m.join(", ")}`); expect(m).toContain("Mis Resultados");
  30  | });
  31  | cp("CP-60", "Médico busca por RUT y accede a los exámenes del paciente", { req: "RF-2.2 / RF-2.5 / NFR-USAB-4", tipo: "Funcional (E2E)", tecnica: "Caso de uso", entrada: "RUT 16.789.456-K", esperado: "Se muestran la ficha y la pestaña de exámenes del paciente", sev: "Alta", cvss: "—", ref: "" }, async ({ page, med }) => {
  32  |   await entrar(page, "medico"); await buscar(page, "16789456-K");
  33  |   await expect(page.getByText("Información del Paciente")).toBeVisible(); await expect(page.getByRole("tab", { name: "Listar Exámenes" })).toBeVisible();
  34  |   await page.waitForLoadState("networkidle"); await foto(page, "ui-paciente-encontrado");
  35  |   med("Ficha de María González y pestañas «Listar Exámenes» / «Nuevo Examen» visibles");
  36  | });
  37  | cp("CP-61", "Búsqueda de un paciente no registrado", { req: "RF-2.2 / NFR-USAB-3", tipo: "Funcional (E2E)", tecnica: "Partición de equivalencia", entrada: "RUT válido inexistente", esperado: "Mensaje claro y opción de registrar al paciente", sev: "Media", cvss: "—", ref: "" }, async ({ page, med }) => {
  38  |   await entrar(page, "medico"); await buscar(page, rutValido());
  39  |   await expect(page.getByText("no se encuentra registrado en el sistema")).toBeVisible(); await expect(page.getByRole("button", { name: "Registrar Nuevo Paciente" })).toBeVisible();
  40  |   await foto(page, "ui-paciente-no-encontrado"); med("Aviso «no se encuentra registrado» y botón «Registrar Nuevo Paciente»");
  41  | });
  42  | cp("CP-62", "Médico registra un examen con 3 documentos", { req: "RF-3.1 / ERS 2.2", tipo: "Funcional (E2E)", tecnica: "Caso de uso", entrada: "Tipo de examen, diagnóstico y 3 PDF", esperado: "Examen creado, 3 documentos guardados y visible en la lista", sev: "Alta", cvss: "—", ref: "" }, async ({ page, med }) => {
  43  |   const f = (await http("POST", "/pacientes", { token: T.medico, body: fichaNueva() })).json;
  44  |   await entrar(page, "medico"); await buscar(page, f.rut); await page.getByRole("tab", { name: "Nuevo Examen" }).click();
  45  |   await page.getByLabel("Tipo de Examen").click(); await page.getByRole("option").first().click();
  46  |   await page.getByLabel("Diagnóstico").fill("[QA] Hemograma de control"); await page.getByLabel("Tratamiento").fill("[QA] Sin cambios"); await page.getByLabel("Observaciones").fill("[QA]"); await page.getByLabel("Notas").fill("[QA]");
  47  |   await page.locator("input[type=file]").setInputFiles([1, 2, 3].map((i) => ({ name: `resultado-${i}.pdf`, mimeType: "application/pdf", buffer: pdf() })));
  48  |   await expect(page.getByText("Archivos listos para subir (3)")).toBeVisible(); await page.getByText("Archivos listos").scrollIntoViewIfNeeded(); await foto(page, "ui-examen-carga-multiple");
  49  |   await page.getByRole("button", { name: "Crear Examen" }).click(); await expect(page.getByText("3 documentos", { exact: false })).toBeVisible({ timeout: 15000 });
  50  |   await page.getByText("3 documentos", { exact: false }).scrollIntoViewIfNeeded(); await page.waitForTimeout(500); await foto(page, "ui-examen-listado");
  51  |   const n = sql(`SELECT count(DISTINCT e.id)||' examen, '||count(d.id)||' documentos' FROM examen_medico e LEFT JOIN documentos_examen d ON d.examen_medico_id=e.id WHERE e.paciente_id=${f.id}`);
  52  |   med(`En la BD: ${n}`, n); expect(n).toBe("1 examen, 3 documentos");
  53  | });
  54  | cp("CP-63", "Paciente revisa y descarga sus resultados", { req: "RF-4.1 / RF-4.2", tipo: "Funcional (E2E)", tecnica: "Caso de uso", entrada: "Mis Resultados → abrir examen → descargar", esperado: "Se ve el diagnóstico y se descarga el PDF", sev: "Alta", cvss: "—", ref: "" }, async ({ page, med }) => {
  55  |   const e = await examenNuevo(T.medico, 1, { diagnosis: "[QA] Glicemia normal" }); await subir(T.medico, e.id, 1, [["glicemia.pdf", pdf()]]);
  56  |   await entrar(page, "paciente"); await page.goto("/mis-resultados"); await page.locator(".MuiAccordionSummary-root").first().click();
  57  |   const b = page.getByRole("button", { name: "glicemia.pdf" }); await expect(b).toBeVisible(); await page.waitForTimeout(500); await foto(page, "ui-mis-resultados");
  58  |   const [d] = await Promise.all([page.waitForEvent("download"), b.click()]);
  59  |   med(`Diagnóstico visible y descarga «${d.suggestedFilename()}»`); expect(await d.failure()).toBeNull();
  60  | });
  61  | cp("CP-64", "Paciente abre el detalle de un examen desde «Exámenes Médicos»", { req: "RF-4.1", tipo: "Funcional (regresión E2E)", tecnica: "Basada en cambios", entrada: "Exámenes Médicos → Ver detalles", esperado: "Se muestra el detalle del examen", sev: "Alta", cvss: "—", ref: "CWE-755 · A10:2025" }, async ({ page, med }) => {
  62  |   await examenNuevo(T.medico, 1, { diagnosis: "[QA] detalle" });
  63  |   await entrar(page, "paciente"); await page.goto("/examenes");
  64  |   const resp = page.waitForResponse((r) => /\/examenes\/\d+$/.test(r.url()) && r.request().method() === "GET");
  65  |   await page.getByRole("button", { name: "Ver detalles del examen" }).first().click(); const r = await resp;
  66  |   await page.waitForTimeout(800); await foto(page, "ui-paciente-detalle-error");
  67  |   const aviso = (await page.locator("[data-sonner-toast]").allInnerTexts()).join(" / ").replace(/\s+/g, " ");
  68  |   med(`La API respondió HTTP ${r.status()}; la interfaz muestra «${aviso}» y vuelve a ${new URL(page.url()).pathname}`); expect(r.status()).toBe(200);
  69  | });
  70  | cp("CP-65", "Las rutas administrativas se bloquean para el paciente", { req: "NFR-SEG-4", tipo: "Seguridad (E2E)", tecnica: "Navegación forzada", entrada: "/auditoria, /usuarios y /pacientes escritas en la barra de direcciones", esperado: "Las tres redirigen o muestran acceso denegado", sev: "Media", cvss: "4.3", ref: "CWE-425 · A01:2025" }, async ({ page, med }) => {
  71  |   await entrar(page, "paciente"); const r = {};
  72  |   for (const p of ["/auditoria", "/usuarios", "/pacientes"]) { await page.goto(p); await page.waitForTimeout(700); const bloqueada = new URL(page.url()).pathname !== p || /acceso (denegado|restringido)|no (tiene|tienes) permiso|no autorizado/i.test(await page.locator("body").innerText()); r[p] = bloqueada ? "bloqueada" : "se muestra"; if (p === "/pacientes") await foto(page, "ui-paciente-en-pacientes"); }
  73  |   med(Object.entries(r).map(([a, b]) => `${a} → ${b}`).join(" · ")); expect(Object.values(r)).toEqual(["bloqueada", "bloqueada", "bloqueada"]);
  74  | });
  75  | cp("CP-66", "La eliminación de un examen pide confirmación", { req: "RF-3.3", tipo: "Funcional (E2E)", tecnica: "Basada en especificación", entrada: "Administrador pulsa eliminar y cancela", esperado: "Diálogo de confirmación; al cancelar el examen se conserva", sev: "Media", cvss: "—", ref: "" }, async ({ page, med }) => {
  76  |   const e = await examenNuevo(T.medico, 2);
  77  |   await entrar(page, "admin"); await buscar(page, "16789456-K"); await page.getByRole("button", { name: "Eliminar examen" }).first().click();
  78  |   await expect(page.getByRole("dialog")).toBeVisible(); await page.waitForTimeout(300); await foto(page, "ui-confirmar-eliminacion"); await page.getByRole("button", { name: "Cancelar" }).click();
  79  |   const n = sql(`SELECT count(*) FROM examen_medico WHERE id=${e.id}`); med(`Diálogo mostrado; tras cancelar quedan ${n} registro(s)`); expect(n).toBe("1");
  80  | });
  81  | cp("CP-67", "Administrador consulta la auditoría en la interfaz", { req: "RF-5.1", tipo: "Funcional (E2E)", tecnica: "Caso de uso", entrada: "Menú Auditoría", esperado: "Tabla con usuario, acción y fecha", sev: "Alta", cvss: "—", ref: "" }, async ({ page, med }) => {
  82  |   await entrar(page, "admin"); await page.goto("/auditoria"); await expect(page.getByRole("row").nth(1)).toBeVisible(); await foto(page, "ui-auditoria");
  83  |   const c = await page.getByRole("columnheader").allInnerTexts(); med(`Columnas: ${c.map((x) => x.split("\n")[0].trim()).join(", ")}`); expect(c.length).toBeGreaterThanOrEqual(3);
  84  | });
  85  | cp("CP-68", "Neutralización de XSS almacenado", { req: "NFR-SEG-5", tipo: "Seguridad (E2E)", tecnica: "Predicción de errores", entrada: "Diagnóstico <img src=x onerror=…> y <script>", esperado: "El contenido se muestra como texto y no se ejecuta", sev: "Crítica", cvss: "—", ref: "CWE-79" }, async ({ page, med }) => {
  86  |   const e = await examenNuevo(T.medico, 1, { diagnosis: "[QA] <img src=x onerror=\"window.__xss=1\"><script>window.__xss=1</script>" });
  87  |   await entrar(page, "medico"); await page.goto(`/examenes/${e.id}`); await expect(page.getByText("onerror")).toBeVisible(); await foto(page, "ui-xss-neutralizado");
  88  |   const x = await page.evaluate(() => window.__xss ?? 0); med(`Ejecuciones del script: ${x}; se muestra como texto`); expect(x).toBe(0);
  89  | });
  90  | cp("CP-69", "La pantalla de acceso no publica credenciales", { req: "NFR-SEG-2 / NFR-SEG-5", tipo: "Seguridad (E2E)", tecnica: "Revisión exploratoria", entrada: "Abrir /login sin sesión", esperado: "Sin usuarios ni contraseñas visibles", sev: "Alta", cvss: "9.8", ref: "CWE-1392 · A02:2025" }, async ({ page, med }) => {
  91  |   await page.goto("/login"); await page.waitForLoadState("networkidle"); await page.waitForTimeout(600);
  92  |   const ver = async () => page.getByText("Usuarios predeterminados").isVisible();
  93  |   let v = await ver(); if (!v) { const g = page.getByRole("button", { name: /gu[ií]a/i }); if (await g.count()) { await g.first().click(); await page.waitForTimeout(500); v = await ver(); } }
> 94  |   await foto(page, "ui-login-credenciales"); med(v ? "El diálogo «Guía Inicial» muestra las credenciales de administrador, médico y paciente a cualquier visitante" : "Sin credenciales visibles"); expect(v).toBe(false);
      |                                                                                                                                                                                                               ^ Error: expect(received).toBe(expected) // Object.is equality
  95  | });
  96  | cp("CP-70", "Inicio de sesión y búsqueda usando solo el teclado", { req: "ERS 3.1.1 / NFR-USAB-1", tipo: "Usabilidad", tecnica: "Recorrido por teclado", entrada: "Tab y Enter desde /login", esperado: "Se completa el flujo sin ratón y con foco visible", sev: "Media", cvss: "—", ref: "WCAG 2.1.1 / 2.4.7" }, async ({ page, med }) => {
  97  |   await page.goto("/login"); await page.waitForTimeout(500); await page.keyboard.press("Escape"); await page.waitForTimeout(300);
  98  |   const foco = () => page.evaluate(() => document.activeElement?.getAttribute("data-testid")); let tabs = 0;
  99  |   while ((await foco()) !== "input-nombre-usuario" && tabs++ < 15) await page.keyboard.press("Tab");
  100 |   await page.keyboard.type("medico"); await page.keyboard.press("Tab"); await page.keyboard.type("medico"); await page.keyboard.press("Enter"); await page.waitForURL("**/home");
  101 |   await page.goto("/pacientes"); let t2 = 0; const etiqueta = () => page.evaluate(() => document.activeElement?.labels?.[0]?.innerText || ""); while (!(await etiqueta()).includes("RUT") && t2++ < 30) await page.keyboard.press("Tab");
  102 |   await page.keyboard.type("16789456-K"); await page.keyboard.press("Enter"); await expect(page.getByText("Información del Paciente")).toBeVisible();
  103 |   med(`Flujo completo con teclado (${tabs} Tab hasta usuario, ${t2} hasta la búsqueda)`);
  104 | });
  105 | cp("CP-80", "La ficha muestra la fecha de nacimiento registrada", { req: "RF-2.5", tipo: "Funcional (E2E)", tecnica: "Exploratoria, comparación con BD", entrada: "Ficha 16.789.456-K vista desde Chile (America/Santiago)", esperado: "La fecha en pantalla coincide con la de la BD", sev: "Alta", cvss: "—", ref: "CWE-682" }, async ({ page, med }) => {
  106 |   const db = sql("SELECT to_char(fecha_nacimiento,'DD-MM-YYYY') FROM pacientes WHERE rut='16789456-K'");
  107 |   await entrar(page, "medico"); await buscar(page, "16789456-K");
  108 |   const ui = (await page.getByText("Fecha de Nacimiento:").locator("..").innerText()).split(":")[1].trim();
  109 |   med(`BD: ${db}; pantalla: ${ui}`, db, ui); expect(ui).toBe(db);
  110 | });
  111 | 
```
# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: accesibilidad.spec.mjs >> CP-71 Accesibilidad automática WCAG 2.2 AA
- Location: tests\base.mjs:71:3

# Error details

```
Error: expect(received).toEqual(expected) // deep equality

- Expected  -   1
+ Received  + 101

- Array []
+ Array [
+   Object {
+     "ayuda": "Elements must meet minimum color contrast ratio thresholds",
+     "detalle": "Element has insufficient color contrast of 3.98 (foreground color: #ffffff, background color: #c5652c, font size: 11.8pt (15.75px), font weight: normal). Expected contrast ratio of 4.5:1",
+     "ejemplo": "<button type=\"submit\" data-testid=\"button-login\" class=\"w-full text-white mt-4 py-3 text-lg font-semibold bg-secondary rounded-lg hover:bg-primary hover:shadow-",
+     "impacto": "serious",
+     "nodos": 3,
+     "pagina": "Login",
+     "regla": "color-contrast",
+   },
+   Object {
+     "ayuda": "Elements must meet minimum color contrast ratio thresholds",
+     "detalle": "Element has insufficient color contrast of 1.14 (foreground color: #3293ba, background color: #c5652c, font size: 11.8pt (15.75px), font weight: normal). Expected contrast ratio of 4.5:1",
+     "ejemplo": "<button type=\"submit\" data-testid=\"button-registro-crear-cuenta\" class=\"w-full mt-4 py-3 text-lg font-semibold bg-secondary text-primary rounded-lg hover:bg-[#e",
+     "impacto": "serious",
+     "nodos": 2,
+     "pagina": "Registro",
+     "regla": "color-contrast",
+   },
+   Object {
+     "ayuda": "Elements must meet minimum color contrast ratio thresholds",
+     "detalle": "Element has insufficient color contrast of 3.48 (foreground color: #3293ba, background color: #ffffff, font size: 9.2pt (12.25px), font weight: normal). Expected contrast ratio of 4.5:1",
+     "ejemplo": "<button class=\"MuiButtonBase-root MuiTab-root MuiTab-labelIcon MuiTab-textColorPrimary Mui-selected !min-h-[auto] !h-auto !pt-4 css-ai51ke\" tabindex=\"0\" type=\"b",
+     "impacto": "serious",
+     "nodos": 3,
+     "pagina": "Inicio",
+     "regla": "color-contrast",
+   },
+   Object {
+     "ayuda": "Elements must meet minimum color contrast ratio thresholds",
+     "detalle": "Element has insufficient color contrast of 3.13 (foreground color: #3293ba, background color: #edf4f4, font size: 9.2pt (12.25px), font weight: normal). Expected contrast ratio of 4.5:1",
+     "ejemplo": "<a class=\"MuiButtonBase-root MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary css-19kme2",
+     "impacto": "serious",
+     "nodos": 2,
+     "pagina": "Pacientes",
+     "regla": "color-contrast",
+   },
+   Object {
+     "ayuda": "Elements must meet minimum color contrast ratio thresholds",
+     "detalle": "Element has insufficient color contrast of 3.13 (foreground color: #3293ba, background color: #edf4f4, font size: 9.2pt (12.25px), font weight: normal). Expected contrast ratio of 4.5:1",
+     "ejemplo": "<a class=\"MuiButtonBase-root MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary css-19kme2",
+     "impacto": "serious",
+     "nodos": 2,
+     "pagina": "Exámenes",
+     "regla": "color-contrast",
+   },
+   Object {
+     "ayuda": "All touch targets must be 24px large, or leave sufficient space",
+     "detalle": "Target has insufficient size (26px by 18px, should be at least 24px by 24px)",
+     "ejemplo": "<span class=\"MuiButtonBase-root MuiTableSortLabel-root Mui-active MuiTableSortLabel-directionAsc css-1tr0gyj\" tabindex=\"0\" role=\"button\" aria-label=\"Ordenar por",
+     "impacto": "serious",
+     "nodos": 5,
+     "pagina": "Exámenes",
+     "regla": "target-size",
+   },
+   Object {
+     "ayuda": "Elements must meet minimum color contrast ratio thresholds",
+     "detalle": "Element has insufficient color contrast of 3.13 (foreground color: #3293ba, background color: #edf4f4, font size: 9.2pt (12.25px), font weight: normal). Expected contrast ratio of 4.5:1",
+     "ejemplo": "<a class=\"MuiButtonBase-root MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary css-19kme2",
+     "impacto": "serious",
+     "nodos": 1,
+     "pagina": "Mis Resultados",
+     "regla": "color-contrast",
+   },
+   Object {
+     "ayuda": "Elements must meet minimum color contrast ratio thresholds",
+     "detalle": "Element has insufficient color contrast of 3.13 (foreground color: #3293ba, background color: #edf4f4, font size: 9.2pt (12.25px), font weight: normal). Expected contrast ratio of 4.5:1",
+     "ejemplo": "<a class=\"MuiButtonBase-root MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary css-19kme2",
+     "impacto": "serious",
+     "nodos": 2,
+     "pagina": "Usuarios",
+     "regla": "color-contrast",
+   },
+   Object {
+     "ayuda": "All touch targets must be 24px large, or leave sufficient space",
+     "detalle": "Target has insufficient size (26px by 18px, should be at least 24px by 24px)",
+     "ejemplo": "<span class=\"MuiButtonBase-root MuiTableSortLabel-root Mui-active MuiTableSortLabel-directionAsc css-1tr0gyj\" tabindex=\"0\" role=\"button\" aria-label=\"Ordenar por",
+     "impacto": "serious",
+     "nodos": 4,
+     "pagina": "Usuarios",
+     "regla": "target-size",
+   },
+   Object {
+     "ayuda": "Elements must meet minimum color contrast ratio thresholds",
+     "detalle": "Element has insufficient color contrast of 3.13 (foreground color: #3293ba, background color: #edf4f4, font size: 9.2pt (12.25px), font weight: normal). Expected contrast ratio of 4.5:1",
+     "ejemplo": "<a class=\"MuiButtonBase-root MuiButton-root MuiButton-text MuiButton-textPrimary MuiButton-sizeMedium MuiButton-textSizeMedium MuiButton-colorPrimary css-19kme2",
+     "impacto": "serious",
+     "nodos": 1,
+     "pagina": "Auditoría",
+     "regla": "color-contrast",
+   },
+   Object {
+     "ayuda": "All touch targets must be 24px large, or leave sufficient space",
+     "detalle": "Target has insufficient size (26px by 18px, should be at least 24px by 24px)",
+     "ejemplo": "<span class=\"MuiButtonBase-root MuiTableSortLabel-root Mui-active MuiTableSortLabel-directionAsc css-1tr0gyj\" tabindex=\"0\" role=\"button\" aria-label=\"Ordenar por",
+     "impacto": "serious",
+     "nodos": 4,
+     "pagina": "Auditoría",
+     "regla": "target-size",
+   },
+ ]
```

# Page snapshot

```yaml
- generic [ref=f13e2]:
  - region "Notifications alt+T"
  - generic [ref=f13e3]:
    - banner [ref=f13e4]:
      - generic [ref=f13e5]:
        - link [ref=f13e7] [cursor=pointer]:
          - /url: /home
          - img "Logo del Sistema Médico" [ref=f13e8]
        - navigation "Navegación principal" [ref=f13e9]:
          - link "Ir a undefined" [ref=f13e10] [cursor=pointer]:
            - /url: /home
          - link "Ir a Pacientes" [ref=f13e14] [cursor=pointer]:
            - /url: /pacientes
            - text: Pacientes
          - link "Ir a Exámenes Médicos" [ref=f13e18] [cursor=pointer]:
            - /url: /examenes
            - text: Exámenes Médicos
          - link "Ir a Auditoría" [ref=f13e22] [cursor=pointer]:
            - /url: ""
            - text: Auditoría
          - link "Ir a Usuarios" [ref=f13e26] [cursor=pointer]:
            - /url: /usuarios
            - text: Usuarios
        - generic [ref=f13e30]:
          - generic [ref=f13e32]:
            - paragraph [ref=f13e33]: admin
            - generic [ref=f13e34]: admin
          - button "Menú de usuario" [ref=f13e35] [cursor=pointer]
    - main [ref=f13e38]:
      - generic [ref=f13e40]:
        - generic [ref=f13e44]:
          - heading "Auditoría" [level=5] [ref=f13e45]
          - generic [ref=f13e46]: Historial completo de todas las acciones realizadas en el sistema. Rastrea cambios, creaciones y eliminaciones.
        - generic [ref=f13e49]:
          - table [ref=f13e51]:
            - rowgroup [ref=f13e52]:
              - row [ref=f13e53]:
                - columnheader "ID Ordenar por ID ascendente Columna de acciones" [ref=f13e54]:
                  - generic [ref=f13e55]:
                    - generic [ref=f13e56] [cursor=pointer]:
                      - generic [ref=f13e57]: ID
                      - generic "Ordenar por ID ascendente" [ref=f13e58]:
                        - button "Ordenar por ID ascendente" [ref=f13e59]
                        - generic: "0"
                    - button "Columna de acciones" [ref=f13e63] [cursor=pointer]
                - columnheader "Acción Ordenar por Acción ascendente Columna de acciones" [ref=f13e66]:
                  - generic [ref=f13e67]:
                    - generic [ref=f13e68] [cursor=pointer]:
                      - generic [ref=f13e69]: Acción
                      - generic "Ordenar por Acción ascendente" [ref=f13e70]:
                        - button "Ordenar por Acción ascendente" [ref=f13e71]
                        - generic: "0"
                    - button "Columna de acciones" [ref=f13e75] [cursor=pointer]
                - columnheader "Usuario Ordenar por Usuario ascendente Columna de acciones" [ref=f13e78]:
                  - generic [ref=f13e79]:
                    - generic [ref=f13e80] [cursor=pointer]:
                      - generic [ref=f13e81]: Usuario
                      - generic "Ordenar por Usuario ascendente" [ref=f13e82]:
                        - button "Ordenar por Usuario ascendente" [ref=f13e83]
                        - generic: "0"
                    - button "Columna de acciones" [ref=f13e87] [cursor=pointer]
                - columnheader "Fecha y Hora Ordenar por Fecha y Hora ascendente Columna de acciones" [ref=f13e90]:
                  - generic [ref=f13e91]:
                    - generic [ref=f13e92] [cursor=pointer]:
                      - generic [ref=f13e93]: Fecha y Hora
                      - generic "Ordenar por Fecha y Hora ascendente" [ref=f13e94]:
                        - button "Ordenar por Fecha y Hora ascendente" [ref=f13e95]
                        - generic: "0"
                    - button "Columna de acciones" [ref=f13e99] [cursor=pointer]
            - rowgroup [ref=f13e102]:
              - row [ref=f13e103]:
                - cell "#425" [ref=f13e104]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e105]'
                - cell [ref=f13e106]:
                  - paragraph [ref=f13e107]: admin
                - cell [ref=f13e108]:
                  - paragraph [ref=f13e112]: 13 dic 2026, 18:50
              - row [ref=f13e113]:
                - cell "#424" [ref=f13e114]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e115]'
                - cell [ref=f13e116]:
                  - paragraph [ref=f13e117]: paciente
                - cell [ref=f13e118]:
                  - paragraph [ref=f13e122]: 13 dic 2026, 18:50
              - row [ref=f13e123]:
                - cell "#423" [ref=f13e124]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e125]'
                - cell [ref=f13e126]:
                  - paragraph [ref=f13e127]: medico
                - cell [ref=f13e128]:
                  - paragraph [ref=f13e132]: 13 dic 2026, 18:50
              - row [ref=f13e133]:
                - cell "#422" [ref=f13e134]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e135]'
                - cell [ref=f13e136]:
                  - paragraph [ref=f13e137]: medico
                - cell [ref=f13e138]:
                  - paragraph [ref=f13e142]: 13 dic 2026, 18:50
              - row [ref=f13e143]:
                - cell "#421" [ref=f13e144]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e145]'
                - cell [ref=f13e146]:
                  - paragraph [ref=f13e147]: medico
                - cell [ref=f13e148]:
                  - paragraph [ref=f13e152]: 13 dic 2026, 18:50
              - row [ref=f13e153]:
                - cell "#420" [ref=f13e154]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e155]'
                - cell [ref=f13e156]:
                  - paragraph [ref=f13e157]: paciente
                - cell [ref=f13e158]:
                  - paragraph [ref=f13e162]: 13 dic 2026, 18:50
              - row [ref=f13e163]:
                - cell "#419" [ref=f13e164]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e165]'
                - cell [ref=f13e166]:
                  - paragraph [ref=f13e167]: medico
                - cell [ref=f13e168]:
                  - paragraph [ref=f13e172]: 13 dic 2026, 18:50
              - row [ref=f13e173]:
                - cell "#418" [ref=f13e174]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e175]'
                - cell [ref=f13e176]:
                  - paragraph [ref=f13e177]: admin
                - cell [ref=f13e178]:
                  - paragraph [ref=f13e182]: 13 dic 2026, 18:50
              - row [ref=f13e183]:
                - cell "#417" [ref=f13e184]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e185]'
                - cell [ref=f13e186]:
                  - paragraph [ref=f13e187]: medico
                - cell [ref=f13e188]:
                  - paragraph [ref=f13e192]: 13 dic 2026, 18:50
              - row [ref=f13e193]:
                - cell "#416" [ref=f13e194]
                - 'cell "EXAMENES_CREAR: creó examen médico ID 49 para paciente ID 1" [ref=f13e195]'
                - cell [ref=f13e196]:
                  - paragraph [ref=f13e197]: medico
                - cell [ref=f13e198]:
                  - paragraph [ref=f13e202]: 13 dic 2026, 18:50
          - generic [ref=f13e206]:
            - generic [ref=f13e207]:
              - generic [ref=f13e208]: Filas por página
              - generic [ref=f13e209]:
                - combobox "Filas por página" [ref=f13e210] [cursor=pointer]: "10"
                - textbox [aria-hidden]: "10"
            - generic [ref=f13e211]: 1-10 de 424
            - generic [ref=f13e212]:
              - generic "Ir a la primera página" [ref=f13e213]:
                - button "Ir a la primera página" [disabled]
              - generic "Regresar a la pagina anterior" [ref=f13e214]:
                - button "Regresar a la pagina anterior" [disabled]
              - generic "Ir a la página siguiente" [ref=f13e215]:
                - button "Ir a la página siguiente" [ref=f13e216] [cursor=pointer]
              - generic "Ir a la última página" [ref=f13e219]:
                - button "Ir a la última página" [ref=f13e220] [cursor=pointer]
    - contentinfo [ref=f13e223]:
      - generic [ref=f13e224]:
        - generic [ref=f13e225]:
          - generic [ref=f13e226]:
            - link [ref=f13e227] [cursor=pointer]:
              - /url: /home
              - img "Logo del Sistema Médico" [ref=f13e228]
            - paragraph [ref=f13e229]: Sistema de gestión de exámenes médicos. Administra pacientes, exámenes y resultados de manera eficiente y segura.
          - generic [ref=f13e230]:
            - generic [ref=f13e231]:
              - heading "Enlaces Rápidos" [level=6] [ref=f13e232]
              - generic [ref=f13e233]:
                - link "Inicio" [ref=f13e234] [cursor=pointer]:
                  - /url: /home
                - link "Pacientes" [ref=f13e235] [cursor=pointer]:
                  - /url: /pacientes
                - link "Exámenes" [ref=f13e236] [cursor=pointer]:
                  - /url: /examenes
            - generic [ref=f13e237]:
              - heading "Información" [level=6] [ref=f13e238]
              - generic [ref=f13e239]:
                - link "Acerca de" [ref=f13e240] [cursor=pointer]:
                  - /url: /acerca-de
                - link "Ayuda" [ref=f13e241] [cursor=pointer]:
                  - /url: /ayuda
                - link "Mi Cuenta" [ref=f13e242] [cursor=pointer]:
                  - /url: /usuarios/1/editar
          - generic [ref=f13e243]:
            - heading "Contacto" [level=6] [ref=f13e244]
            - generic [ref=f13e245]:
              - paragraph [ref=f13e249]: contacto@cuidarteplus.cl
              - paragraph [ref=f13e253]: +56 9 1234 5678
              - paragraph [ref=f13e257]: Santiago, Chile
        - separator [ref=f13e258]
        - generic [ref=f13e259]:
          - paragraph [ref=f13e260]: © 2026 cuidarteplus. Todos los derechos reservados.
          - generic [ref=f13e261]:
            - link "Política de Privacidad" [ref=f13e262] [cursor=pointer]:
              - /url: /politica-privacidad
            - link "Términos de Uso" [ref=f13e263] [cursor=pointer]:
              - /url: /terminos-uso
```

# Test source

```ts
  1  | import fs from "node:fs";
  2  | import AxeBuilder from "@axe-core/playwright";
  3  | import { test, expect, cp, entrar, foto } from "./base.mjs";
  4  | 
  5  | const PAG = [["Login", "/login", null], ["Registro", "/registro", null], ["Inicio", "/home", "medico"], ["Pacientes", "/pacientes", "medico"], ["Exámenes", "/examenes", "medico"], ["Mis Resultados", "/mis-resultados", "paciente"], ["Usuarios", "/usuarios", "admin"], ["Auditoría", "/auditoria", "admin"]];
  6  | cp("CP-71", "Accesibilidad automática WCAG 2.2 AA", { req: "ERS 3.1.1 / NFR-USAB-1", tipo: "Usabilidad", tecnica: "Evaluación con axe-core", entrada: "8 páginas, reglas WCAG 2.0 a 2.2 A y AA", esperado: "0 incumplimientos críticos o serios", sev: "Media", cvss: "—", ref: "WCAG 2.2" }, async ({ page, med }) => {
  7  |   const r = []; let rol;
  8  |   for (const [nombre, ruta, u] of PAG) {
  9  |     if (u && u !== rol) { await page.goto("/login"); await page.evaluate(() => localStorage.clear()); await entrar(page, (rol = u)); }
  10 |     await page.goto(ruta); await page.waitForLoadState("networkidle"); await page.waitForTimeout(500);
  11 |     const a = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();
  12 |     for (const v of a.violations) r.push({ pagina: nombre, regla: v.id, impacto: v.impact, nodos: v.nodes.length, ayuda: v.help, ejemplo: v.nodes[0].html.slice(0, 160), detalle: v.nodes[0].any[0]?.message });
  13 |   }
  14 |   fs.writeFileSync(new URL("../../reports/axe.json", import.meta.url), JSON.stringify(r, null, 2));
  15 |   const g = r.filter((x) => ["critical", "serious"].includes(x.impacto)); const porRegla = [...new Set(g.map((x) => x.regla))].map((k) => `${k} (${g.filter((x) => x.regla === k).reduce((s, x) => s + x.nodos, 0)} elementos)`);
> 16 |   med(`${g.length} incumplimientos críticos o serios en ${new Set(g.map((x) => x.pagina)).size} de 8 páginas: ${porRegla.join(", ")}`, ...r.map((x) => `${x.pagina}: ${x.regla} [${x.impacto}] ×${x.nodos}`)); expect(g).toEqual([]);
     |                                                                                                                                                                                                                          ^ Error: expect(received).toEqual(expected) // deep equality
  17 | });
  18 | cp("CP-72", "Tamaño de letra e idioma de la página", { req: "ERS 3.1.1", tipo: "Usabilidad", tecnica: "Medición en el DOM", entrada: "Letra mínima visible en 8 páginas y atributo lang", esperado: "Letra ≥ 12 px y lang = es", sev: "Baja", cvss: "—", ref: "WCAG 3.1.1" }, async ({ page, med }) => {
  19 |   let min = 99, donde = ""; let rol;
  20 |   for (const [nombre, ruta, u] of PAG) {
  21 |     if (u && u !== rol) { await page.goto("/login"); await page.evaluate(() => localStorage.clear()); await entrar(page, (rol = u)); }
  22 |     await page.goto(ruta); await page.waitForLoadState("networkidle"); if (ruta === "/pacientes") { await page.getByLabel("Buscar por RUT").fill("16789456-K"); await page.waitForTimeout(400); }
  23 |     const m = await page.evaluate(() => { const w = document.createTreeWalker(document.body, 4); let m = 99, t = ""; while (w.nextNode()) { const e = w.currentNode.parentElement; if (w.currentNode.textContent.trim() && e.offsetParent && getComputedStyle(e).visibility === "visible" && !e.closest("legend,script,style")) { const f = Math.round(parseFloat(getComputedStyle(e).fontSize) * (e.offsetHeight ? e.getBoundingClientRect().height / e.offsetHeight : 1) * 10) / 10; if (f >= 1 && f < m) { m = f; t = w.currentNode.textContent.trim().slice(0, 30); } } } return [m, t]; });
  24 |     if (m[0] < min) { min = m[0]; donde = `${nombre}: «${m[1]}»`; }
  25 |   }
  26 |   const lang = await page.evaluate(() => document.documentElement.lang); med(`Letra mínima ${min}px (${donde}); lang="${lang}"`); expect(min).toBeGreaterThanOrEqual(12); expect(lang).toMatch(/^es/);
  27 | });
  28 | for (const [id, disp, w, h] of [["CP-73", "móvil 360 × 800", 360, 800], ["CP-74", "tableta 768 × 1024", 768, 1024]]) {
  29 |   cp(id, `Diseño adaptable en ${disp}`, { req: "NFR-COMPAT-2", tipo: "Compatibilidad", tecnica: "Medición de desborde", entrada: `8 páginas a ${w} px de ancho`, esperado: "Sin desborde horizontal y formulario de acceso utilizable (≥ 80 % del ancho en móvil)", sev: "Media", cvss: "—", ref: "WCAG 1.4.10" }, async ({ page, med }) => {
  30 |     await page.setViewportSize({ width: w, height: h }); const mal = []; let rol, campo;
  31 |     for (const [nombre, ruta, u] of PAG) {
  32 |       if (u && u !== rol) { await page.goto("/login"); await page.evaluate(() => localStorage.clear()); await entrar(page, (rol = u)); }
  33 |       await page.goto(ruta); await page.waitForLoadState("networkidle"); await page.waitForTimeout(300);
  34 |       if (ruta === "/login") { await page.keyboard.press("Escape"); await page.waitForTimeout(300); campo = (await page.getByTestId("input-nombre-usuario").boundingBox()).width; }
  35 |       const d = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (d > 1) mal.push(`${nombre} (+${d}px)`);
  36 |       if (["/login", "/pacientes"].includes(ruta)) await foto(page, `resp-${w}-${ruta.slice(1)}`);
  37 |     }
  38 |     med(`Desborde: ${mal.join(", ") || "ninguno"}; campo de usuario de ${Math.round(campo)} px (${Math.round((campo / w) * 100)} % del ancho)`); expect(mal).toEqual([]); if (w < 400) expect(campo / w).toBeGreaterThanOrEqual(0.8);
  39 |   });
  40 | }
  41 | 
```
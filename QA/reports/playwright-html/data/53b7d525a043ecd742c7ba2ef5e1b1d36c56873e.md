# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: accesibilidad.spec.mjs >> CP-73 Diseño adaptable en móvil 360 × 800
- Location: tests\base.mjs:71:3

# Error details

```
Error: expect(received).toBeGreaterThanOrEqual(expected)

Expected: >= 0.8
Received:    0.34444444444444444
```

# Page snapshot

```yaml
- generic [ref=f13e2]:
  - region "Notifications alt+T"
  - generic [ref=f13e3]:
    - banner [ref=f13e4]:
      - generic [ref=f13e5]:
        - generic [ref=f13e6]:
          - button "Abrir menú de navegación" [ref=f13e7] [cursor=pointer]
          - link [ref=f13e10] [cursor=pointer]:
            - /url: /home
            - img "Logo del Sistema Médico" [ref=f13e11]
        - button "Menú de usuario" [ref=f13e13] [cursor=pointer]
    - main [ref=f13e16]:
      - generic [ref=f13e18]:
        - generic [ref=f13e22]:
          - heading "Auditoría" [level=5] [ref=f13e23]
          - generic [ref=f13e24]: Historial completo de todas las acciones realizadas en el sistema. Rastrea cambios, creaciones y eliminaciones.
        - generic [ref=f13e27]:
          - table [ref=f13e29]:
            - rowgroup [ref=f13e30]:
              - row [ref=f13e31]:
                - columnheader "ID Ordenar por ID ascendente Columna de acciones" [ref=f13e32]:
                  - generic [ref=f13e33]:
                    - generic [ref=f13e34] [cursor=pointer]:
                      - generic [ref=f13e35]: ID
                      - generic "Ordenar por ID ascendente" [ref=f13e36]:
                        - button "Ordenar por ID ascendente" [ref=f13e37]
                        - generic: "0"
                    - button "Columna de acciones" [ref=f13e41] [cursor=pointer]
                - columnheader "Acción Ordenar por Acción ascendente Columna de acciones" [ref=f13e44]:
                  - generic [ref=f13e45]:
                    - generic [ref=f13e46] [cursor=pointer]:
                      - generic [ref=f13e47]: Acción
                      - generic "Ordenar por Acción ascendente" [ref=f13e48]:
                        - button "Ordenar por Acción ascendente" [ref=f13e49]
                        - generic: "0"
                    - button "Columna de acciones" [ref=f13e53] [cursor=pointer]
                - columnheader "Usuario Ordenar por Usuario ascendente Columna de acciones" [ref=f13e56]:
                  - generic [ref=f13e57]:
                    - generic [ref=f13e58] [cursor=pointer]:
                      - generic [ref=f13e59]: Usuario
                      - generic "Ordenar por Usuario ascendente" [ref=f13e60]:
                        - button "Ordenar por Usuario ascendente" [ref=f13e61]
                        - generic: "0"
                    - button "Columna de acciones" [ref=f13e65] [cursor=pointer]
                - columnheader "Fecha y Hora Ordenar por Fecha y Hora ascendente Columna de acciones" [ref=f13e68]:
                  - generic [ref=f13e69]:
                    - generic [ref=f13e70] [cursor=pointer]:
                      - generic [ref=f13e71]: Fecha y Hora
                      - generic "Ordenar por Fecha y Hora ascendente" [ref=f13e72]:
                        - button "Ordenar por Fecha y Hora ascendente" [ref=f13e73]
                        - generic: "0"
                    - button "Columna de acciones" [ref=f13e77] [cursor=pointer]
            - rowgroup [ref=f13e80]:
              - row [ref=f13e81]:
                - cell "#431" [ref=f13e82]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e83]'
                - cell [ref=f13e84]:
                  - paragraph [ref=f13e85]: admin
                - cell [ref=f13e86]:
                  - paragraph [ref=f13e90]: 13 dic 2026, 18:51
              - row [ref=f13e91]:
                - cell "#430" [ref=f13e92]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e93]'
                - cell [ref=f13e94]:
                  - paragraph [ref=f13e95]: paciente
                - cell [ref=f13e96]:
                  - paragraph [ref=f13e100]: 13 dic 2026, 18:51
              - row [ref=f13e101]:
                - cell "#429" [ref=f13e102]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e103]'
                - cell [ref=f13e104]:
                  - paragraph [ref=f13e105]: medico
                - cell [ref=f13e106]:
                  - paragraph [ref=f13e110]: 13 dic 2026, 18:51
              - row [ref=f13e111]:
                - cell "#428" [ref=f13e112]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e113]'
                - cell [ref=f13e114]:
                  - paragraph [ref=f13e115]: admin
                - cell [ref=f13e116]:
                  - paragraph [ref=f13e120]: 13 dic 2026, 18:51
              - row [ref=f13e121]:
                - cell "#427" [ref=f13e122]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e123]'
                - cell [ref=f13e124]:
                  - paragraph [ref=f13e125]: paciente
                - cell [ref=f13e126]:
                  - paragraph [ref=f13e130]: 13 dic 2026, 18:51
              - row [ref=f13e131]:
                - cell "#426" [ref=f13e132]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e133]'
                - cell [ref=f13e134]:
                  - paragraph [ref=f13e135]: medico
                - cell [ref=f13e136]:
                  - paragraph [ref=f13e140]: 13 dic 2026, 18:51
              - row [ref=f13e141]:
                - cell "#425" [ref=f13e142]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e143]'
                - cell [ref=f13e144]:
                  - paragraph [ref=f13e145]: admin
                - cell [ref=f13e146]:
                  - paragraph [ref=f13e150]: 13 dic 2026, 18:50
              - row [ref=f13e151]:
                - cell "#424" [ref=f13e152]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e153]'
                - cell [ref=f13e154]:
                  - paragraph [ref=f13e155]: paciente
                - cell [ref=f13e156]:
                  - paragraph [ref=f13e160]: 13 dic 2026, 18:50
              - row [ref=f13e161]:
                - cell "#423" [ref=f13e162]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e163]'
                - cell [ref=f13e164]:
                  - paragraph [ref=f13e165]: medico
                - cell [ref=f13e166]:
                  - paragraph [ref=f13e170]: 13 dic 2026, 18:50
              - row [ref=f13e171]:
                - cell "#422" [ref=f13e172]
                - 'cell "LOGIN: usuario inició sesión" [ref=f13e173]'
                - cell [ref=f13e174]:
                  - paragraph [ref=f13e175]: medico
                - cell [ref=f13e176]:
                  - paragraph [ref=f13e180]: 13 dic 2026, 18:50
          - generic [ref=f13e184]:
            - generic [ref=f13e185]:
              - generic [ref=f13e186]: Filas por página
              - combobox "Filas por página" [ref=f13e188] [cursor=pointer]:
                - option "5"
                - option "10" [selected]
                - option "15"
                - option "20"
                - option "25"
                - option "30"
                - option "50"
                - option "100"
            - generic [ref=f13e189]: 1-10 de 430
            - generic [ref=f13e190]:
              - generic "Ir a la primera página" [ref=f13e191]:
                - button "Ir a la primera página" [disabled]
              - generic "Regresar a la pagina anterior" [ref=f13e192]:
                - button "Regresar a la pagina anterior" [disabled]
              - generic "Ir a la página siguiente" [ref=f13e193]:
                - button "Ir a la página siguiente" [ref=f13e194] [cursor=pointer]
              - generic "Ir a la última página" [ref=f13e197]:
                - button "Ir a la última página" [ref=f13e198] [cursor=pointer]
    - contentinfo [ref=f13e201]:
      - generic [ref=f13e202]:
        - generic [ref=f13e203]:
          - generic [ref=f13e204]:
            - link [ref=f13e205] [cursor=pointer]:
              - /url: /home
              - img "Logo del Sistema Médico" [ref=f13e206]
            - paragraph [ref=f13e207]: Sistema de gestión de exámenes médicos. Administra pacientes, exámenes y resultados de manera eficiente y segura.
          - generic [ref=f13e208]:
            - generic [ref=f13e209]:
              - heading "Enlaces Rápidos" [level=6] [ref=f13e210]
              - generic [ref=f13e211]:
                - link "Inicio" [ref=f13e212] [cursor=pointer]:
                  - /url: /home
                - link "Pacientes" [ref=f13e213] [cursor=pointer]:
                  - /url: /pacientes
                - link "Exámenes" [ref=f13e214] [cursor=pointer]:
                  - /url: /examenes
            - generic [ref=f13e215]:
              - heading "Información" [level=6] [ref=f13e216]
              - generic [ref=f13e217]:
                - link "Acerca de" [ref=f13e218] [cursor=pointer]:
                  - /url: /acerca-de
                - link "Ayuda" [ref=f13e219] [cursor=pointer]:
                  - /url: /ayuda
                - link "Mi Cuenta" [ref=f13e220] [cursor=pointer]:
                  - /url: /usuarios/1/editar
          - generic [ref=f13e221]:
            - heading "Contacto" [level=6] [ref=f13e222]
            - generic [ref=f13e223]:
              - paragraph [ref=f13e227]: contacto@cuidarteplus.cl
              - paragraph [ref=f13e231]: +56 9 1234 5678
              - paragraph [ref=f13e235]: Santiago, Chile
        - separator [ref=f13e236]
        - generic [ref=f13e237]:
          - paragraph [ref=f13e238]: © 2026 cuidarteplus. Todos los derechos reservados.
          - generic [ref=f13e239]:
            - link "Política de Privacidad" [ref=f13e240] [cursor=pointer]:
              - /url: /politica-privacidad
            - link "Términos de Uso" [ref=f13e241] [cursor=pointer]:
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
  16 |   med(`${g.length} incumplimientos críticos o serios en ${new Set(g.map((x) => x.pagina)).size} de 8 páginas: ${porRegla.join(", ")}`, ...r.map((x) => `${x.pagina}: ${x.regla} [${x.impacto}] ×${x.nodos}`)); expect(g).toEqual([]);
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
> 38 |     med(`Desborde: ${mal.join(", ") || "ninguno"}; campo de usuario de ${Math.round(campo)} px (${Math.round((campo / w) * 100)} % del ancho)`); expect(mal).toEqual([]); if (w < 400) expect(campo / w).toBeGreaterThanOrEqual(0.8);
     |                                                                                                                                                                                                          ^ Error: expect(received).toBeGreaterThanOrEqual(expected)
  39 |   });
  40 | }
  41 | 
```
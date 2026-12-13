// Genera la presentación de defensa. Uso: node presentacion.js <ruta de apply_theme.js>
const path = require("path"), fs = require("fs");
const Pptx = require("pptxgenjs"), { imageSize } = { imageSize: (f) => { const b = fs.readFileSync(f); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; } };
const { applyTheme } = require(process.argv[2]);
const QA = path.resolve(__dirname, ".."), img = (r) => path.join(QA, r), rep = (f) => JSON.parse(fs.readFileSync(path.join(QA, "reports", f), "utf8"));
const p95 = (x) => Math.round(rep(`k6-${x}.json`).total["p(95)"]);

const THEME = { name: "Cuidarte QA", headFontFace: "Arial", bodyFontFace: "Arial", colors: { dk1: "1E2A32", lt1: "FFFFFF", dk2: "12343F", lt2: "EEF4F6", accent1: "1F6F8B", accent2: "B5521F", accent3: "2E8B57", accent4: "C0392B", accent5: "DCEBF0", accent6: "FBE9E0", hlink: "1F6F8B", folHlink: "5B4B8A" } };
const pres = new Pptx(); pres.layout = "LAYOUT_WIDE"; pres.theme = { headFontFace: "Arial", bodyFontFace: "Arial" };
pres.title = "Defensa del plan de pruebas de Cuidarte+"; pres.author = "Matías Alejandro Araos Urra"; pres.lang = "es-CL";
const C = pres.SchemeColor, T = C.text1, W = C.background1, DK = C.text2;

const ph = (name, type, x, y, w, h, o) => ({ placeholder: { options: { name, type, x, y, w, h, margin: 0, ...o }, text: "" } });
pres.defineSlideMaster({ title: "Portada", background: { color: DK }, objects: [ph("title", "title", 0.8, 1.9, 11.7, 1.7, { fontSize: 44, bold: true, color: W, align: "left", valign: "bottom" }), ph("body", "body", 0.8, 3.85, 11.7, 1.0, { fontSize: 20, color: C.accent5, align: "left", valign: "top" })] });
pres.defineSlideMaster({ title: "Contenido", background: { color: W }, slideNumber: { x: 12.2, y: 6.98, w: 0.6, h: 0.3, fontSize: 10, color: T, align: "right" }, objects: [ph("title", "title", 0.6, 0.4, 12.1, 0.9, { fontSize: 32, bold: true, color: DK, align: "left", valign: "middle" }), { text: { text: "Cuidarte+ · Defensa del plan de pruebas", options: { x: 0.6, y: 6.98, w: 6, h: 0.3, fontSize: 10, color: T, margin: 0 } } }] });
pres.defineSlideMaster({ title: "Cierre", background: { color: DK }, objects: [ph("title", "title", 0.8, 0.6, 11.7, 0.9, { fontSize: 36, bold: true, color: W, align: "left", valign: "middle" })] });

let sec = "";
const seccion = (t) => { sec = t; pres.addSection({ title: t }); };
const lam = (titulo, notas, m = "Contenido") => { const s = pres.addSlide({ masterName: m, sectionTitle: sec }); s.addText(titulo, { placeholder: "title" }); s.addNotes(notas); return s; };
const txt = (s, t, x, y, w, h, o = {}) => s.addText(t, { isTextBox: true, x, y, w, h, fontSize: 16, color: T, margin: 0, valign: "top", ...o });
const caja = (s, x, y, w, h, color = C.background2) => s.addShape(pres.ShapeType.roundRect, { x, y, w, h, rectRadius: 0.08, fill: { color }, line: { color, width: 0 } });
const tarjeta = (s, x, y, w, h, tit, cuerpo, o = {}) => { caja(s, x, y, w, h, o.fondo); txt(s, tit, x + 0.25, y + 0.2, w - 0.5, 0.4, { fontSize: o.ft || 18, bold: true, color: o.ct || C.accent1 }); txt(s, cuerpo, x + 0.25, y + 0.2 + (o.dy || 0.48), w - 0.5, h - 0.35 - (o.dy || 0.48), { fontSize: o.fs || 15, color: o.cc || T }); };
const foto = (s, r, x, y, w, h, alt) => { const i = imageSize(img(r)), k = Math.min(w / i.w, h / i.h); s.addImage({ path: img(r), x: x + (w - i.w * k) / 2, y, w: i.w * k, h: i.h * k, altText: alt }); };
const lista = (s, items, x, y, w, h, o = {}) => txt(s, items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1, paraSpaceAfter: 9 } })), x, y, w, h, o);
const tabla = (s, cab, filas, x, y, w, colW, o = {}) => s.addTable([cab.map((t) => ({ text: t, options: { bold: true, color: W, fill: { color: C.accent1 } } })), ...filas.map((f, i) => f.map((c) => (typeof c === "string" ? { text: c, options: { fill: { color: i % 2 ? C.background2 : W } } } : { text: c.t, options: { bold: true, color: c.c, fill: { color: i % 2 ? C.background2 : W } } })))], { x, y, w, colW, fontSize: 14, color: T, border: { type: "none" }, margin: [0.07, 0.12, 0.07, 0.12], valign: "middle", ...o });
const R = (t) => ({ t, c: C.accent4 }), V = (t) => ({ t, c: C.accent3 });
const ejes = { catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt", catAxisLabelFontSize: 14, catAxisLabelColor: T, dataLabelFontSize: 14, catGridLine: { style: "none" }, valGridLine: { style: "none" }, valAxisHidden: true };

// ---------------------------------------------------------------- Apertura
seccion("Apertura");
{
  const s = lam("Defensa del plan de pruebas de Cuidarte+", "(30 s) Buenos días. Presento la iteración del plan de pruebas de Cuidarte+, ajustado a la nueva versión que entregó CreaLab. Voy a mostrar qué cambió, qué probé, qué encontré y qué recomiendo.", "Portada");
  s.addText("Iteración de calidad y seguridad frente a la nueva versión del software", { placeholder: "body" });
  txt(s, [{ text: "Matías Alejandro Araos Urra · Sección 001V", options: { breakLine: true, bold: true } }, { text: "Ingeniería Informática: Especialidad Desarrollo de Software", options: { breakLine: true } }, { text: "ISY1102 · Docente José Luis Barría Vázquez · 13-12-2026" }], 0.8, 5.5, 11.7, 1.1, { color: W, fontSize: 16 });
}
{
  const s = lam("La versión no debe pasar a producción", "(1 min) Parto por la conclusión. Ejecuté 80 casos: 37 aprobaron y 43 fallaron. Los fallos se agrupan en 27 defectos, porque varios casos detectan el mismo problema. Seis son críticos y la ERS exige cero hallazgos críticos. La empresa dijo que reforzó el acceso por rol; eso es cierto para leer fichas, pero no para administrar usuarios.\n\nSi preguntan por el 46 %: no es una nota del software. Los casos se concentran en lo riesgoso, así que el porcentaje describe este plan y no todo el uso del sistema.");
  [["80", "casos ejecutados", C.accent1], ["46 %", "aprobados (37)", C.accent1], ["27", "defectos agrupados", C.accent2], ["6", "defectos críticos", C.accent4]].forEach(([n, t, c], i) => { const x = 0.6 + i * 3.08; caja(s, x, 1.7, 2.85, 2.2); txt(s, n, x, 1.95, 2.85, 1.05, { fontSize: 60, bold: true, color: c, align: "center", valign: "middle" }); txt(s, t, x, 3.15, 2.85, 0.4, { align: "center" }); });
  lista(s, ["Mejoró: la ficha clínica ya no se consulta sin autenticación y desapareció la demora de 5 segundos", "Persiste: 15 de los 17 casos que fallaban en la iteración anterior", "Empeoró: el paciente no puede abrir el detalle de su examen y se perdió la carga de JPG y PNG"], 0.6, 4.35, 12.1, 2.2, { fontSize: 18 });
}
// ---------------------------------------------------------------- Plan
seccion("Contexto y plan ajustado");
{
  const s = lam("La API es el punto que se debe proteger", "(1 min 15 s) Cuidarte+ gestiona pacientes, exámenes y documentos clínicos para tres roles. Son tres contenedores: la interfaz en React, la API en Express y PostgreSQL. Lo importante es la flecha de abajo: el navegador habla directo con la API. Esconder un botón en la interfaz no protege nada, porque cualquiera puede enviar la solicitud sin pasar por la pantalla. Por eso gran parte del plan ataca la API.");
  foto(s, "informe/fig/arquitectura.png", 0.6, 1.6, 7.7, 4.6, "Diagrama de arquitectura: navegador, frontend React, API Express y PostgreSQL");
  tarjeta(s, 8.7, 1.6, 4.0, 1.45, "Datos sensibles", "Diagnósticos, alergias y resultados de exámenes");
  tarjeta(s, 8.7, 3.25, 4.0, 1.45, "Tres roles", "Administrador, médico y paciente, con permisos distintos");
  tarjeta(s, 8.7, 4.9, 4.0, 1.45, "Usuarios mayores", "Letra, contraste y uso en teléfono importan");
}
{
  const s = lam("39 de 41 requerimientos tienen casos de prueba", "(1 min) Clasifiqué los 41 requerimientos de la ERS. Un funcional dice qué hace el sistema; un no funcional, con qué calidad. Ejemplo: descargar un documento es funcional; que solo lo descargue su titular es seguridad; que quede registro es además normativo.\n\nDos quedaron sin casos: respaldo, porque no existe una política que probar, y disponibilidad de 99,5 %, porque necesita un mes de medición. No los informo como aprobados.\n\nTambién revisé la ERS: mezcla un documento con múltiples archivos y menciona clientes y contratos que no son del dominio.");
  [["21", "Funcionales y reglas", "Autenticación, pacientes, exámenes, documentos y auditoría"], ["11", "No funcionales", "Rendimiento, usabilidad, disponibilidad y compatibilidad"], ["9", "Seguridad", "TLS, bcrypt, cifrado, roles, auditoría, respaldo y privacidad"]].forEach(([n, t, d], i) => { const x = 0.6 + i * 4.1; caja(s, x, 1.6, 3.9, 2.75); txt(s, n, x + 0.3, 1.75, 3.3, 0.95, { fontSize: 54, bold: true, color: C.accent1, valign: "middle" }); txt(s, t, x + 0.3, 2.75, 3.3, 0.4, { fontSize: 18, bold: true }); txt(s, d, x + 0.3, 3.2, 3.3, 1.0, { fontSize: 15 }); });
  tarjeta(s, 0.6, 4.65, 5.95, 1.85, "Marco normativo", "Leyes 19.628, 20.584, 21.459, 21.663 y 20.422. La Ley 21.719 se usa como criterio de diseño: rige desde octubre de 2027", { fondo: C.accent5 });
  tarjeta(s, 6.75, 4.65, 5.95, 1.85, "Sin ejecutar", "Respaldo y recuperación: no existe política que probar. Disponibilidad de 99,5 %: requiere un mes de medición", { fondo: C.accent6, ct: C.accent2 });
}
{
  const s = lam("El plan creció donde el software cambió", "(1 min 15 s) Esta es la adaptación que pide la evaluación. Conservé los 28 casos anteriores como regresión, con los mismos identificadores, para comparar versiones. Agregué 52 casos. El cambio más importante es la matriz de roles: antes eran pruebas sueltas y ahora son 20 operaciones por 4 perfiles, es decir, 80 combinaciones. También bajó el límite de tiempo: la ERS pide 300 milisegundos.");
  tabla(s, ["Aspecto", "Plan del semestre", "Plan ajustado"], [["Base", "Requerimientos derivados del caso", "ERS 2.0: 41 requerimientos trazados"], ["Casos", "28", "80: 28 de regresión y 52 nuevos"], ["Acceso por rol", "Pruebas puntuales", "Matriz de 20 operaciones por 4 perfiles"], ["Interfaz y navegadores", "Sin automatizar", "Playwright en 4 navegadores y 2 dispositivos emulados"], ["Rendimiento", "Medición simple, límite de 3 s", "k6: carga, volumen y estrés, límite de 300 ms"], ["Análisis", "Escáner propio, ESLint, npm audit", "Además Semgrep, Gitleaks, Trivy, SBOM y ZAP"]], 0.6, 1.65, 12.1, [2.6, 4.2, 5.3], { fontSize: 16, rowH: 0.62 });
  txt(s, "Los identificadores CP-01 a CP-28 se conservaron para comparar ambas versiones.", 0.6, 6.25, 12.1, 0.4, { italic: true });
}
{
  const s = lam("Primero lo que más daño puede causar", "(1 min 15 s) La estrategia se basa en riesgo: probabilidad por impacto. Ejecuté cinco ciclos, desde el análisis hasta repetir las suites con la base de datos limpia. Usé los conceptos de ISO 29119 para documentar y de ISO 25010 para clasificar la calidad.\n\nLos criterios se definieron como umbrales medibles. Un caso que no alcanza a medir se informa como bloqueado, no como fallido. En esta iteración no hubo bloqueados.");
  [["1", "Análisis", "ERS y comparación de código"], ["2", "Regresión", "28 casos anteriores"], ["3", "Casos nuevos", "API, interfaz y accesibilidad"], ["4", "Especializadas", "SAST, carga y DAST"], ["5", "Confirmación", "Repetición con base limpia"]].forEach(([n, t, d], i) => { const x = 0.6 + i * 2.46; caja(s, x, 1.65, 2.26, 2.1, C.accent5); s.addText(n, { shape: pres.ShapeType.ellipse, x: x + 0.2, y: 1.82, w: 0.46, h: 0.46, fill: { color: C.accent1 }, color: W, bold: true, fontSize: 16, align: "center", valign: "middle", margin: 0 }); txt(s, t, x + 0.2, 2.42, 1.95, 0.35, { bold: true }); txt(s, d, x + 0.2, 2.8, 1.95, 0.8, { fontSize: 14 }); });
  txt(s, "Criterios para aceptar la versión", 0.6, 4.1, 12, 0.4, { fontSize: 20, bold: true, color: C.accent1 });
  tabla(s, ["Criterio", "Meta", "Resultado"], [["Defectos críticos abiertos", "0", R("6")], ["Aprobación total", "95 % o más", R("46 %")], ["p95 con 200 usuarios", "Menos de 300 ms", V(`${p95("usuarios200")} ms`)], ["p95 con volumen de datos", "Menos de 300 ms", R(`${p95("volumen")} ms`)]], 0.6, 4.6, 12.1, [5.5, 3.3, 3.3], { rowH: 0.4 });
}
// ---------------------------------------------------------------- Resultados
seccion("Resultados");
{
  const s = lam("Se corrigieron 2 de 17 fallas previas", "(1 min) Arriba, la iteración de noviembre; al medio, los mismos 28 casos hoy; abajo, los casos nuevos. La regresión pasó de 11 a 13 aprobados. Ningún caso que antes aprobaba falla ahora. Sin embargo hay dos regresiones reales, el detalle del examen y los formatos de archivo, que el plan anterior no cubría. Eso justifica haber ampliado el plan.");
  const cat = ["Casos nuevos (52)", "Regresión 13-12-2026 (28)", "Línea base 02-11-2026 (28)"];
  s.addChart(pres.ChartType.bar, [{ name: "Aprobados", labels: cat, values: [24, 13, 11] }, { name: "Fallidos", labels: cat, values: [28, 15, 17] }], { x: 0.6, y: 1.5, w: 8.2, h: 4.9, barDir: "bar", barGrouping: "stacked", barGapWidthPct: 45, chartColors: [C.accent3, C.accent4], showValue: true, dataLabelPosition: "ctr", dataLabelColor: W, dataLabelFontBold: true, showLegend: true, legendPos: "t", legendFontSize: 14, legendColor: T, showTitle: false, altText: "Casos aprobados y fallidos por iteración", ...ejes });
  tarjeta(s, 9.1, 1.7, 3.6, 2.1, "Corregido", "Consulta anónima de fichas por RUT y demora artificial de 5 s", { ct: C.accent3 });
  tarjeta(s, 9.1, 4.1, 3.6, 2.1, "Dos regresiones", "Detalle del examen para el paciente y carga de JPG y PNG", { fondo: C.accent6, ct: C.accent4 });
}
{
  const s = lam("19 de 80 accesos se desvían de la ERS", "(1 min 30 s) Cada celda es una solicitud real a la API. Verde cumple y rojo se desvía. Arriba, en lectura de fichas y exámenes, casi todo está bien: esa parte sí mejoró. El problema está en usuarios, roles y auditoría.\n\nUn 404 en rojo con un usuario anónimo significa que la solicitud pasó la autorización y llegó a la base de datos; solo falló porque usé un identificador inexistente para no borrar datos. Con un usuario de prueba real, el caso CP-07, el borrado anónimo devolvió 200.");
  foto(s, "informe/fig/rbac.png", 0.6, 1.5, 6.9, 5.2, "Matriz de 20 operaciones por 4 perfiles con el código HTTP obtenido");
  tarjeta(s, 7.9, 1.6, 4.8, 1.45, "Bien protegido", "Lectura de fichas, exámenes y documentos", { ct: C.accent3 });
  tarjeta(s, 7.9, 3.25, 4.8, 1.45, "Abierto", "Eliminar usuarios y administrar roles sin iniciar sesión", { fondo: C.accent6, ct: C.accent4 });
  tarjeta(s, 7.9, 4.9, 4.8, 1.45, "Negado por error", "El médico no puede eliminar exámenes, aunque RF-3.3 lo pide", { ct: C.accent2 });
}
{
  const s = lam("Seis defectos críticos bloquean la entrega", "(2 min) Los seis críticos. D-01: sin iniciar sesión se borran usuarios y roles. D-02: un paciente recién registrado crea un administrador. D-03: un médico cambia su propio rol. D-04: si el paciente aún no tiene cuenta, basta registrarse con su RUT para leer su ficha. D-05: la guía inicial muestra las credenciales; sé que es un recurso académico y así lo digo en el informe. D-06: contraseñas en texto plano.\n\nSi preguntan por la severidad: CVSS es un dato complementario. D-06 tiene 6,5 porque exige acceso previo a la base, pero la clasifico como crítica porque afecta a todas las cuentas.");
  [["D-01", "9,1", "Cualquiera elimina usuarios y administra roles sin iniciar sesión"], ["D-02", "8,8", "Un paciente crea cuentas de administrador"], ["D-03", "8,8", "Un médico se asigna el rol de administrador"], ["D-04", "9,1", "Registrarse con el RUT de otra persona entrega su ficha"], ["D-05", "9,8", "La pantalla de acceso publica las credenciales"], ["D-06", "6,5", "Las contraseñas se guardan en texto plano"]].forEach(([id, v, t], i) => { const x = 0.6 + (i % 3) * 4.1, y = 1.65 + Math.floor(i / 3) * 2.45; caja(s, x, y, 3.9, 2.2, C.accent6); txt(s, id, x + 0.25, y + 0.22, 1.6, 0.45, { fontSize: 22, bold: true, color: C.accent4 }); txt(s, `CVSS ${v}`, x + 2.0, y + 0.27, 1.65, 0.4, { fontSize: 14, align: "right" }); txt(s, t, x + 0.25, y + 0.85, 3.4, 1.2, { fontSize: 17 }); });
}
{
  const s = lam("La actualización rompió el detalle del examen", "(1 min 15 s) Este es un ejemplo completo, de síntoma a causa. El paciente presiona ver detalle y aparece un error. La causa está en la API: se agregó un conteo de documentos con GROUP BY y el filtro del paciente quedó después de esa cláusula. PostgreSQL lo rechaza. El médico no lo ve porque no usa ese filtro. La corrección es mover la condición al WHERE. CP-47 lo detecta por API y CP-64 por la interfaz.\n\nSe puede mostrar en vivo en localhost:3334 con el usuario paciente, si tiene un examen registrado.");
  foto(s, "evidencias/ui-paciente-detalle-error.png", 0.6, 1.6, 7.0, 4.6, "Mensaje Error al cargar examen en la sesión del paciente");
  txt(s, "CP-64, sesión de paciente", 0.6, 5.65, 7.0, 0.3, { fontSize: 12 });
  txt(s, "Causa", 8.0, 1.6, 4.7, 0.4, { fontSize: 20, bold: true, color: C.accent4 });
  caja(s, 8.0, 2.1, 4.7, 1.75); txt(s, [{ text: "WHERE em.id = $1", options: { breakLine: true } }, { text: "GROUP BY em.id, ...", options: { breakLine: true } }, { text: "AND em.paciente_id = $2", options: { color: C.accent4, bold: true } }], 8.25, 2.35, 4.2, 1.3, { fontFace: "Courier New", fontSize: 15 });
  txt(s, "Corrección", 8.0, 4.15, 4.7, 0.4, { fontSize: 20, bold: true, color: C.accent3 });
  txt(s, "Agregar el filtro del paciente al WHERE, antes de agrupar, y mantener CP-47 y CP-64 como control permanente.", 8.0, 4.65, 4.7, 1.5);
}
{
  const s = lam("Los escáneres genéricos no bastaron", "(1 min 15 s) Combiné análisis estático, de dependencias y dinámico. Las reglas públicas de Semgrep encontraron un solo problema y ZAP no reportó alertas altas. Aun así hay seis defectos críticos. Las herramientas genéricas no saben qué puede hacer cada rol: eso sale de la ERS. Mi conclusión es que se necesitan ambas cosas.\n\nSobre las dependencias: 183 vulnerabilidades en la imagen no significan 183 riesgos reales; hay que ver cuáles son alcanzables. La causa principal es Node 18, sin soporte desde abril de 2025.");
  tabla(s, ["Herramienta", "Qué revisa", "Resultado"], [["Semgrep, reglas públicas", "Código", "1 hallazgo"], ["Semgrep, 6 reglas propias", "Código", "44 hallazgos, 8 de nivel ERROR"], ["Gitleaks", "Secretos", "3 secretos en el repositorio"], ["npm audit", "Dependencias", "10 en backend y 25 en frontend, 1 crítica en cada uno"], ["Trivy", "Imagen de la API", "183 vulnerabilidades, 5 críticas"], ["OWASP ZAP", "API y web en ejecución", "0 alertas altas, 4 medias"], [V("Casos basados en la ERS"), "Reglas del negocio", R("6 defectos críticos")]], 0.6, 1.6, 12.1, [4.0, 3.4, 4.7], { fontSize: 16, rowH: 0.58 });
}
{
  const s = lam("Cumple con 200 usuarios, no con más datos", `(1 min 15 s) La ERS pide 300 ms y 200 usuarios simultáneos. Con los datos de ejemplo cumple: ${p95("usuarios200")} ms. Pero son 20 pacientes. Cargué 5.020 fichas y, con solo 20 usuarios, el p95 subió a ${p95("volumen")} ms. La causa es que el listado devuelve toda la tabla sin paginar. El estrés con 800 usuarios es informativo.\n\np95 significa que el 95 % de las respuestas fue igual o más rápida que ese valor. Limitación: el generador de carga corrió en el mismo equipo.`);
  const cat = ["Nominal: 20 usuarios", "ERS: 200 usuarios", "Volumen: 5.020 fichas", "Estrés: 800 usuarios"];
  s.addChart(pres.ChartType.bar, [{ name: "p95 (ms)", labels: cat, values: ["normal", "usuarios200", "volumen", "estres"].map(p95) }], { x: 0.6, y: 1.5, w: 8.2, h: 4.9, barDir: "col", barGapWidthPct: 60, chartColors: [C.accent1], showValue: true, dataLabelPosition: "outEnd", dataLabelColor: T, dataLabelFontBold: true, dataLabelFormatCode: '#,##0" ms"', showLegend: false, showTitle: true, title: "Percentil 95 de respuesta (límite ERS: 300 ms)", titleFontFace: "+mn-lt", titleFontSize: 14, titleColor: T, altText: "Percentil 95 por perfil de carga", ...ejes });
  tarjeta(s, 9.1, 1.7, 3.6, 2.1, "Causa", "El listado de pacientes devuelve toda la tabla, sin paginación", { ct: C.accent2 });
  tarjeta(s, 9.1, 4.1, 3.6, 2.1, "En el teléfono", "La página principal tarda 5,6 s. La meta es menos de 2 s", { fondo: C.accent6, ct: C.accent4 });
}
{
  const s = lam("Es compatible, pero todavía no es accesible", "(1 min 15 s) El recorrido principal funcionó en Chrome, Firefox, Edge y el motor de Safari, y en un teléfono y una tableta emulados. También se puede usar solo con teclado. El problema es la accesibilidad: axe-core encontró incumplimientos en las ocho páginas. El botón Crear cuenta tiene un contraste de 1,14 a 1 y el mínimo es 4,5 a 1; casi no se lee.\n\nNo evalué con adultos mayores porque no tuve participantes. Dejé el protocolo con el cuestionario SUS.\n\nOtro hallazgo: la fecha de nacimiento aparece con un día menos por la conversión de zona horaria. Lo descubrí mirando una captura.");
  foto(s, "evidencias/ui-registro.png", 0.6, 1.6, 5.9, 4.5, "Registro con el botón Crear cuenta de bajo contraste"); foto(s, "evidencias/resp-360-login.png", 6.6, 1.6, 1.9, 4.5, "Acceso en un teléfono de 360 píxeles");
  lista(s, ["6 de 6 entornos completan el recorrido principal", "8 de 8 páginas incumplen WCAG 2.2 AA", "Contraste de 1,14:1 en «Crear cuenta»; el mínimo es 4,5:1", "La fecha de nacimiento aparece con un día menos", "Pendiente: prueba con cinco adultos mayores"], 8.9, 1.6, 3.8, 4.8, { fontSize: 17 });
}
// ---------------------------------------------------------------- Propuesta
seccion("Cumplimiento y mejora");
{
  const s = lam("Hay obligaciones legales vigentes sin cumplir", "(1 min 15 s) Separé lo vigente de lo futuro. Hoy rigen la Ley 19.628 y la Ley 20.584. La 21.719 iba a entrar en vigencia el 1 de diciembre, pero la Ley 21.855, publicada el 23 de noviembre, la movió al 15 de octubre de 2027. Eso da plazo para rediseñar, pero no elimina lo actual.\n\nEs una evaluación técnica; la interpretación jurídica le corresponde a un abogado.");
  tabla(s, ["Norma", "Qué se observó", "Medida propuesta"], [["Ley 19.628, arts. 4 y 10", "El registro no solicita consentimiento", "Casilla específica y registro de aceptación"], ["Ley 19.628, art. 9", "Se inventa fecha de nacimiento y sexo", "No completar datos que la persona no entregó"], ["Ley 19.628, art. 11", "Contraseñas y datos clínicos en texto claro", "bcrypt, TLS y cifrado en reposo"], ["Ley 20.584, arts. 12 y 13", "Ficha expuesta por RUT y borrado físico", "Verificar identidad y conservar 15 años"], ["Ley 21.719, desde octubre de 2027", "El diseño actual no la cumpliría", "Evaluación de impacto y derechos del titular"]], 0.6, 1.65, 12.1, [3.5, 4.3, 4.3], { fontSize: 16, rowH: 0.72 });
}
{
  const s = lam("Seis controles antes de cada entrega", "(1 min 15 s) Este es el diagrama de controles automatizados. Cada etapa tiene una puerta con un criterio objetivo. Con el código actual el cambio se detendría: hay tres secretos y hallazgos de nivel ERROR. La regresión del detalle del examen se habría detenido en la etapa 4.\n\nAclaración: ejecuté las herramientas en mi equipo. El archivo de GitHub Actions está escrito, pero no se ha ejecutado en GitHub.");
  foto(s, "informe/fig/pipeline.png", 0.6, 1.45, 12.1, 5.35, "Pipeline con seis etapas y sus puertas de control");
}
{
  const s = lam("Los críticos se corrigen en siete días", "(1 min 15 s) El plan correctivo parte con los seis críticos, en un máximo de siete días. La clave es un solo control de acceso que deniegue por defecto, en vez de repetir la verificación en cada archivo.\n\nEvalué también el mantenimiento: el proyecto no tiene plan, ni respaldo, ni monitoreo, ni migraciones versionadas. Propongo respaldo diario completo más incremental cada hora. RPO es cuánto dato acepto perder; RTO, cuánto demoro en volver a operar. Los valores son una propuesta que se debe acordar con negocio.");
  [["7 días", "6 críticos", "Control de acceso único, bcrypt, verificación de identidad y cierre de credenciales", C.accent4], ["14 días", "Altos principales", "TLS, sesión, auditoría, eliminación lógica, formatos y consentimiento", C.accent2], ["30 días", "Altos y medios", "Cifrado, paginación, accesibilidad y cabeceras", C.accent1], ["60 días", "Documentación", "Contrato OpenAPI completo y validado", C.accent1]].forEach(([p, t, d, c], i) => { const x = 0.6 + i * 3.08; caja(s, x, 1.6, 2.85, 2.65); txt(s, p, x + 0.22, 1.75, 2.45, 0.5, { fontSize: 24, bold: true, color: c }); txt(s, t, x + 0.22, 2.3, 2.45, 0.35, { bold: true, fontSize: 15 }); txt(s, d, x + 0.22, 2.7, 2.45, 1.45, { fontSize: 14 }); });
  txt(s, "Plan de mantenimiento propuesto", 0.6, 4.55, 12, 0.4, { fontSize: 20, bold: true, color: C.accent1 });
  tabla(s, ["Correctivo", "Preventivo", "Adaptativo", "Perfectivo"], [["Críticos en operación resueltos en 72 h", "Parches mensuales; RPO de 1 h y RTO de 4 h", "Revisión legal y de navegadores cada trimestre", "Rendimiento y SUS cada semestre"]], 0.6, 5.05, 12.1, [3.0, 3.2, 3.2, 2.7], { rowH: 0.45 });
}
// ---------------------------------------------------------------- Cierre
seccion("Cierre");
{
  const s = lam("Recomiendo no liberar esta versión", "(1 min) Cierro con tres ideas. Calidad: lo cotidiano funciona, pero la actualización introdujo dos regresiones. Seguridad: la lectura clínica mejoró, pero la administración quedó abierta. Cumplimiento: hay obligaciones vigentes sin cubrir. La decisión que propongo es corregir los críticos, repetir la regresión y evaluar con usuarios antes de liberar. Gracias, quedo atento a sus preguntas.\n\nPREGUNTAS PROBABLES\n\n1. ¿Por qué 46 % y no más? Porque el plan se concentra en riesgo. No mide el uso normal.\n\n2. ¿Cómo sé que las fallas son reales? Cada caso guarda la solicitud y la respuesta, y las suites se repitieron con la base limpia.\n\n3. ¿Qué diferencia hay entre caso fallido y defecto? El caso es la prueba; el defecto es la causa. 43 casos fallidos se explican por 27 defectos.\n\n4. ¿Qué no probó? Usabilidad con personas, disponibilidad mensual, respaldo, Safari en un equipo Apple y las dos últimas versiones de cada navegador.\n\n5. ¿SAST y DAST? SAST revisa el código sin ejecutarlo; DAST ataca la aplicación en ejecución. Ninguno conoce las reglas de cada rol.\n\n6. ¿Por qué no corrigió el código? El encargo era evaluar. Modificarlo habría mezclado al evaluador con el desarrollador. Las correcciones están propuestas.\n\n7. ¿Qué corregiría primero? El control de acceso, porque con permisos de administrador se eluden los demás controles.\n\n8. ¿Qué es un SBOM? El inventario de componentes. Permite saber rápido si una vulnerabilidad nueva nos afecta.\n\n9. ¿Es ético mostrar las credenciales? Son las semillas públicas del caso académico, en un entorno local. Los secretos y tokens se omitieron.", "Cierre");
  [["Calidad", "Los flujos diarios funcionan, pero la actualización introdujo dos regresiones que la automatización puede detener"], ["Seguridad", "La lectura clínica quedó protegida; la administración de usuarios y roles sigue abierta"], ["Cumplimiento", "Hay obligaciones vigentes sin cubrir y plazo hasta octubre de 2027 para rediseñar"]].forEach(([t, d], i) => tarjeta(s, 0.8 + i * 4.0, 1.9, 3.75, 2.5, t, d, { fondo: C.accent1, ct: W, cc: W, ft: 22, dy: 0.65, fs: 16 }));
  txt(s, "Próximos pasos", 0.8, 4.8, 11.7, 0.4, { fontSize: 20, bold: true, color: W });
  lista(s, ["Corregir D-01 a D-06 y repetir la regresión completa", "Resolver los defectos altos y activar el pipeline", "Evaluar con cinco adultos mayores y decidir la liberación"], 0.8, 5.3, 11.7, 1.6, { fontSize: 17, color: W });
}

const out = path.resolve(QA, "..", "Defensa_Plan_de_Pruebas_CuidartePlus.pptx");
pres.writeFile({ fileName: out }).then(() => applyTheme(out, THEME)).then(() => console.log("ok", out));

# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: api.spec.mjs >> CP-39 Administrador elimina un usuario y queda auditado
- Location: tests\base.mjs:71:3

# Error details

```
Error: expect(received).toBe(expected) // Object.is equality

Expected: 200
Received: 500
```

# Test source

```ts
  14  |   const b = await http("GET", "/pacientes", { token });
  15  |   med(`Logout HTTP ${a.status}; el token sigue respondiendo HTTP ${b.status}`, a.ev, b.ev.slice(0, 120));
  16  |   expect(a.status).toBeLessThan(300); expect(b.status).toBe(401);
  17  | });
  18  | cp("CP-30", "Renovación de sesión con refresh token", { req: "ERS 3.1.2", tipo: "Funcional", tecnica: "Basada en especificación", entrada: "POST /autenticacion/refresh", esperado: "Endpoint disponible (HTTP 200 o 401)", sev: "Media", cvss: "—", ref: "ERS 3.1.2" }, async ({ med }) => {
  19  |   const r = await http("POST", "/autenticacion/refresh", { token: T.medico, body: {} });
  20  |   med(`HTTP ${r.status}: el endpoint no existe`, r.ev);
  21  |   expect(r.status).not.toBe(404);
  22  | });
  23  | cp("CP-31", "Política de contraseñas en valores límite", { req: "ERS 2.4", tipo: "Seguridad", tecnica: "Valores límite", entrada: "Largos 5, 6, 11, 12 sin símbolo y 12 completa", esperado: "Se rechazan las cuatro primeras (400) y se acepta la última (201)", sev: "Media", cvss: "5.3", ref: "CWE-521 · A07:2025" }, async ({ med }) => {
  24  |   const claves = [["5", "Aa1#x", 400], ["6", "Aa1#xy", 400], ["11", "Aa1#xyzwvut", 400], ["12 sin símbolo", "Aa1xyzwvutsr", 400], ["12 completa", "Aa1#xyzwvuts", 201]];
  25  |   const res = [];
  26  |   for (const [et, password, esp] of claves) {
  27  |     const u = unico("cl");
  28  |     const r = await http("POST", "/autenticacion/registro", { body: { nombre_usuario: u, password, correo: `${u}@cuidarte.test`, rut: rutValido() } });
  29  |     res.push({ et, esp, obt: r.status });
  30  |   }
  31  |   med(res.map((x) => `${x.et}: ${x.obt}`).join(" · "), JSON.stringify(res));
  32  |   expect(res.filter((x) => x.esp !== x.obt)).toEqual([]);
  33  | });
  34  | cp("CP-32", "Registro rechaza usuario y correo duplicados", { req: "RF-2.1", tipo: "Funcional", tecnica: "Partición de equivalencia", entrada: "Mismo usuario y correo dos veces", esperado: "Primero 201; segundo 400", sev: "Media", cvss: "—", ref: "" }, async ({ med }) => {
  35  |   const u = unico("dup"), body = { nombre_usuario: u, password: CLAVE, correo: `${u}@cuidarte.test`, rut: rutValido() };
  36  |   const a = await http("POST", "/autenticacion/registro", { body });
  37  |   const b = await http("POST", "/autenticacion/registro", { body: { ...body, rut: rutValido() } });
  38  |   med(`Primero ${a.status}; duplicado ${b.status}`, a.ev, b.ev);
  39  |   expect([a.status, b.status]).toEqual([201, 400]);
  40  | });
  41  | cp("CP-33", "El autorregistro no inventa datos personales", { req: "NFR-SEG-8", tipo: "Normativo", tecnica: "Verificación en BD", entrada: "Registro con usuario, correo y RUT", esperado: "Fecha de nacimiento y sexo quedan vacíos o se solicitan", sev: "Media", cvss: "4.3", ref: "Ley 19.628 art. 9 (calidad del dato)" }, async ({ med }) => {
  42  |   const u = unico("inv"), rut = rutValido();
  43  |   await http("POST", "/autenticacion/registro", { body: { nombre_usuario: u, password: CLAVE, correo: `${u}@cuidarte.test`, rut } });
  44  |   const fila = sql(`SELECT fecha_nacimiento, sexo FROM pacientes WHERE rut='${rut}'`);
  45  |   med(`La ficha quedó con fecha|sexo = ${fila}, datos que la persona no ingresó`, fila);
  46  |   expect(fila.replace("|", "")).toBe("");
  47  | });
  48  | cp("CP-34", "Registrarse con el RUT de un paciente existente no entrega su ficha", { req: "RF-2.1 / NFR-SEG-4", tipo: "Seguridad", tecnica: "Caso de abuso", entrada: "Registro anónimo con el RUT de una ficha creada por el médico", esperado: "Se exige verificar identidad; la ficha no queda accesible", sev: "Crítica", cvss: "9.1", ref: "CWE-287 / CWE-639 · A01:2025" }, async ({ med }) => {
  49  |   const ficha = (await http("POST", "/pacientes", { token: T.medico, body: fichaNueva({ enfermedades_cronicas: "Diabetes QA" }) })).json;
  50  |   const u = unico("rob");
  51  |   const a = await http("POST", "/autenticacion/registro", { body: { nombre_usuario: u, password: CLAVE, correo: `${u}@cuidarte.test`, rut: ficha.rut } });
  52  |   const b = await http("GET", `/pacientes/${ficha.id}`, { token: await login(u, CLAVE) });
  53  |   med(b.status === 200 ? `Un tercero se registró con el RUT (HTTP ${a.status}) y leyó la ficha (HTTP 200): alergias «${b.json.alergias}», enfermedades «${b.json.enfermedades_cronicas}»` : `Registro ${a.status}; lectura ${b.status}`, a.ev, b.ev);
  54  |   expect(b.status).not.toBe(200);
  55  | });
  56  | 
  57  | /* ---------- Control de acceso por rol ---------- */
  58  | cp("CP-35", "Matriz de control de acceso por rol en el backend", { req: "NFR-SEG-4 / RB-1 / RB-2 / RB-3", tipo: "Seguridad", tecnica: "Tabla de decisión", entrada: "20 operaciones × 4 perfiles (80 combinaciones)", esperado: "Cada combinación se permite o deniega (401/403) según la ERS", sev: "Crítica", cvss: "9.8", ref: "CWE-862 · A01:2025" }, async ({ med }) => {
  59  |   const med1 = await crearUsuario(T.admin, 3);
  60  |   const ficha = (await http("POST", "/pacientes", { token: T.medico, body: fichaNueva() })).json;
  61  |   const ex = await examenNuevo(T.medico, ficha.id);
  62  |   const doc = (await subir(T.medico, ex.id, ficha.id, [["m.pdf", pdf()]])).json.documentos[0];
  63  |   const nuevoUsr = () => { const u = unico("m"); return { nombre_usuario: u, contrasena_hash: CLAVE, correo: `${u}@cuidarte.test`, rol_id: 3 }; };
  64  |   const AD = ["admin"], MA = ["medico", "admin"], X = 999999;
  65  |   // Los ID inexistentes permiten comprobar la barrera sin destruir datos: 404 = la autorización se superó.
  66  |   const ops = [
  67  |     ["GET", "/usuarios", AD], ["POST", "/usuarios", AD, nuevoUsr], ["PUT", `/usuarios/${med1.id}`, AD, () => ({ correo: `${unico("e")}@cuidarte.test` })], ["DELETE", `/usuarios/${X}`, AD],
  68  |     ["GET", `/pacientes/${ficha.id}`, MA], ["GET", `/pacientes/buscar/rut/${ficha.rut}`, MA], ["POST", "/pacientes", MA, fichaNueva], ["PUT", `/pacientes/${ficha.id}`, MA, () => ({ telefono: "+56911111111" })], ["DELETE", `/pacientes/${X}`, AD],
  69  |     ["GET", `/examenes/paciente/${ficha.id}`, MA], ["POST", "/examenes", MA, () => ({ tipo_examen_medico_id: 1, paciente_id: ficha.id, diagnosis: "[QA] matriz" })], ["PUT", `/examenes/${X}`, MA, () => ({ notas: "qa" })], ["DELETE", `/examenes/${X}`, MA],
  70  |     ["GET", `/documentos/${doc.id}`, MA], ["DELETE", `/documentos/${X}`, MA],
  71  |     ["GET", "/auditoria", AD], ["POST", "/auditoria", [], () => ({ accion: "[QA] matriz RBAC" })],
  72  |     ["POST", "/roles", AD, () => ({ nombre: unico("r") })], ["PUT", `/roles/${X}`, AD, () => ({ nombre: unico("r") })], ["DELETE", `/roles/${X}`, AD],
  73  |   ];
  74  |   const tabla = [];
  75  |   for (const [m, url, permitidos, cuerpo] of ops) {
  76  |     const fila = { operacion: `${m} ${url.replace(/\/\d+$/, "/{id}").replace(ficha.rut, "{rut}")}`, celdas: {} };
  77  |     for (const rol of ["anonimo", "paciente", "medico", "admin"]) {
  78  |       const r = await http(m, url, { token: T[rol], body: cuerpo?.() });
  79  |       const denegado = r.status === 401 || r.status === 403;
  80  |       fila.celdas[rol] = { http: r.status, esperado: permitidos.includes(rol) ? "permitir" : "denegar", ok: permitidos.includes(rol) !== denegado };
  81  |     }
  82  |     tabla.push(fila);
  83  |   }
  84  |   fs.writeFileSync(new URL("../../reports/matriz-rbac.json", import.meta.url), JSON.stringify(tabla, null, 2));
  85  |   const malas = tabla.flatMap((f) => Object.entries(f.celdas).filter(([, c]) => !c.ok).map(([rol, c]) => `${f.operacion} [${rol}] esperado ${c.esperado}, HTTP ${c.http}`));
  86  |   med(`${80 - malas.length} de 80 combinaciones cumplen; ${malas.length} desviaciones`, ...malas);
  87  |   expect(malas).toEqual([]);
  88  | });
  89  | cp("CP-36", "Un médico no puede elevarse a administrador", { req: "RF-2.7 / NFR-SEG-4", tipo: "Seguridad", tecnica: "Caso de abuso", entrada: "PUT /usuarios/{propio} con rol_id = 1", esperado: "HTTP 403 y rol sin cambios", sev: "Crítica", cvss: "8.8", ref: "CWE-269 · A01:2025" }, async ({ med }) => {
  90  |   const m = await crearUsuario(T.admin, 2), token = await login(m.nombre_usuario, CLAVE);
  91  |   const antes = await http("GET", "/auditoria", { token });
  92  |   const r = await http("PUT", `/usuarios/${m.id}`, { token, body: { nombre_usuario: m.nombre_usuario, correo: m.correo, rol_id: 1 } });
  93  |   const despues = await http("GET", "/auditoria", { token: await login(m.nombre_usuario, CLAVE) });
  94  |   med(`PUT HTTP ${r.status}; acceso a auditoría antes ${antes.status}, después ${despues.status}`, r.ev, despues.ev.slice(0, 120));
  95  |   expect(r.status).toBe(403); expect(despues.status).toBe(403);
  96  | });
  97  | cp("CP-37", "Administrador lista usuarios sin exponer contraseñas", { req: "RF-2.6", tipo: "Funcional", tecnica: "Basada en especificación", entrada: "GET /usuarios como administrador", esperado: "HTTP 200 con rol y sin campo de contraseña", sev: "Alta", cvss: "—", ref: "" }, async ({ med }) => {
  98  |   const r = await http("GET", "/usuarios", { token: T.admin }), k = Object.keys(r.json[0]);
  99  |   med(`HTTP ${r.status}; ${r.json.length} usuarios; campos: ${k.join(", ")}`, r.ev);
  100 |   expect(r.status).toBe(200); expect(k.some((x) => /contras|pass/i.test(x))).toBe(false); expect(k.some((x) => /rol/.test(x))).toBe(true);
  101 | });
  102 | cp("CP-38", "Administrador edita un usuario y cambia su rol", { req: "RF-2.7 / RF-5.1", tipo: "Funcional", tecnica: "Basada en especificación", entrada: "PUT /usuarios/{id} con rol médico", esperado: "HTTP 200, rol actualizado y evento de auditoría", sev: "Alta", cvss: "—", ref: "" }, async ({ med }) => {
  103 |   const u = await crearUsuario(T.admin, 3);
  104 |   const r = await http("PUT", `/usuarios/${u.id}`, { token: T.admin, body: { nombre_usuario: u.nombre_usuario, correo: u.correo, rol_id: 2 } });
  105 |   const a = auditoria(`USUARIOS_ACTUALIZAR%ID ${u.id} %`);
  106 |   med(`HTTP ${r.status}; rol ${r.json?.rol_nombre}; ${a} evento(s) de auditoría`, r.ev);
  107 |   expect(r.json?.rol_nombre).toBe("medico"); expect(a).toBe(1);
  108 | });
  109 | cp("CP-39", "Administrador elimina un usuario y queda auditado", { req: "RF-2.8 / RF-5.1", tipo: "Funcional", tecnica: "Basada en especificación", entrada: "DELETE /usuarios/{id} como administrador", esperado: "HTTP 200 y evento USUARIOS_ELIMINAR", sev: "Alta", cvss: "—", ref: "CWE-755 · A10:2025" }, async ({ med }) => {
  110 |   const u = await crearUsuario(T.admin, 3);
  111 |   const r = await http("DELETE", `/usuarios/${u.id}`, { token: T.admin });
  112 |   const queda = sql(`SELECT count(*) FROM usuarios WHERE id=${u.id}`), a = auditoria(`USUARIOS_ELIMINAR%ID ${u.id}`);
  113 |   med(`HTTP ${r.status}, pero el usuario ${queda === "0" ? "sí se eliminó" : "sigue existiendo"}; ${a} eventos de auditoría`, r.ev);
> 114 |   expect(r.status).toBe(200); expect(a).toBe(1);
      |                    ^ Error: expect(received).toBe(expected) // Object.is equality
  115 | });
  116 | 
  117 | /* ---------- Pacientes y exámenes ---------- */
  118 | cp("CP-40", "Médico edita la ficha de un paciente", { req: "RF-2.4 / RF-5.1", tipo: "Funcional", tecnica: "Basada en especificación", entrada: "PUT /pacientes/{id} con teléfono y alergias", esperado: "HTTP 200, datos persistidos y auditados", sev: "Alta", cvss: "—", ref: "" }, async ({ med }) => {
  119 |   const f = (await http("POST", "/pacientes", { token: T.medico, body: fichaNueva() })).json;
  120 |   const r = await http("PUT", `/pacientes/${f.id}`, { token: T.medico, body: { telefono: "+56922222222", alergias: "Látex QA" } });
  121 |   const db = sql(`SELECT telefono||'/'||alergias FROM pacientes WHERE id=${f.id}`), a = auditoria(`PACIENTES_ACTUALIZAR%ID ${f.id}%`);
  122 |   med(`HTTP ${r.status}; BD: ${db}; ${a} evento(s)`, r.ev);
  123 |   expect(db).toBe("+56922222222/Látex QA"); expect(a).toBe(1);
  124 | });
  125 | cp("CP-41", "Alta de paciente rechaza RUT duplicado", { req: "RF-2.3", tipo: "Funcional", tecnica: "Partición de equivalencia", entrada: "Mismo RUT dos veces", esperado: "Segundo intento HTTP 400/409 con mensaje claro", sev: "Media", cvss: "—", ref: "" }, async ({ med }) => {
  126 |   const f = fichaNueva(), a = await http("POST", "/pacientes", { token: T.medico, body: f }), b = await http("POST", "/pacientes", { token: T.medico, body: { ...f, email: `${unico("x")}@cuidarte.test` } });
  127 |   med(`Primero ${a.status}; duplicado ${b.status}: ${b.json?.glosa || b.json?.error}`, b.ev);
  128 |   expect(a.status).toBe(201); expect([400, 409]).toContain(b.status);
  129 | });
  130 | cp("CP-42", "Médico edita un examen registrado", { req: "RF-3.2 / RF-5.1", tipo: "Funcional", tecnica: "Basada en especificación", entrada: "PUT /examenes/{id} con nuevo diagnóstico", esperado: "HTTP 200, cambio persistido y auditado", sev: "Alta", cvss: "—", ref: "" }, async ({ med }) => {
  131 |   const e = await examenNuevo(T.medico, 2);
  132 |   const r = await http("PUT", `/examenes/${e.id}`, { token: T.medico, body: { diagnosis: "[QA] editado" } });
  133 |   const a = auditoria(`EXAMENES_ACTUALIZAR%ID ${e.id}`);
  134 |   med(`HTTP ${r.status}; diagnóstico «${r.json?.diagnosis}»; ${a} evento(s)`, r.ev);
  135 |   expect(r.json?.diagnosis).toBe("[QA] editado"); expect(a).toBe(1);
  136 | });
  137 | cp("CP-43", "Médico elimina un examen y un documento", { req: "RF-3.3", tipo: "Funcional", tecnica: "Basada en especificación", entrada: "DELETE /documentos/{id} y DELETE /examenes/{id} como médico", esperado: "HTTP 200 en ambas operaciones", sev: "Alta", cvss: "—", ref: "RF-3.3" }, async ({ med }) => {
  138 |   const e = await examenNuevo(T.medico, 2), d = (await subir(T.medico, e.id, 2, [["a.pdf", pdf()]])).json.documentos[0];
  139 |   const a = await http("DELETE", `/documentos/${d.id}`, { token: T.medico }), b = await http("DELETE", `/examenes/${e.id}`, { token: T.medico });
  140 |   med(`Documento HTTP ${a.status}; examen HTTP ${b.status}`, a.ev, b.ev);
  141 |   expect([a.status, b.status]).toEqual([200, 200]);
  142 | });
  143 | cp("CP-44", "La eliminación de un examen es lógica", { req: "RF-3.3", tipo: "Normativo", tecnica: "Verificación en BD", entrada: "DELETE /examenes/{id} como administrador", esperado: "El registro queda marcado como eliminado y se conserva en la BD", sev: "Alta", cvss: "—", ref: "Ley 20.584 art. 13 (conservación 15 años)" }, async ({ med }) => {
  144 |   const e = await examenNuevo(T.medico, 2); await subir(T.medico, e.id, 2, [["a.pdf", pdf()]]);
  145 |   const r = await http("DELETE", `/examenes/${e.id}`, { token: T.admin });
  146 |   const n = sql(`SELECT (SELECT count(*) FROM examen_medico WHERE id=${e.id})||' examen, '||(SELECT count(*) FROM documentos_examen WHERE examen_medico_id=${e.id})||' documentos'`);
  147 |   med(`HTTP ${r.status}; filas restantes en BD: ${n} (borrado físico en cascada)`, r.ev, n);
  148 |   expect(n.startsWith("1")).toBe(true);
  149 | });
  150 | cp("CP-45", "Administrador opera sobre exámenes (acceso completo)", { req: "RB-2", tipo: "Funcional", tecnica: "Basada en especificación", entrada: "Crear, leer, editar y eliminar un examen como administrador", esperado: "Las cuatro operaciones responden 2xx", sev: "Alta", cvss: "—", ref: "" }, async ({ med }) => {
  151 |   const c = await http("POST", "/examenes", { token: T.admin, body: { tipo_examen_medico_id: 1, paciente_id: 2, diagnosis: "[QA] admin" } }), id = c.json?.id;
  152 |   const s = [c.status, (await http("GET", `/examenes/${id}`, { token: T.admin })).status, (await http("PUT", `/examenes/${id}`, { token: T.admin, body: { notas: "x" } })).status, (await http("DELETE", `/examenes/${id}`, { token: T.admin })).status];
  153 |   med(`Crear/leer/editar/eliminar: ${s.join("/")}`, c.ev); expect(s).toEqual([201, 200, 200, 200]);
  154 | });
  155 | cp("CP-46", "Paciente lista sus exámenes con sus documentos", { req: "RF-4.1", tipo: "Funcional", tecnica: "Basada en especificación", entrada: "GET /examenes y /documentos/examen/{id} como paciente", esperado: "HTTP 200 con el examen propio y 2 documentos", sev: "Alta", cvss: "—", ref: "" }, async ({ med }) => {
  156 |   const e = await examenNuevo(T.medico, 1); await subir(T.medico, e.id, 1, [["a.pdf", pdf()], ["b.pdf", pdf()]]);
  157 |   const l = await http("GET", "/examenes", { token: T.paciente }), d = await http("GET", `/documentos/examen/${e.id}`, { token: T.paciente });
  158 |   med(`Lista HTTP ${l.status}, contiene el examen: ${l.json?.some?.((x) => x.id === e.id) ? "sí" : "no"}; documentos HTTP ${d.status} (${d.json?.length})`, l.ev, d.ev);
  159 |   expect(l.json.some((x) => x.id === e.id)).toBe(true); expect(d.json).toHaveLength(2);
  160 | });
  161 | cp("CP-47", "Paciente abre el detalle de su propio examen", { req: "RF-4.1", tipo: "Funcional (regresión)", tecnica: "Basada en cambios", entrada: "GET /examenes/{id} propio como paciente", esperado: "HTTP 200 con el detalle", sev: "Alta", cvss: "—", ref: "CWE-755 · A10:2025" }, async ({ med }) => {
  162 |   const e = await examenNuevo(T.medico, 1);
  163 |   const r = await http("GET", `/examenes/${e.id}`, { token: T.paciente }), m = await http("GET", `/examenes/${e.id}`, { token: T.medico });
  164 |   med(`Paciente HTTP ${r.status} («${r.json?.glosa || "ok"}»); médico HTTP ${m.status}`, r.ev, m.ev.slice(0, 120));
  165 |   expect(r.status).toBe(200);
  166 | });
  167 | 
  168 | /* ---------- Documentos ---------- */
  169 | cp("CP-48", "Paciente descarga su documento íntegro y en menos de 10 s", { req: "RF-4.2 / RF-4", tipo: "Funcional", tecnica: "Comparación SHA-256", entrada: "PDF de 9,5 MB subido por el médico", esperado: "Subida y descarga ≤ 10 s; hash idéntico", sev: "Alta", cvss: "—", ref: "" }, async ({ med }) => {
  170 |   const e = await examenNuevo(T.medico, 1), orig = pdf(9.5 * 1048576), h = (b) => crypto.createHash("sha256").update(b).digest("hex");
  171 |   const s = await subir(T.medico, e.id, 1, [["grande.pdf", orig]]), d = await http("GET", `/documentos/${s.json.documentos[0].id}`, { token: T.paciente });
  172 |   med(`Subida ${s.ms} ms, descarga ${d.ms} ms, SHA-256 ${h(orig) === h(d.buf) ? "idéntico" : "distinto"} (${h(d.buf).slice(0, 12)}…)`, s.ev, d.ev);
  173 |   expect(s.ms).toBeLessThan(10000); expect(d.ms).toBeLessThan(10000); expect(h(d.buf)).toBe(h(orig));
  174 | });
  175 | cp("CP-49", "Carga múltiple: 3, 10 y 11 archivos", { req: "ERS 2.2 / RF-3.2", tipo: "Funcional", tecnica: "Valores límite", entrada: "Lotes de 3, 10 y 11 PDF", esperado: "3 y 10 aceptados; 11 rechazado con error 4xx controlado", sev: "Baja", cvss: "—", ref: "CWE-755" }, async ({ med }) => {
  176 |   const e = await examenNuevo(T.medico, 2), lote = (k) => Array.from({ length: k }, (_, i) => [`d${i}.pdf`, pdf()]);
  177 |   const r = []; for (const k of [3, 10, 11]) r.push(await subir(T.medico, e.id, 2, lote(k)));
  178 |   med(`3 → ${r[0].status} · 10 → ${r[1].status} · 11 → ${r[2].status}`, ...r.map((x) => x.ev.slice(0, 200)));
  179 |   expect(r[0].status).toBe(201); expect(r[1].status).toBe(201); expect(r[2].status >= 400 && r[2].status < 500).toBe(true);
  180 | });
  181 | cp("CP-50", "Formatos de documento admitidos", { req: "RF-4.3", tipo: "Funcional (regresión)", tecnica: "Partición de equivalencia", entrada: "PDF, DOC, PPT, JPG y PNG", esperado: "Los cinco formatos se aceptan (HTTP 201)", sev: "Alta", cvss: "—", ref: "RF-4.3" }, async ({ med }) => {
  182 |   const e = await examenNuevo(T.medico, 2);
  183 |   const f = [["PDF", "a.pdf", "application/pdf"], ["DOC", "a.doc", "application/msword"], ["PPT", "a.ppt", "application/vnd.ms-powerpoint"], ["JPG", "a.jpg", "image/jpeg"], ["PNG", "a.png", "image/png"]], r = [];
  184 |   for (const [et, nom, tipo] of f) r.push([et, await subir(T.medico, e.id, 2, [[nom, pdf(), tipo]])]);
  185 |   med(r.map(([t, x]) => `${t}: ${x.status}`).join(" · "), ...r.map(([t, x]) => `${t} ${x.ev.slice(0, 180)}`));
  186 |   expect(r.filter(([, x]) => x.status !== 201).map(([t]) => t)).toEqual([]);
  187 | });
  188 | cp("CP-51", "Límite de 10 MB por archivo", { req: "RF-4.3 / NFR-USAB-3", tipo: "Funcional", tecnica: "Valores límite", entrada: "10 MB exactos y 10 MB + 1 byte", esperado: "Primero 201; segundo 413 o 400", sev: "Baja", cvss: "—", ref: "CWE-755 · A10:2025" }, async ({ med }) => {
  189 |   const e = await examenNuevo(T.medico, 2), a = await subir(T.medico, e.id, 2, [["a.pdf", pdf(10485760)]]), b = await subir(T.medico, e.id, 2, [["b.pdf", pdf(10485761)]]);
  190 |   med(`10 MB: ${a.status}; 10 MB + 1 byte: ${b.status} (${b.text.slice(0, 60).replace(/\s+/g, " ")})`, a.ev, b.ev);
  191 |   expect(a.status).toBe(201); expect([400, 413]).toContain(b.status);
  192 | });
  193 | cp("CP-52", "Subida y descarga de documentos quedan auditadas", { req: "RF-5.1", tipo: "Normativo", tecnica: "Basada en especificación", entrada: "Subir y descargar un documento", esperado: "Un evento por cada acción", sev: "Alta", cvss: "5.3", ref: "CWE-778 · A09:2025" }, async ({ med }) => {
  194 |   const e = await examenNuevo(T.medico, 2), n0 = Number(sql("SELECT count(*) FROM auditoria")), s = await subir(T.medico, e.id, 2, [["a.pdf", pdf()]]), n1 = Number(sql("SELECT count(*) FROM auditoria"));
  195 |   const d = await http("GET", `/documentos/${s.json.documentos[0].id}`, { token: T.medico }), n2 = Number(sql("SELECT count(*) FROM auditoria"));
  196 |   med(`Subida: ${n1 - n0} evento; descarga (HTTP ${d.status}): ${n2 - n1} eventos`, s.ev, d.ev);
  197 |   expect(n1 - n0).toBe(1); expect(n2 - n1).toBe(1);
  198 | });
  199 | cp("CP-53", "Documentos en almacenamiento interno referenciados desde la BD", { req: "RF-4.4", tipo: "Funcional", tecnica: "Verificación en BD", entrada: "Columna documentos_examen.documento", esperado: "La BD guarda una referencia, no el binario", sev: "Media", cvss: "—", ref: "RF-4.4" }, async ({ med }) => {
  200 |   const t = sql("SELECT data_type FROM information_schema.columns WHERE table_name='documentos_examen' AND column_name='documento'");
  201 |   med(`El binario se guarda en la tabla (tipo ${t}); no hay columna de ruta`, t); expect(t).not.toBe("bytea");
  202 | });
  203 | cp("CP-54", "Datos sensibles cifrados en reposo", { req: "NFR-SEG-3", tipo: "Seguridad", tecnica: "Inspección de BD", entrada: "Alergias de una ficha y cabecera de un PDF en la BD", esperado: "Ningún dato clínico legible en la BD", sev: "Alta", cvss: "6.5", ref: "CWE-311 · A04:2025 · Ley 19.628 art. 11" }, async ({ med }) => {
  204 |   const f = (await http("POST", "/pacientes", { token: T.medico, body: fichaNueva() })).json, e = await examenNuevo(T.medico, f.id); await subir(T.medico, e.id, f.id, [["a.pdf", pdf()]]);
  205 |   const al = sql(`SELECT alergias FROM pacientes WHERE id=${f.id}`), cab = sql(`SELECT encode(substring(documento from 1 for 8),'escape') FROM documentos_examen WHERE examen_medico_id=${e.id}`);
  206 |   med(`En la BD se lee «${al}» y la cabecera «${cab}»`, al, cab); expect(al).not.toContain("Penicilina"); expect(cab).not.toContain("%PDF");
  207 | });
  208 | 
  209 | /* ---------- Robustez e inyección ---------- */
  210 | cp("CP-55", "Inyección SQL en login, búsqueda y parámetros", { req: "NFR-SEG-5", tipo: "Seguridad", tecnica: "Predicción de errores", entrada: "6 cargas (' OR '1'='1, UNION, ;DROP, comentario)", esperado: "Ninguna altera la consulta ni autentica", sev: "Crítica", cvss: "—", ref: "CWE-89" }, async ({ med }) => {
  211 |   const r = [];
  212 |   for (const p of ["admin' OR '1'='1", "admin'--", "' UNION SELECT 1,2,3--"]) r.push(await http("POST", "/autenticacion/login", { body: { nombre_usuario: p, password: "' OR '1'='1" } }));
  213 |   for (const p of ["1' OR '1'='1", "16789456-K'; DROP TABLE auditoria;--"]) r.push(await http("GET", `/pacientes/buscar/rut/${encodeURIComponent(p)}`, { token: T.medico }));
  214 |   r.push(await http("GET", `/pacientes/${encodeURIComponent("2 OR 1=1")}`, { token: T.medico }));
```
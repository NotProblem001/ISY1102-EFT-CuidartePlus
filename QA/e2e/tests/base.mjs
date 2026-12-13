import { test as t0, expect } from "@playwright/test";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";

export { expect };
export const API = process.env.API_URL || "http://localhost:4445";
export const TS = Date.now().toString(36);
export const EVID = fileURLToPath(new URL("../../evidencias/", import.meta.url));
const DB = process.env.DB_CONTAINER || "cuidarteplus-postgres-et";
export const CLAVE = "Qa#Prueba2026!";

/** Consulta directa a la BD de pruebas (solo verificación y limpieza de datos qa_). */
export const sql = (q) => execFileSync("docker", ["exec", "-i", DB, "psql", "-U", "postgres", "-d", "cuidarteplus", "-tA"], { input: q }).toString().trim();

const tapar = (s) => String(s).replace(/eyJ[\w-]+\.[\w-]+\.[\w-]+/g, "<JWT>").replace(/"(contrasena|password|contrasena_hash)":"[^"]*"/g, '"$1":"****"');
export async function http(method, url, { token, body, form, raw } = {}) {
  const headers = token ? { Authorization: `Bearer ${token}` } : {};
  if (body !== undefined) headers["Content-Type"] = "application/json";
  const t = performance.now();
  const r = await fetch(API + url, { method, headers, body: form ?? (body !== undefined ? (raw ? body : JSON.stringify(body)) : undefined) });
  const buf = Buffer.from(await r.arrayBuffer());
  const ms = Math.round(performance.now() - t), text = buf.toString("utf8");
  let json; try { json = JSON.parse(text); } catch {}
  const binario = /pdf|octet/.test(r.headers.get("content-type") || "");
  return { status: r.status, ms, buf, text, json, headers: r.headers, ev: `${method} ${url} → HTTP ${r.status} (${ms} ms) ${binario ? `[${buf.length} bytes]` : tapar(text).slice(0, 260)}` };
}
export const login = async (u, p = u) => (await http("POST", "/autenticacion/login", { body: { nombre_usuario: u, password: p } })).json?.token;

export function rutValido() {
  const c = String(20000000 + Math.floor(Math.random() * 4999999));
  let s = 0, m = 2;
  for (const d of [...c].reverse()) { s += d * m; m = m === 7 ? 2 : m + 1; }
  const r = 11 - (s % 11);
  return `${c}-${r === 11 ? 0 : r === 10 ? "K" : r}`;
}
let n = 0;
export const unico = (p) => `qa_${p}_${TS}${n++}`;
export const fichaNueva = (extra = {}) => ({ rut: rutValido(), primer_nombre: "Qa", apellido_paterno: "Prueba", fecha_nacimiento: "1950-05-10", sexo: "F", email: `${unico("p")}@cuidarte.test`, grupo_sanguineo: "O+", alergias: "Penicilina QA", ...extra });
export async function crearUsuario(admin, rol_id) {
  const nombre_usuario = unico("u");
  const r = await http("POST", "/usuarios", { token: admin, body: { nombre_usuario, contrasena_hash: CLAVE, correo: `${nombre_usuario}@cuidarte.test`, rol_id } });
  return { ...r.json, nombre_usuario, ev: r.ev };
}
/** PDF válido mínimo; `bytes` lo rellena hasta un tamaño dado. */
export const pdf = (bytes = 0) => {
  const b = Buffer.from("%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 300 200]>>endobj\ntrailer<</Root 1 0 R>>\n%%EOF\n");
  return bytes > b.length ? Buffer.concat([b, Buffer.alloc(bytes - b.length, "%")]) : b;
};
export async function subir(token, examen, paciente, archivos) {
  const form = new FormData();
  form.append("examen_medico_id", String(examen)); form.append("paciente_id", String(paciente));
  for (const [nombre, datos, tipo = "application/pdf"] of archivos) form.append("documentos", new Blob([datos], { type: tipo }), nombre);
  return http("POST", "/documentos", { token, form });
}
export const examenNuevo = async (token, paciente_id, extra = {}) => (await http("POST", "/examenes", { token, body: { tipo_examen_medico_id: 1, paciente_id, diagnosis: "[QA] control", tratamiento: "[QA]", observaciones: "[QA]", notas: "[QA]", ...extra } })).json;
export const limpiar = () => sql("DELETE FROM pacientes WHERE primer_nombre ILIKE 'qa%'; DELETE FROM usuarios WHERE nombre_usuario LIKE 'qa\\_%'; DELETE FROM roles WHERE nombre LIKE 'qa\\_%'; DELETE FROM examen_medico WHERE diagnosis LIKE '[QA]%';");

export async function entrar(page, u, p = u) {
  await page.goto("/login");
  const cerrar = page.getByRole("button", { name: "Cerrar", exact: true });
  if (await cerrar.isVisible().catch(() => false)) await cerrar.click();
  await page.getByTestId("input-nombre-usuario").fill(u);
  await page.getByTestId("input-password").fill(p);
  await page.getByTestId("button-login").click();
  await page.waitForURL("**/home");
}
export const foto = (page, nombre, opt = {}) => page.screenshot({ path: `${EVID}${nombre}.png`, ...opt });

/** Declara un caso del plan. `med(texto, ...evidencia)` fija el resultado obtenido antes de comprobarlo. */
export function cp(id, nombre, meta, fn) {
  t0(`${id} ${nombre}`, { annotation: { type: "meta", description: JSON.stringify({ id, nombre, ...meta }) } }, async ({ page, context }, info) => {
    const med = (texto, ...ev) => info.annotations.push({ type: "obtenido", description: texto }, { type: "evidencia", description: JSON.stringify(ev) });
    await fn({ page, context, info, med });
  });
}
export const test = t0;

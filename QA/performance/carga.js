// k6 run -e PERFIL=normal|usuarios200|estres|volumen QA/performance/carga.js
import http from "k6/http";
import { check, sleep } from "k6";
import { Trend } from "k6/metrics";

const API = __ENV.API_URL || "http://localhost:4445", P = __ENV.PERFIL || "normal";
const perfiles = {
  normal: { stages: [{ duration: "10s", target: 20 }, { duration: "60s", target: 20 }, { duration: "5s", target: 0 }], pausa: 1 },
  volumen: { stages: [{ duration: "10s", target: 20 }, { duration: "60s", target: 20 }, { duration: "5s", target: 0 }], pausa: 1 },
  usuarios200: { stages: [{ duration: "20s", target: 200 }, { duration: "90s", target: 200 }, { duration: "10s", target: 0 }], pausa: 1 },
  estres: { stages: [{ duration: "30s", target: 200 }, { duration: "30s", target: 400 }, { duration: "30s", target: 800 }, { duration: "10s", target: 0 }], pausa: 0.1 },
};
export const options = { stages: perfiles[P].stages, summaryTrendStats: ["avg", "med", "p(90)", "p(95)", "p(99)", "max"],
  thresholds: { http_req_duration: ["p(95)<300"], http_req_failed: ["rate<0.01"] } };
const t = { listar_pacientes: new Trend("op_listar_pacientes", true), buscar_rut: new Trend("op_buscar_rut", true), listar_examenes: new Trend("op_listar_examenes", true), crear_examen: new Trend("op_crear_examen", true), editar_examen: new Trend("op_editar_examen", true) };
const J = { "Content-Type": "application/json" };

export function setup() {
  return { token: http.post(`${API}/autenticacion/login`, JSON.stringify({ nombre_usuario: "medico", password: "medico" }), { headers: J }).json("token") };
}
export default function ({ token }) {
  const h = { headers: { ...J, Authorization: `Bearer ${token}` } };
  const medir = (op, r, cod) => { t[op].add(r.timings.duration); check(r, { [`${op} ${cod}`]: (x) => x.status === cod }); return r; };
  medir("listar_pacientes", http.get(`${API}/pacientes`, h), 200);
  medir("buscar_rut", http.get(`${API}/pacientes/buscar/rut/16789456-K`, h), 200);
  medir("listar_examenes", http.get(`${API}/examenes/paciente/2`, h), 200);
  if (__ITER % 5 === 0) {
    const e = medir("crear_examen", http.post(`${API}/examenes`, JSON.stringify({ tipo_examen_medico_id: 1, paciente_id: 3, diagnosis: "[QA] k6" }), h), 201);
    if (e.status === 201) medir("editar_examen", http.put(`${API}/examenes/${e.json("id")}`, JSON.stringify({ notas: "k6" }), h), 200);
  }
  sleep(perfiles[P].pausa);
}
export function handleSummary(d) {
  const m = d.metrics, v = (k) => m[k]?.values;
  const r = { perfil: P, peticiones: v("http_reqs").count, rps: v("http_reqs").rate, vus_max: v("vus_max").value, error_pct: v("http_req_failed").rate * 100, total: v("http_req_duration"), operaciones: Object.fromEntries(Object.keys(t).map((k) => [k, v("op_" + k)])) };
  return { stdout: `${P}: ${r.peticiones} pet., ${r.rps.toFixed(1)} rps, VU ${r.vus_max}, p95 ${r.total["p(95)"].toFixed(1)} ms, p99 ${r.total["p(99)"].toFixed(1)}, máx ${r.total.max.toFixed(0)}, errores ${r.error_pct.toFixed(2)} %\n` + Object.entries(r.operaciones).map(([k, x]) => `  ${k}: p95 ${x?.["p(95)"].toFixed(1)}`).join("\n") + "\n",
    [`QA/reports/k6-${P}.json`]: JSON.stringify(r, null, 2) };
}

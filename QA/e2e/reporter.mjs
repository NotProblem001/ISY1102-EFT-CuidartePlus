import fs from "node:fs";
import { fileURLToPath } from "node:url";
const OUT = fileURLToPath(new URL("../reports/", import.meta.url));

// Un caso sin «obtenido» nunca llegó a medir: se informa BLOQUEADO (falla del script), no como defecto.
export default class {
  filas = [];
  onTestEnd(t, r) {
    const a = Object.fromEntries(t.annotations.concat(r.annotations ?? []).map((x) => [x.type, x.description]));
    if (!a.meta) return;
    const midio = a.obtenido !== undefined;
    this.filas.push({ ...JSON.parse(a.meta), navegador: t.parent.project()?.name, estado: r.status === "passed" ? "APROBADO" : midio ? "FALLIDO" : "BLOQUEADO",
      obtenido: a.obtenido ?? (r.error?.message || "").split("\n")[0], evidencia: a.evidencia ? JSON.parse(a.evidencia) : [], duracion_ms: r.duration, fecha: r.startTime.toISOString() });
  }
  onEnd() {
    if (!this.filas.length) return;
    const n = (e) => this.filas.filter((f) => f.estado === e).length;
    const resumen = { total: this.filas.length, aprobados: n("APROBADO"), fallidos: n("FALLIDO"), bloqueados: n("BLOQUEADO") };
    const f = process.env.SALIDA || "playwright-casos.json";
    fs.writeFileSync(OUT + f, JSON.stringify({ resumen, resultados: this.filas }, null, 2));
    console.log("\nResumen ERS:", JSON.stringify(resumen), "→ QA/reports/" + f);
  }
}

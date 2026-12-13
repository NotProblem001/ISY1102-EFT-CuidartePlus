"""Figuras del informe y de la presentación. Los gráficos leen QA/reports; nada se escribe a mano."""
import json, pathlib
import datos
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
B = pathlib.Path(__file__).parent; R = B.parent / "reports"; F = B / "fig"
plt.rcParams.update({"font.family": "Arial", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
AZ, AZC, NAR, NARC, GR, GRC, OK, MAL, TX = "#1F6F8B", "#E3F0F4", "#B4531F", "#FBEBE1", "#5B6770", "#F0F2F4", "#2E8B57", "#C0392B", "#1E2A32"
J = lambda f: json.loads((R / f).read_text("utf-8"))

def caja(ax, x, y, w, h, t, sub="", fc=AZC, ec=AZ, fs=10):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=.08", fc=fc, ec=ec, lw=1.3))
    n = sub.count("\n") + 1 if sub else 0
    ax.text(x + w / 2, y + h - .2 if sub else y + h / 2, t, ha="center", va="top" if sub else "center", weight="bold", fontsize=fs, color=TX)
    if sub: ax.text(x + w / 2, y + h - .52 - .22 * t.count("\n"), sub, ha="center", va="top", fontsize=fs - 1.8, color=TX, linespacing=1.35)
def flecha(ax, a, b, t="", c=GR, dy=.1):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=c, lw=1.5, shrinkA=0, shrinkB=0))
    if t: ax.text((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + dy, t, ha="center", va="bottom", fontsize=8.2, color=TX)
def lienzo(w, h):
    f, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off"); f.subplots_adjust(0, 0, 1, 1); return f, ax
def guardar(f, n): f.savefig(F / f"{n}.png", dpi=220, facecolor="white"); plt.close(f)

def arquitectura():
    f, ax = lienzo(9.6, 4.5)
    ax.add_patch(Rectangle((2.55, .35), 6.85, 3.75, fill=False, ec=GR, ls=(0, (5, 4)), lw=1.1)); ax.text(2.7, 3.82, "Equipo con Docker Compose (red cuidarteplus-network)", fontsize=8.5, color=GR)
    caja(ax, .15, 1.6, 1.75, 1.2, "Navegador", "Admin, médico,\npaciente y visitante", GRC, GR)
    caja(ax, 2.95, 2.5, 2.1, 1.0, "Frontend", "React 19 + MUI\nnginx · puerto 3334")
    caja(ax, 4.95, .75, 2.15, 1.0, "API REST", "Express 4 + JWT\nNode 18 · puerto 4445")
    caja(ax, 7.6, 2.0, 1.6, 1.3, "PostgreSQL 15", "8 tablas, fichas,\nPDF (bytea)\npuerto 15443", NARC, NAR)
    flecha(ax, (1.9, 2.7), (2.95, 2.95)); flecha(ax, (1.9, 1.75), (4.95, 1.2), "JSON + Bearer JWT (HTTP)", NAR, -.42)
    ax.text(2.1, 2.92, "HTTP", fontsize=8.2, color=TX); flecha(ax, (7.1, 1.5), (7.9, 2.0), "", GR); ax.text(7.62, 1.55, "SQL (pg)", fontsize=8.2, color=TX)
    guardar(f, "arquitectura")

def pipeline():
    f, ax = lienzo(9.6, 5.2)
    E = [("1. Pre-commit", "Gitleaks\nESLint\nPruebas unitarias"), ("2. Pull request", "Semgrep + 6 reglas\nnpm audit\nRevisión por pares"), ("3. Construcción", "Imagen sin root\nSBOM CycloneDX\nTrivy"), ("4. Pruebas", "Regresión + E2E\nMatriz de roles\nk6 · axe · ZAP"), ("5. Despliegue", "Firma de imagen\nAprobación manual\nMigración + backup"), ("6. Operación", "Alertas y auditoría\nSLO 99,5 %\nParches mensuales")]
    G = ["0 secretos", "0 ERROR SAST\n0 altas con parche", "0 críticas\nen imagen", "100 % casos críticos\np95 < 300 ms", "Acta firmada\nRollback probado", "MTTR crítico\n≤ 72 h"]
    w, g = 1.38, .19
    for i, (t, s) in enumerate(E):
        x = .18 + i * (w + g); hecho = i in (0, 1, 2, 3)
        caja(ax, x, 3.2, w, 1.3, t, s, AZC if hecho else GRC, AZ if hecho else GR, 9.6)
        caja(ax, x, 1.4, w, .9, "Puerta", G[i], NARC, NAR, 9.2); flecha(ax, (x + w / 2, 3.2), (x + w / 2, 2.3))
        if i < 5: flecha(ax, (x + w, 3.78), (x + w + g, 3.78))
    ax.annotate("", (.87, .95), (8.7, .95), arrowprops=dict(arrowstyle="-|>", color=MAL, lw=1.5)); ax.text(4.8, .62, "Si una puerta falla, el cambio se detiene y vuelve al desarrollador; los hallazgos de operación alimentan el siguiente plan de pruebas", ha="center", fontsize=8.5, color=TX)
    ax.add_patch(Rectangle((.2, .13), .25, .2, fc=AZC, ec=AZ)); ax.text(.55, .23, "Ejecutado en esta iteración (salvo pruebas unitarias e imagen sin root)", va="center", fontsize=8); ax.add_patch(Rectangle((6.6, .13), .25, .2, fc=GRC, ec=GR)); ax.text(6.95, .23, "Propuesto", va="center", fontsize=8)
    ax.text(.2, 4.88, "Controles de seguridad automatizados por etapa", fontsize=11, weight="bold", color=TX)
    guardar(f, "pipeline")

def casos():
    T = datos.casos(); return [c for c in T if c["grupo"] == "regresion"], [c for c in T if c["grupo"] == "nuevo"]
def resultados():
    ant = J("linea-base/resultados-pruebas.json")["resultados"]; reg, nue = casos()
    c = lambda L: (sum(x["estado"] == "APROBADO" for x in L), sum(x["estado"] == "FALLIDO" for x in L))
    filas = [("Iteración anterior\n(28 casos)", *c(ant)), ("Regresión\n(mismos 28 casos)", *c(reg)), (f"Casos nuevos\n({len(nue)} casos)", *c(nue))]
    f, ax = plt.subplots(figsize=(8, 2.9))
    for i, (t, a, m) in enumerate(filas):
        y = 2 - i; ax.barh(y, a, .5, color=OK, label="Aprobado" if i == 0 else None); ax.barh(y, m, .5, left=a + .25, color=MAL, label="Fallido" if i == 0 else None)
        ax.text(a / 2, y, a, ha="center", va="center", color="white", weight="bold"); ax.text(a + .25 + m / 2, y, m, ha="center", va="center", color="white", weight="bold"); ax.text(a + m + 1, y, f"{100 * a / (a + m):.0f} % aprobado".replace(".", ","), va="center", color=TX)
    ax.set_yticks([2, 1, 0], [x[0] for x in filas]); ax.set_xticks([]); ax.spines[["bottom", "left"]].set_visible(False); ax.tick_params(length=0); ax.set_xlim(0, max(a + m for _, a, m in filas) + 12)
    ax.legend(loc="upper center", bbox_to_anchor=(.45, 1.16), ncol=2, frameon=False); f.tight_layout(); guardar(f, "resultados")

def rbac():
    T = J("matriz-rbac.json"); f, ax = plt.subplots(figsize=(7.4, 6.6)); roles = ["anonimo", "paciente", "medico", "admin"]
    for i, r in enumerate(T):
        for j, k in enumerate(roles):
            c = r["celdas"][k]; ax.add_patch(Rectangle((j + .02, len(T) - i - 1 + .04), .96, .92, fc="#DDEFE4" if c["ok"] else "#F6D5D1", ec="none"))
            ax.text(j + .5, len(T) - i - .5, f"{'' if c['ok'] else '✗ '}{c['http']}", ha="center", va="center", fontsize=9, weight="normal" if c["ok"] else "bold", color=TX, family="DejaVu Sans")
    ax.set_xlim(0, 4); ax.set_ylim(0, len(T)); ax.set_yticks([len(T) - i - .5 for i in range(len(T))], [r["operacion"] for r in T], fontsize=9); ax.set_xticks([.5, 1.5, 2.5, 3.5], ["Anónimo", "Paciente", "Médico", "Administrador"]); ax.xaxis.tick_top(); ax.tick_params(length=0); ax.spines[:].set_visible(False); f.tight_layout(); guardar(f, "rbac")

def carga():
    P = [("normal", "Nominal\n20 usuarios"), ("volumen", "Volumen\n20 usuarios, 5.020 fichas"), ("usuarios200", "Requisito ERS\n200 usuarios"), ("estres", "Estrés\n800 usuarios")]; d = [J(f"k6-{p}.json") for p, _ in P]
    f, ax = plt.subplots(figsize=(8, 3.3)); v = [x["total"]["p(95)"] for x in d]; ax.bar(range(4), v, .5, color=[MAL if y >= 300 else AZ for y in v])
    for i, y in enumerate(v): ax.text(i, y + max(v) * .02, f"{y:,.0f} ms".replace(",", "."), ha="center", weight="bold", color=TX)
    ax.axhline(300, color=NAR, ls="--", lw=1.3); ax.text(-.42, 304, "Límite ERS: 300 ms", ha="left", va="bottom", color=TX, fontsize=9); ax.set_xlim(-.5, 3.5); ax.set_xticks(range(4), [t for _, t in P]); ax.set_ylabel("p95 de respuesta (ms)"); ax.tick_params(length=0); ax.grid(axis="y", color="#E5E8EB"); ax.set_axisbelow(True); ax.set_ylim(0, max(max(v), 300) * 1.15); f.tight_layout(); guardar(f, "carga")

if __name__ == "__main__":
    arquitectura(); pipeline()
    for g in (resultados, rbac, carga):
        try: g()
        except FileNotFoundError as e: print("pendiente", g.__name__, e.filename)

"""Une los resultados de todas las herramientas, calcula CVSS 3.1 y agrupa los casos fallidos en defectos."""
import json, math, pathlib, re
R = pathlib.Path(__file__).parent.parent / "reports"
J = lambda f: json.loads((R / f).read_text("utf-8"))
SEV = {"Crítico": "Crítica", "Grave": "Alta", "Moderado": "Media", "Leve": "Baja"}
num = lambda x, d=0: f"{x:,.{d}f}".replace(",", "¤").replace(".", ",").replace("¤", ".")

def casos():
    reg = [dict(id=c["id"], nombre=c["nombre"], req=c["requerimiento"], tipo=c["tipo"], esperado=c["esperado"], obtenido=c["obtenido"], estado=c["estado"], grupo="regresion", ev=c["evidencia"]) for c in J("regresion.json")["resultados"]]
    nue = [dict(id=c["id"], nombre=c["nombre"], req=c["req"], tipo=c["tipo"], tecnica=c["tecnica"], entrada=c["entrada"], esperado=c["esperado"], obtenido=c["obtenido"], estado=c["estado"], grupo="nuevo", ev=c["evidencia"]) for c in J("playwright-casos.json")["resultados"]]
    cp = J("playwright-compat.json")["resultados"]; nom = {"chrome": "Chrome", "firefox": "Firefox", "safari-webkit": "Safari (WebKit)", "edge": "Edge", "movil-android": "Android Pixel 7", "tablet-ipad": "iPad"}
    b = cp[0]; nue.append(dict(id="CP-75", nombre=b["nombre"], req=b["req"], tipo=b["tipo"], tecnica=b["tecnica"], entrada=b["entrada"], esperado=b["esperado"], obtenido=f"{sum(x['estado'] == 'APROBADO' for x in cp)} de 6 entornos correctos: " + ", ".join(nom[x["navegador"]] for x in cp), estado="APROBADO" if all(x["estado"] == "APROBADO" for x in cp) else "FALLIDO", grupo="nuevo", ev=[x["obtenido"] for x in cp]))
    for id_, p, n, req, ent in [("CP-76", "normal", "Tiempo de respuesta con carga nominal", "NFR-PERF-1", "20 usuarios, 1 s de pausa, 60 s sostenidos"), ("CP-77", "usuarios200", "Capacidad para 200 usuarios concurrentes", "NFR-PERF-3", "200 usuarios, 1 s de pausa, 90 s sostenidos"), ("CP-78", "volumen", "Tiempo de respuesta con volumen realista", "NFR-PERF-1", "20 usuarios con 5.020 fichas y 20.000 exámenes")]:
        k = J(f"k6-{p}.json"); p95 = k["total"]["p(95)"]
        nue.append(dict(id=id_, nombre=n, req=req, tipo="Rendimiento", tecnica="Prueba de carga" if p != "volumen" else "Prueba de volumen", entrada=ent, esperado="p95 < 300 ms y errores < 1 %", obtenido=f"p95 {num(p95)} ms; {num(k['rps'])} peticiones/s; errores {num(k['error_pct'], 2)} %", estado="APROBADO" if p95 < 300 and k["error_pct"] < 1 else "FALLIDO", grupo="nuevo", ev=[]))
    lh = {x["pagina"]: x for x in J("lighthouse.json")}; h = lh["Inicio (médico)"]
    nue.append(dict(id="CP-79", nombre="Carga de la página principal en móvil", req="NFR-PERF-2", tipo="Rendimiento", tecnica="Lighthouse, mediana de 3", entrada="Carga en frío, red 1,6 Mbps y 150 ms, CPU ×4", esperado="Contenido principal visible (LCP) < 2 s", obtenido=f"LCP {num(h['lcp'] / 1000, 1)} s en inicio y {num(lh['Acceso']['lcp'] / 1000, 1)} s en acceso", estado="APROBADO" if h["lcp"] < 2000 else "FALLIDO", grupo="nuevo", ev=[]))
    T = reg + nue; T.sort(key=lambda c: c["id"]); assert len({c["id"] for c in T}) == len(T) == 80; return T

def cvss(v):
    m = dict(x.split(":") for x in v.split("/")); S = m["S"] == "C"
    w = {"AV": dict(N=.85, A=.62, L=.55, P=.2), "AC": dict(L=.77, H=.44), "PR": dict(N=.85, L=.68 if S else .62, H=.5 if S else .27), "UI": dict(N=.85, R=.62)}; c = dict(H=.56, L=.22, N=0)
    iss = 1 - (1 - c[m["C"]]) * (1 - c[m["I"]]) * (1 - c[m["A"]]); imp = 7.52 * (iss - .029) - 3.25 * (iss - .02) ** 15 if S else 6.42 * iss
    if imp <= 0: return 0.0
    e = 8.22 * math.prod(w[k][m[k]] for k in w); t = min((1.08 if S else 1) * (imp + e), 10); i = round(t * 100000)
    return i / 100000 if i % 10000 == 0 else (i // 10000 + 1) / 10
assert cvss("AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H") == 9.8 and cvss("AV:N/AC:L/PR:L/UI:N/S:C/C:L/I:L/A:N") == 6.4
V = lambda s: "AV:N/AC:%s/PR:%s/UI:%s/S:U/C:%s/I:%s/A:%s" % tuple(s)

# id, severidad, título, casos, vector (AC PR UI C I A) o None, norma, corrección, plazo en días
D = [
 ("D-01", "Crítica", "Cualquiera elimina usuarios y administra roles sin autenticarse", "07 08 35", "LNNNHH", "CWE-306/862 · A01:2025", "Middleware único requireAuth + requireRole(admin) en users.js y roles.js", 3),
 ("D-02", "Crítica", "Cualquier paciente crea cuentas de administrador", "09 35", "LLNHHH", "CWE-269 · A01:2025", "POST /usuarios solo para admin", 3),
 ("D-03", "Crítica", "Un médico se asigna a sí mismo el rol administrador", "36", "LLNHHH", "CWE-269 · A01:2025", "Solo el admin envía rol_id; ignorarlo en los demás roles", 3),
 ("D-04", "Crítica", "Registrarse con el RUT de otra persona entrega su ficha clínica", "34", "LNNHHN", "CWE-287/639 · A01:2025", "Vincular la ficha solo tras verificar identidad por correo o en el centro", 3),
 ("D-05", "Crítica", "Credenciales por defecto publicadas en la pantalla de acceso", "69", "LNNHHH", "CWE-1392 · A02:2025", "Quitar la guía, rotar las claves semilla y forzar el cambio inicial", 3),
 ("D-06", "Crítica", "Contraseñas almacenadas en texto plano", "05", "LHNHHN", "CWE-256 · A04:2025 · Ley 19.628 art. 11", "bcrypt (costo 12) y migración de claves en el siguiente acceso", 7),
 ("D-07", "Alta", "El paciente modifica sus propios datos clínicos", "14", "LLNNHN", "CWE-863 · A01:2025", "Lista blanca de campos por rol en PUT /pacientes", 7),
 ("D-08", "Alta", "El paciente no puede abrir el detalle de su examen (HTTP 500)", "47 64", None, "CWE-755 · A10:2025", "Mover el filtro de paciente al WHERE, antes del GROUP BY", 7),
 ("D-09", "Alta", "Solo se aceptan PDF; se perdió JPG y PNG", "50", None, "RF-4.3", "Lista de tipos de la ERS validada por firma del archivo", 14),
 ("D-10", "Alta", "La sesión no se cierra ni se renueva en el servidor", "29 30", "HNNHHN", "CWE-613 · A07:2025", "Logout con lista de revocación y refresh token rotatorio", 14),
 ("D-11", "Alta", "Sin límite de intentos y con contraseñas débiles", "03 06 31", "LNNLLN", "CWE-307/521 · A07:2025", "express-rate-limit, bloqueo temporal y política de 12 caracteres", 14),
 ("D-12", "Alta", "Comunicación sin TLS", "56", "HNNHHN", "CWE-319 · A04:2025", "Proxy nginx con TLS 1.2+ y HSTS", 14),
 ("D-13", "Alta", "Datos clínicos y documentos sin cifrar, dentro de la BD", "53 54", "LHNHNN", "CWE-311 · A04:2025 · Ley 19.628 art. 11", "Almacenamiento interno cifrado, pgcrypto para campos sensibles", 30),
 ("D-14", "Alta", "Auditoría incompleta y falsificable", "20 21 35 52", "LLNNLN", "CWE-778/117 · A09:2025", "Quitar POST /auditoria; registrar lecturas y descargas en el servidor", 14),
 ("D-15", "Alta", "Eliminar un usuario responde error, pero lo borra sin auditar", "39", None, "CWE-755 · A10:2025", "Transacción única y usuario_id numérico en la auditoría", 7),
 ("D-16", "Alta", "El médico no puede eliminar y el borrado es físico", "35 43 44", None, "RF-3.3 · Ley 20.584 art. 13", "Columna eliminado_en y permiso al rol médico", 14),
 ("D-17", "Alta", "Sin consentimiento y con datos personales inventados", "28 33", None, "Ley 19.628 arts. 4, 9 y 10", "Casilla de consentimiento, política con base legal y campos vacíos", 14),
 ("D-18", "Alta", "Imagen sin soporte, con root y dependencias vulnerables", "27", None, "CWE-1104/250 · A03:2025", "Node 24 LTS, USER node y npm audit en el pipeline", 14),
 ("D-19", "Alta", "La respuesta se degrada con volumen de datos real", "78", None, "ISO/IEC 25010 Eficiencia", "Paginación en servidor (LIMIT/OFFSET) en los listados", 30),
 ("D-20", "Alta", "La fecha de nacimiento se muestra con un día menos", "80", None, "CWE-682", "Enviar la fecha como AAAA-MM-DD y mostrarla sin conversión de zona horaria", 7),
 ("D-21", "Media", "Validación débil de archivos y errores 500 en los límites", "17 49 51", "LLNNLN", "CWE-434 · A06:2025", "Validar firma del archivo; manejador de errores de multer con 400/413", 30),
 ("D-22", "Media", "Errores internos expuestos, CORS abierto y sin cabeceras", "22 23", "LNNLNN", "CWE-209/942/693 · A02:2025", "helmet, lista de orígenes y mensajes genéricos", 30),
 ("D-23", "Media", "La página principal tarda más de 2 s en móvil", "79", None, "ISO/IEC 25010 Eficiencia", "Dividir el código por ruta (React.lazy) y comprimir imágenes", 30),
 ("D-24", "Media", "Contraste, letra y formulario móvil bajo lo exigido", "71 72 73", None, "WCAG 2.2 AA · Ley 20.422", "Ajustar paleta, tipografía mínima, lang=es y ancho en móvil", 30),
 ("D-25", "Media", "Se aceptan RUT con dígito verificador incorrecto", "04", None, "CWE-1286", "Módulo 11 en el servidor", 30),
 ("D-26", "Baja", "El paciente ve la pantalla de gestión de pacientes", "65", None, "CWE-425 · A01:2025", "Usar RequireMedico, que ya existe, en la ruta /pacientes", 30),
 ("D-27", "Baja", "Seis endpoints sin documentar en OpenAPI", "57", None, "ERS 3.1.2", "Generar y validar el contrato en el pipeline", 60),
]
K = ("id", "sev", "titulo", "casos", "vector", "ref", "fix", "dias")
def defectos():
    L = []
    for d in D:
        x = dict(zip(K, d)); x["casos"] = ["CP-" + c for c in x["casos"].split()]
        x["vector"] = V(x["vector"]) if x["vector"] else None; x["cvss"] = cvss(x["vector"]) if x["vector"] else None; L.append(x)
    malos = {c["id"] for c in casos() if c["estado"] == "FALLIDO"}; cub = {c for d in L for c in d["casos"]}; assert malos == cub, malos ^ cub
    return L
REQ = ["RF-1.1", "RF-1.2"] + [f"RF-2.{i}" for i in range(1, 9)] + [f"RF-3.{i}" for i in range(1, 4)] + [f"RF-4.{i}" for i in range(1, 5)] + ["RF-5.1"] + [f"NFR-SEG-{i}" for i in range(1, 10)] + [f"NFR-PERF-{i}" for i in (1, 2, 3)] + [f"NFR-USAB-{i}" for i in (1, 2, 3, 4)] + ["NFR-DIS-1", "NFR-DIS-2", "NFR-COMPAT-1", "NFR-COMPAT-2", "RB-1", "RB-2", "RB-3"]
def cobertura():
    T = casos(); return {r: [c for c in T if re.search(re.escape(r) + r"(?!\d)", c["req"])] for r in REQ}
if __name__ == "__main__":
    T = casos(); print(len(T), sum(c["estado"] == "APROBADO" for c in T))
    for d in defectos(): print(d["id"], d["sev"], d["cvss"], d["titulo"])
    for r, c in cobertura().items(): print(r, [x["id"] + x["estado"][0] for x in c])

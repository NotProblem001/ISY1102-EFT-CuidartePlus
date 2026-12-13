"""Genera el informe Word. Las cifras y tablas de resultados se leen de QA/reports."""
import re
import datos
from datos import J, num
from base import *

T = datos.casos(); C = {c["id"]: c for c in T}; D = datos.defectos(); COB = datos.cobertura()
ok = lambda L_: sum(c["estado"] == "APROBADO" for c in L_)
REG, NUE = [c for c in T if c["grupo"] == "regresion"], [c for c in T if c["grupo"] == "nuevo"]
ANT = {c["id"]: c["estado"] for c in J("linea-base/resultados-pruebas.json")["resultados"]}
assert sum(v == "APROBADO" for v in ANT.values()) == 11 and all(C[i]["estado"] == "APROBADO" for i, v in ANT.items() if v == "APROBADO")
NSEV = {s_: sum(x["sev"] == s_ for x in D) for s_ in ("Crítica", "Alta", "Media", "Baja")}
pct = lambda a, b: num(100 * a / b, 1) + " %"
AUTOR = "Matías Alejandro Araos Urra"
k = {x: J(f"k6-{x}.json") for x in ("normal", "usuarios200", "estres", "volumen")}; HM = {x["pagina"]: x for x in J("lighthouse.json")}["Inicio (médico)"]
p95 = lambda x: num(k[x]["total"]["p(95)"]) + " ms"
rb = J("matriz-rbac.json"); desv = sum(not c["ok"] for f in rb for c in f["celdas"].values()); NRB = sum(len(f["celdas"]) for f in rb); assert NRB == 80

# ------------------------------------------------------------------ Portada e índice
p = d.add_paragraph(); p.alignment = AL.CENTER; p.add_run().add_picture(str(QA / "informe" / "logo-duoc.png"), width=Cm(7.7))._inline.docPr.set("descr", "Duoc UC, Escuela de Informática y Telecomunicaciones")
for i, x in enumerate(("Sistema de", "exámenes médicos", "Cuidarte+")):
    centrado(x, 44, True, 90 if i == 0 else 0); d.paragraphs[-1].paragraph_format.line_spacing = 1.0; d.paragraphs[-1].paragraph_format.space_after = Pt(0)
centrado("Informe de ejecución actualizada del plan de pruebas", 18, ant=6)
centrado("ISY1102 Seguridad y Calidad en el Desarrollo de Software · EFT Caso B", 11, ant=4)
for i, (a, b) in enumerate((("Estudiante", AUTOR), ("Carrera", "Ingeniería Informática: Especialidad Desarrollo de Software"), ("Sección", "001V"), ("Docente", "José Luis Barría Vázquez"), ("Fecha", "13 de diciembre de 2026"))):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(95 if i == 0 else 0); p.paragraph_format.space_after = Pt(0); p.add_run(a + ": ").bold = True; p.add_run(b)
encabezado("Cuidarte+", "Informe de ejecución actualizada del plan de pruebas")
def rotulo(t): p = d.add_paragraph(); p.paragraph_format.page_break_before = True; r = p.add_run(t); r.bold = True; r.font.size = Pt(14)
rotulo("Historial de versiones")
tabla("", ("Fecha", "Versión", "Autor", "Descripción"), [("02-11-2026", "1.0", AUTOR, "Plan de pruebas del semestre y primera ejecución: 28 casos."), ("13-12-2026", "2.0", AUTOR, f"Plan ajustado a la ERS 2.0 y a la nueva versión del software. Se ejecutan {len(T)} casos y se actualizan hallazgos, mejoras y conclusiones.")], (2.3, 1.8, 4.2, 7.6), 10)
rotulo("Índice")
campo(d.add_paragraph(), 'TOC \\o "1-2" \\h \\z \\u', "Actualizar índice")

# ------------------------------------------------------------------ 1
H("1. Introducción y contexto")
H("1.1 Resumen de la iteración", 2)
P("CreaLab SpA entregó una nueva versión de Cuidarte+ y declaró haber incorporado funciones, corregido vulnerabilidades y reforzado el control de acceso por rol. Este informe documenta cómo se ajustó el plan de pruebas del semestre a esa versión y qué resultado dio su ejecución el 13 de diciembre de 2026.")
P(f"**La versión no está en condiciones de pasar a producción.** Se ejecutaron {len(T)} casos: {ok(T)} aprobados y {len(T) - ok(T)} fallidos ({pct(ok(T), len(T))} de aprobación). De los 17 casos que fallaron en la iteración anterior se corrigieron dos: la ficha clínica ya no se consulta sin autenticación y desapareció la demora artificial de cinco segundos. Los otros 15 siguen fallando y la actualización introdujo dos regresiones: el paciente no puede abrir el detalle de su examen y el sistema dejó de aceptar imágenes JPG y PNG.")
P(f"Los casos fallidos se agrupan en {len(D)} defectos: {NSEV['Crítica']} críticos, {NSEV['Alta']} altos, {NSEV['Media']} medios y {NSEV['Baja']} bajos. La ERS exige pruebas de penetración sin hallazgos críticos, por lo que los críticos bastan para rechazar la entrega.")
H("1.2 Empresa y sistema", 2)
P("CreaLab SpA es una empresa especializada en soluciones tecnológicas para pymes. Su producto Cuidarte+ es una plataforma web para clínicas y centros médicos que gestiona pacientes, exámenes médicos y documentos clínicos. La usan tres perfiles: el administrador gestiona usuarios y revisa la auditoría; el médico registra pacientes y exámenes; el paciente consulta y descarga sus resultados. El alcance vigente está en la Especificación de Requerimientos de Software (ERS) versión 2.0, del 24 de junio de 2026.")
P("El sistema trata datos personales sensibles: diagnósticos, alergias, enfermedades crónicas y resultados de exámenes. Un error de seguridad afecta la privacidad y la salud de personas concretas, y parte de los usuarios son adultos mayores. Por eso el plan prioriza el control de acceso, la integridad de la ficha y la facilidad de uso.")
H("1.3 Objetivos y alcance", 2)
L("Adaptar el plan de pruebas del semestre a la ERS 2.0 y a los cambios del código.", "Verificar si los defectos informados antes fueron corregidos y si aparecieron regresiones.", "Evaluar las funciones nuevas, el control de acceso por rol, el rendimiento, la usabilidad, la compatibilidad y el cumplimiento normativo.", "Comunicar los hallazgos con evidencia reproducible y proponer mejoras y un plan de mantenimiento.")
P("**Alcance.** Se prueban los módulos de autenticación, pacientes, exámenes y documentos, auditoría y usuarios, en la interfaz, la API y la base de datos, además del código, las dependencias y las imágenes de contenedor. Quedan fuera la infraestructura productiva, que no existe todavía, y las pruebas detalladas en la sección 5.7.")
H("1.4 Rol de la calidad y del cumplimiento normativo", 2)
P("El aseguramiento de la calidad no se limita a encontrar errores al final. En este proyecto cumple tres funciones: previene, al revisar requisitos y código antes de ejecutar; verifica, al comparar el sistema con criterios medibles; e informa, al entregar evidencia para decidir si se libera la versión. La referencia de calidad es ISO/IEC 25010, la de documentación de pruebas es ISO/IEC/IEEE 29119 y la de gestión de seguridad es ISO/IEC 27001.")
P("El cumplimiento legal se trata como un requisito más, con casos de prueba propios. Un sistema clínico puede funcionar correctamente y aun así ser inaceptable si almacena contraseñas en texto plano, no registra quién consultó una ficha o permite borrar antecedentes que deben conservarse.")
H("1.5 Arquitectura", 2)
P("La solución tiene tres capas desplegadas con Docker Compose. El navegador carga la aplicación React desde nginx y luego consulta directamente la API Express con un token JWT. La API opera sobre PostgreSQL, donde también se guardan los documentos.")
figura("informe/fig/arquitectura.png", "Arquitectura desplegada de Cuidarte+ y sus puertos")
P("De esta estructura se desprenden los puntos de control que guían el plan. La API está expuesta directamente, de modo que ocultar un botón en la interfaz no protege nada: la autorización debe residir en el backend. La base de datos concentra fichas, documentos y contraseñas. Todo el tráfico circula por HTTP sin cifrar.")
H("1.6 Cambios entre versiones", 2)
P("El alcance del cambio se determinó comparando el código recibido con el de la evaluación anterior. El resultado definió dónde concentrar las pruebas.")
tabla("Cambios detectados en el código y su efecto", ("Cambio", "Efecto verificado", "Casos"), [
    ("Se eliminó la demora artificial de 5 s", "Tiempos de respuesta normalizados", "CP-25, CP-76"),
    ("La búsqueda por RUT exige rol médico o administrador", "Se cerró la consulta anónima de fichas", "CP-10, CP-35"),
    ("Carga de hasta 10 documentos por examen", "Función nueva operativa con PDF", "CP-49, CP-62"),
    ("El filtro de archivos quedó restringido a PDF", "Regresión: se perdieron JPG y PNG", "CP-50"),
    ("Nuevo conteo de documentos en las consultas de exámenes", "Regresión: error 500 al abrir el detalle como paciente", "CP-47, CP-64"),
    ("Flujo que parte por el paciente y sigue con sus exámenes", "Función nueva operativa", "CP-60, CP-61"),
    ("Rutas de roles y autenticación sin correcciones de fondo", "Persisten los defectos críticos informados", "CP-05 a CP-09")], (5.5, 6, 2.6))

# ------------------------------------------------------------------ 2
H("2. Clasificación de requerimientos")
H("2.1 Criterio de clasificación", 2)
P("Un requerimiento funcional describe qué hace el sistema, por ejemplo registrar un examen, y se verifica comparando una acción con su resultado. Uno no funcional describe con qué calidad lo hace, por ejemplo responder en menos de 300 ms, y se verifica con una medición frente a un umbral. Los de seguridad y los normativos se separan porque tienen otra fuente, otro riesgo y otro responsable. Así, «el paciente descarga su documento» es funcional; «solo el titular lo descarga» es de seguridad; y «queda registro de quién lo descargó» es además normativo.")
def est(r):
    x = COB[r]; return "No ejecutado" if not x else "Cumple" if ok(x) == len(x) else "No cumple" if ok(x) == 0 else "Parcial"
ids = lambda r: ", ".join(x["id"][3:] for x in COB[r]) or "—"
H("2.2 Requerimientos funcionales y reglas de negocio", 2)
NF = {"RF-1.1": "Autenticarse con usuario y contraseña", "RF-1.2": "Cerrar sesión y revocar el token", "RF-2.1": "Autorregistro con rol paciente", "RF-2.2": "Buscar paciente", "RF-2.3": "Registrar paciente", "RF-2.4": "Editar paciente", "RF-2.5": "Visualizar paciente", "RF-2.6": "Administrador lista usuarios", "RF-2.7": "Administrador edita usuarios y roles", "RF-2.8": "Administrador elimina usuarios", "RF-3.1": "Médico registra examen", "RF-3.2": "Médico edita examen y documentos", "RF-3.3": "Médico elimina examen o documento, en forma lógica", "RF-4.1": "Paciente visualiza sus exámenes", "RF-4.2": "Paciente descarga sus documentos", "RF-4.3": "Adjuntar PDF, DOC, PPT, JPG y PNG", "RF-4.4": "Documentos en almacenamiento interno con referencia en BD", "RF-5.1": "Auditar toda acción crítica", "RB-1": "El paciente solo lee", "RB-2": "El administrador tiene acceso completo", "RB-3": "El médico ve a cualquier paciente"}
P("El estado «Parcial» indica que algunos casos del requerimiento aprobaron y otros fallaron.")
tabla("Requerimientos funcionales y reglas de negocio", ("ID", "Requerimiento", "Casos CP", "Estado"), [(r, n, ids(r), est(r)) for r, n in NF.items()], (1.6, 7, 5, 2))
H("2.3 Requerimientos no funcionales", 2)
ED, CI, CF = "Eficiencia de desempeño", "Capacidad de interacción", "Compatibilidad y flexibilidad"
NN = {"NFR-PERF-1": ("Operaciones CRUD en menos de 300 ms", ED), "NFR-PERF-2": ("Página principal en menos de 2 s en red móvil", ED), "NFR-PERF-3": ("200 usuarios concurrentes", ED), "NFR-USAB-1": ("Letra legible, contraste y controles grandes", CI), "NFR-USAB-2": ("Flujos claros", CI), "NFR-USAB-3": ("Ayuda y mensajes de error amigables", CI), "NFR-USAB-4": ("Acceder al paciente antes que a sus exámenes", CI), "NFR-DIS-1": ("Disponibilidad mensual de 99,5 %", "Fiabilidad"), "NFR-DIS-2": ("Actualizaciones seguras y planificadas", "Mantenibilidad"), "NFR-COMPAT-1": ("Chrome, Firefox, Safari y Edge", CF), "NFR-COMPAT-2": ("Adaptable a móviles y tabletas", CF)}
tabla("Requerimientos no funcionales según ISO/IEC 25010", ("ID", "Requerimiento", "Característica", "Casos CP", "Estado"), [(r, *n, ids(r), est(r)) for r, n in NN.items()], (2.7, 5, 3.6, 2.4, 2))
H("2.4 Requerimientos de seguridad", 2)
NS = {"NFR-SEG-1": ("TLS en todas las comunicaciones", "8.24 Criptografía"), "NFR-SEG-2": ("Contraseñas con bcrypt", "8.5 Autenticación segura"), "NFR-SEG-3": ("Cifrado de datos sensibles en reposo", "8.24 Criptografía"), "NFR-SEG-4": ("Control de acceso por rol en el backend", "5.15 y 8.3 Control de acceso"), "NFR-SEG-5": ("Protección CSRF, XSS, SQLi y validación", "8.26 y 8.28 Codificación segura"), "NFR-SEG-6": ("Gestión segura de registros", "8.15 Registro de eventos"), "NFR-SEG-7": ("Respaldo y recuperación", "8.13 Copias de seguridad"), "NFR-SEG-8": ("Protección de datos personales", "5.34 Privacidad"), "NFR-SEG-9": ("Sesión mediante JWT", "8.5 Autenticación segura")}
assert set(NF) | set(NN) | set(NS) == set(datos.REQ), set(datos.REQ) ^ (set(NF) | set(NN) | set(NS))
tabla("Requerimientos de seguridad y control relacionado de ISO/IEC 27001:2022, Anexo A", ("ID", "Requerimiento", "Control", "Casos CP", "Estado"), [(r, *n, ids(r), est(r)) for r, n in NS.items()], (2.2, 4.4, 4, 3.7, 2))
H("2.5 Requerimientos normativos", 2)
P("La tabla separa la obligación vigente de la futura. La Ley 21.719, que reforma la protección de datos personales, debía comenzar a regir el 1 de diciembre de 2026, pero la Ley 21.855, publicada el 23 de noviembre de 2026, trasladó esa fecha al 15 de octubre de 2027. Hoy se aplica el texto vigente de la Ley 19.628; la nueva ley se usa como criterio de diseño porque el sistema operará bajo ella.")
tabla("Marco normativo aplicable y resultado observado", ("Norma", "Obligación relevante", "Resultado observado", "Estado"), [
    ("Ley 19.628, arts. 4 y 10", "Autorización legal o consentimiento para tratar datos sensibles", "El registro no solicita consentimiento (CP-28)", "No cumple"),
    ("Ley 19.628, art. 9", "Datos exactos y veraces", "El autorregistro guarda fecha 01-01-2000 y sexo M sin preguntar (CP-33)", "No cumple"),
    ("Ley 19.628, art. 11", "Debida diligencia en el cuidado de los datos", "Contraseñas y datos clínicos en texto claro (CP-05, CP-54)", "No cumple"),
    ("Ley 20.584, arts. 12 y 13", "Ficha reservada y conservada al menos 15 años", "Un tercero accede con el RUT (CP-34) y el borrado es físico (CP-44)", "No cumple"),
    ("Ley 21.719 (desde 15-10-2027)", "Privacidad desde el diseño, seguridad y derechos del titular", "El diseño actual no la cumpliría; hay plazo para corregir", "Parcial"),
    ("Ley 21.663, Marco de Ciberseguridad", "Gestión y reporte de incidentes, si el prestador queda sujeto a ella", "Sin procedimiento; se incluye en la propuesta de mejora", "Parcial"),
    ("Ley 21.459, delitos informáticos", "Sanciona el acceso ilícito y el ataque a la integridad de los datos", "Aplica a quien prueba: se trabajó solo en un entorno propio y autorizado", "Cumple"),
    ("Ley 20.422", "Accesibilidad e igualdad de oportunidades", "Incumplimientos WCAG en las 8 páginas evaluadas (CP-71)", "No cumple")], (3.4, 4.5, 5.6, 1.9))
H("2.6 Observaciones a la ERS", 2)
P("La revisión estática de la especificación encontró inconsistencias que se deben resolver con negocio. Para ejecutar se adoptó la interpretación indicada.")
tabla("Inconsistencias de la ERS 2.0 e interpretación adoptada", ("Inconsistencia", "Interpretación usada"), [
    ("RF-4.3 pide un documento por registro; la sección 2.2 pide múltiples archivos", "Múltiples archivos, por ser la descripción del cambio de alcance"), ("RF-5.1 menciona clientes y contratos, ajenos al dominio", "Pacientes, exámenes, documentos y usuarios"), ("El glosario define Atlas y el rol Editor", "Restos de otro proyecto; sin casos asociados"),
    ("«Cada usuario debe pertenecer a una o más empresas»", "Sin efecto en el alcance actual"), ("NFR-PERF no define «carga normal»", "20 usuarios con una pausa de 1 s entre ciclos"), ("NFR-USAB no fija el puntaje mínimo", "Se propone SUS de 68 o más")], (8, 7))

# ------------------------------------------------------------------ 3
cub = [r for r in datos.REQ if COB[r]]; nej = [r for r in datos.REQ if not COB[r]]; assert sorted(nej) == ["NFR-DIS-1", "NFR-SEG-7"]
H("3. Ajustes del plan de pruebas")
H("3.1 Qué cambió respecto del plan del semestre", 2)
tabla("Ajustes al plan y su motivo", ("Aspecto", "Plan anterior", "Plan ajustado", "Motivo"), [
    ("Base de prueba", "Requerimientos derivados del caso", f"ERS 2.0 con {len(datos.REQ)} requerimientos trazados", "Cambió el alcance"),
    ("Casos", "28", f"{len(T)}: 28 de regresión y {len(NUE)} nuevos", "Funciones nuevas y roles"),
    ("Control de acceso", "Pruebas puntuales", "Matriz de 20 operaciones por 4 perfiles", "El cambio promete acceso robusto por rol"),
    ("Interfaz", "Sin automatización", "Recorridos E2E con Playwright", "Detectar regresiones visibles"),
    ("Compatibilidad", "Sin ejecución", "4 navegadores o motores y 2 dispositivos emulados", "NFR-COMPAT"),
    ("Rendimiento", "Medición simple con límite de 3 s", "Carga, volumen y estrés; límite de 300 ms", "La ERS fija un umbral más estricto"),
    ("Análisis", "Escáner propio, ESLint y npm audit", "Además Semgrep, Gitleaks, Trivy, SBOM y ZAP", "Cadena de suministro y DAST")], (2.4, 3.5, 5, 3.6))
H("3.2 Estrategia", 2)
P("Se adoptó una estrategia basada en riesgo y en cambios. Primero se ejecuta la regresión completa, porque la empresa declaró correcciones. Después se prueba con mayor profundidad lo que combina alta probabilidad de falla y alto impacto: autorización, identidad del paciente e integridad de la ficha. El mismo control se verifica desde varios ángulos: el código, la API, la interfaz y la base de datos.")
tabla("Riesgos del producto y respuesta del plan", ("Riesgo", "Prob.", "Impacto", "Respuesta"), [
    ("Un usuario actúa con permisos que no le corresponden", "Alta", "Alto", "Matriz de roles y casos de abuso"), ("Una persona accede a la ficha de otra", "Alta", "Alto", "CP-11, CP-18 y CP-34"), ("Un cambio rompe una función que operaba", "Alta", "Medio", "Regresión completa y E2E"),
    ("Pérdida o alteración de antecedentes clínicos", "Media", "Alto", "Verificación directa en BD"), ("El sistema se degrada con datos reales", "Media", "Medio", "Prueba de volumen"), ("Adultos mayores no logran usarlo", "Media", "Medio", "axe, teclado, móvil y protocolo SUS")], (6.5, 1.5, 1.7, 5.3))
H("3.3 Niveles, tipos y técnicas", 2)
tabla("Tipos de prueba y su propósito", ("Tipo", "Qué evalúa", "Técnica", "Herramienta"), [
    ("Estática", "Código, dependencias, secretos e imágenes", "Reglas y bases de vulnerabilidades", "Semgrep, ESLint, npm audit, Gitleaks, Trivy"), ("Funcional", "Requerimientos RF y RB", "Partición, valores límite, casos de uso", "Playwright y Node"), ("Regresión", "Lo que ya funcionaba", "Basada en cambios", "Suite de 28 casos"),
    ("Seguridad", "NFR-SEG", "Tabla de decisión, abuso, predicción de errores", "Playwright, ZAP"), ("Rendimiento", "NFR-PERF", "Carga, volumen y estrés", "k6, Lighthouse"), ("Usabilidad", "NFR-USAB", "Automática y por teclado", "axe-core"), ("Compatibilidad", "NFR-COMPAT", "Mismo flujo en cada navegador", "Playwright"), ("Normativa", "NFR-SEG-8 y leyes", "Lista de verificación y consulta a BD", "Revisión y SQL")], (2.9, 3.9, 4.2, 4.1))
P("La seguridad se abordó con varios enfoques, porque cada uno detecta un tipo distinto de vulnerabilidad.")
tabla("Enfoques de prueba de seguridad y su función", ("Enfoque", "Función", "Herramienta", "Ejemplo en Cuidarte+"), [
    ("SAST", "Revisa el código sin ejecutarlo", "Semgrep", "Comparación de contraseñas en texto plano"),
    ("SCA", "Busca vulnerabilidades conocidas en componentes", "npm audit, Trivy", "Node 18 sin soporte en la imagen de la API"),
    ("Secretos", "Detecta claves guardadas en el repositorio", "Gitleaks", "3 secretos en archivos .env y README"),
    ("DAST", "Ataca la aplicación en ejecución, sin ver el código", "OWASP ZAP", "CORS abierto y cabeceras ausentes"),
    ("Autorización", "Contrasta cada rol con los permisos de la ERS", "Playwright", "Un médico se asigna el rol administrador"),
    ("Casos de abuso", "Usa una función legítima con fines indebidos", "Playwright", "Tomar una ficha ajena con el RUT")], (2.4, 5, 3, 5))
H("3.4 Criterios", 2)
L("**Entrada:** contenedores en estado saludable, datos semilla cargados y requerimiento trazado.", "**Aprobación de un caso:** el resultado medido coincide con el esperado de la ERS. Un caso que no alcanza a medir se informa como bloqueado, no como fallido.", "**Aceptación de la versión:** 0 defectos críticos o altos abiertos, al menos 95 % de aprobación total, p95 menor que 300 ms y errores menores que 1 %.", "**Suspensión:** API o base de datos no disponible, o más de 20 % de casos bloqueados.", "**Reanudación:** entorno restaurado desde los datos semilla y regresión repetida.")
P("La severidad combina impacto clínico, legal y operativo. El puntaje CVSS 3.1 se informa como dato complementario en los defectos de seguridad: no considera que una falla afecte datos de salud ni la facilidad con que se combina con otras.")
tabla("Escala de severidad", ("Severidad", "Significado", "Plazo de corrección"), [("Crítica", "Expone o altera datos clínicos o permite tomar el control", "3 a 7 días; bloquea la liberación"), ("Alta", "Incumple una función esencial, un control o una obligación legal", "7 a 30 días; bloquea la liberación"), ("Media", "Degrada la calidad y existe alternativa", "30 días"), ("Baja", "Efecto menor", "30 a 60 días")], (2, 8, 5))
H("3.5 Recursos y herramientas", 2)
tabla("Herramientas utilizadas y versión", ("Herramienta", "Versión", "Uso"), [("Docker / Compose", "29.10.1 / 5.8.1", "Entorno aislado y reproducible"), ("Playwright", "1.66.0", "API, E2E y compatibilidad"), ("axe-core para Playwright", "4.14.1", "Accesibilidad WCAG"), ("Lighthouse", "13.8.0", "Carga de página en móvil"), ("k6", "2.4.0", "Carga, volumen y estrés"), ("Semgrep", "1.188.0", "SAST: 118 reglas públicas y 6 propias"), ("Gitleaks", "8.30.1", "Secretos"), ("Trivy", "0.77.0", "Imágenes y SBOM CycloneDX"), ("OWASP ZAP", "2.17.0", "DAST"), ("Node.js", "24.15.0", "Ejecución de suites y npm audit")], (4.2, 3.2, 7.5))
P("**Recursos humanos:** una persona a cargo del diseño, la ejecución y el informe. **Infraestructura:** un equipo Windows 11 con 16 CPU lógicas y 15,5 GB de memoria. **Datos:** 20 pacientes ficticios, 3 usuarios semilla y registros con prefijo «qa_» que la suite crea y elimina. No se usaron datos de personas reales.")
H("3.6 Cronograma", 2)
tabla("Cronograma ejecutado y propuesto", ("Ciclo", "Fecha", "Actividad", "Salida"), [
    ("0. Línea base", "02-11-2026", "Ejecución de los 28 casos originales", "11 aprobados, 17 fallidos"), ("1. Análisis", "13-12-2026", "Revisión de ERS, comparación de código y ajuste", "Plan ajustado"), ("2. Regresión", "13-12-2026", "28 casos sobre la versión nueva", f"{ok(REG)} aprobados, {28 - ok(REG)} fallidos"), ("3. Casos nuevos", "13-12-2026", "API, E2E, accesibilidad y navegadores", f"{ok(NUE)} aprobados, {len(NUE) - ok(NUE)} fallidos"),
    ("4. Especializadas", "13-12-2026", "SAST, SCA, k6, Lighthouse y ZAP", "Reportes por herramienta"), ("5. Confirmación", "13-12-2026", "Repetición con base de datos limpia", "Resultados de este informe"), ("6. Cierre de críticos", "Hasta 21-12-2026 (propuesto)", "Corrección y reprueba de D-01 a D-06", "0 críticos abiertos"), ("7. Cierre de altos", "Hasta 15-01-2027 (propuesto)", "Corrección, regresión y usabilidad", "Decisión de liberación")], (3, 3.2, 5.4, 3.8))
H("3.7 Evaluación de consistencia y cobertura", 2)
P(f"Se contrastó cada requerimiento con los casos. El plan cubre {len(cub)} de {len(datos.REQ)} requerimientos ({pct(len(cub), len(datos.REQ))}). Quedaron sin ejecutar NFR-SEG-7, porque no existe una política de respaldo que probar, y NFR-DIS-1, porque necesita al menos un mes de operación monitoreada.")
L("**Consistencia:** cada caso tiene identificador, requerimiento, entrada y resultado esperado. Los identificadores CP-01 a CP-28 se conservaron para comparar iteraciones.", "**Redundancia aceptada:** CP-47 y CP-64 detectan el mismo defecto por API y por interfaz. Se mantienen porque uno ubica la causa y el otro muestra el efecto en el paciente.", "**Corrección del propio plan:** dos verificaciones iniciales entregaban un resultado engañoso: una edición de rol sin los campos que envía la interfaz y una medición de letra sobre elementos ocultos. Se corrigieron y se repitió la suite antes de informar.", "**Brechas:** no hay pruebas unitarias en el proyecto, no se probó Safari en un equipo Apple ni se evaluó usabilidad con personas.")

# ------------------------------------------------------------------ 4
H("4. Diseño de casos de prueba")
H("4.1 Criterios de diseño", 2)
P(f"Se diseñaron {len(NUE)} casos nuevos. Cada uno declara el requerimiento, la técnica, la entrada, la salida esperada según la ERS y el resultado obtenido. Las tablas se generaron desde los archivos de resultados de las herramientas, por lo que el texto obtenido corresponde a la medición. Los 28 casos de regresión se presentan en la sección 5.")
cod = [re.search(r": (\d+)", x).group(1) for x in C["CP-31"]["obtenido"].split(" · ")]
tabla("Ejemplo de derivación con valores límite: política de contraseñas (CP-31)", ("Clase", "Valor de prueba", "Esperado", "Obtenido"), [(a, b, "Aceptar" if a == "Válida" else "Rechazar", "Rechazada" if o == "400" else "Aceptada") for (a, b), o in zip((("Bajo el mínimo actual del sistema", "5 caracteres"), ("En el mínimo actual del sistema", "6 caracteres"), ("Bajo el mínimo de la ERS", "11 caracteres"), ("Largo correcto, sin símbolo", "12 caracteres"), ("Válida", "12 caracteres con todos los tipos")), cod)], (5, 5, 2.5, 2.5))
fila = lambda c: (c["id"], f"**{c['nombre']}** ({c['req']}). {c['tecnica']}", c["entrada"], c["esperado"], c["obtenido"], c["estado"])
CAB, AN = ("ID", "Caso, requerimiento y técnica", "Entrada", "Salida esperada", "Resultado obtenido", "Estado"), (1.25, 3.6, 2.8, 2.9, 3.7, 2.15)
SEGU = [c for c in NUE if c["tipo"].startswith(("Seguridad", "Normativ"))]; OTR = [c for c in NUE if c["tipo"].startswith(("Usabilidad", "Compatib", "Rendimiento", "Mantenib", "Portab", "Accesib"))]; FUN = [c for c in NUE if c not in SEGU and c not in OTR]
H("4.2 Casos funcionales", 2); tabla(f"Casos funcionales nuevos ({len(FUN)})", CAB, [fila(c) for c in FUN], AN, 8)
H("4.3 Casos de seguridad y normativos", 2); tabla(f"Casos de seguridad y normativos nuevos ({len(SEGU)})", CAB, [fila(c) for c in SEGU], AN, 8)
H("4.4 Casos de usabilidad, rendimiento y compatibilidad", 2); tabla(f"Casos no funcionales nuevos ({len(OTR)})", CAB, [fila(c) for c in OTR], AN, 8)

# ------------------------------------------------------------------ 5
H("5. Ejecución de pruebas")
H("5.1 Entorno y procedimiento", 2)
P("La aplicación se levantó con docker compose en un equipo local, con la interfaz en el puerto 3334, la API en el 4445 y PostgreSQL en el 15443. No se modificó el código entregado. El procedimiento fue: comprobar el estado de los contenedores, ejecutar la regresión, ejecutar los casos nuevos, realizar las pruebas especializadas, restaurar la base de datos y repetir las suites.")
P("Cada caso registra fecha, duración, resultado y evidencia en formato JSON. Los tokens y contraseñas se ocultan al guardar. Las pruebas destructivas usaron usuarios y roles creados para ese fin, y ZAP se ejecutó después de las suites porque puede alterar datos.")
figura("evidencias/rep-playwright.png", "Reporte de Playwright con los casos de API, interfaz y accesibilidad", 14.5, recorte=(0, 0, 1, .8))
H("5.2 Regresión de los 28 casos del plan anterior", 2)
camb = lambda c: "Corregido" if ANT[c["id"]] == "FALLIDO" and c["estado"] == "APROBADO" else "Persiste" if c["estado"] == "FALLIDO" else "Igual"
P(f"La aprobación subió de 11 a {ok(REG)} casos. Ningún caso que antes aprobaba falla ahora, pero eso no descarta regresiones: las dos que se detectaron corresponden a funciones que el plan anterior no cubría.")
tabla("Comparación entre iteraciones", ("ID", "Caso", "02-11", "13-12", "Cambio", "Resultado actual"), [(c["id"], c["nombre"], ANT[c["id"]], c["estado"], camb(c), c["obtenido"]) for c in REG], (1.25, 3.8, 2.1, 2.1, 1.9, 5), 8)
H("5.3 Matriz de control de acceso por rol", 2)
P(f"Se probaron {NRB} combinaciones de operación y perfil. Cumplen {NRB - desv} y {desv} se desvían de la ERS. Las lecturas de fichas, exámenes y documentos están bien protegidas. El problema se concentra en la gestión de usuarios, los roles y la auditoría, y en dos permisos que se niegan al médico pese a que RF-3.3 los exige.")
figura("informe/fig/rbac.png", "Código HTTP por operación y perfil; en rojo, las desviaciones", 12.5, 11.5)
P("Las operaciones sobre identificadores inexistentes permiten comprobar la barrera sin destruir datos: un 404 a un usuario anónimo significa que la solicitud superó la autorización y llegó a la base de datos. El 500 de los usuarios autenticados al crear un rol revela otro defecto, porque el rol se crea y luego falla el registro de auditoría.")
H("5.4 Análisis estático, dependencias e imágenes", 2)
sg, sp, gl, es, sa = J("semgrep.json"), J("semgrep-propias.json"), J("gitleaks.json"), J("eslint.json"), J("sast-resultados.json")
nb, nf = (J(f"npm-audit-{x}.json")["metadata"]["vulnerabilities"] for x in ("backend", "frontend"))
tv = {i: [v["Severity"] for r in J(f"trivy-{i}.json")["Results"] for v in r.get("Vulnerabilities") or []] for i in ("backend", "frontend")}
cnt = lambda e: sum(m["severity"] == e for f in es for m in f["messages"])
tabla("Resultados del análisis estático", ("Herramienta", "Resultado", "Interpretación"), [
    ("Semgrep, reglas públicas", f"{len(sg['results'])} hallazgo", "Contenedor de la API sin usuario propio. Las reglas genéricas no detectan fallas de autorización del negocio"),
    ("Semgrep, reglas propias", f"{len(sp['results'])} hallazgos", "35 respuestas exponen el error interno, 7 usan un secreto JWT de respaldo, 1 compara contraseñas en texto plano y 1 abre CORS"),
    ("Escáner del proyecto", "32 endpoints revisados, 6 sin control efectivo", "La iteración anterior encontró 7; complejidad ciclomática máxima de 22"),
    ("ESLint", f"{cnt(2)} errores y {cnt(1)} advertencias", "Variables sin uso y dependencias de efectos; sin impacto de seguridad directo"),
    ("Gitleaks", f"{len(gl)} secretos", "En dos archivos .env y en el README"),
    ("npm audit, backend", f"{nb['total']} paquetes: {nb['critical']} crítico, {nb['high']} altos, {nb['moderate']} moderados", "Se corrigen actualizando dependencias"),
    ("npm audit, frontend", f"{nf['total']} paquetes: {nf['critical']} crítico, {nf['high']} altos, {nf['moderate']} moderados, {nf['low']} bajo", "Incluye dependencias de desarrollo que no llegan al navegador"),
    ("Trivy, imagen API", f"{len(tv['backend'])} vulnerabilidades: {tv['backend'].count('CRITICAL')} críticas y {tv['backend'].count('HIGH')} altas", "Node 18 sin soporte desde el 30-04-2025 y Alpine 3.21 fuera de mantenimiento"),
    ("Trivy, imagen web", f"{len(tv['frontend'])} vulnerabilidades: {tv['frontend'].count('HIGH')} altas", "Se corrige reconstruyendo con la base actual")], (3.5, 4.7, 7))
P("El contraste entre las dos corridas de Semgrep es un resultado útil: las reglas públicas casi no encuentran problemas y, sin embargo, el sistema tiene seis defectos críticos. Los controles automáticos genéricos no reemplazan las pruebas de roles basadas en la ERS. También se debe distinguir vulnerabilidad de riesgo: no toda dependencia vulnerable es alcanzable desde la aplicación, por lo que cada una se debe evaluar antes de priorizarla.")
H("5.5 Rendimiento", 2)
tabla("Resultados de carga con k6", ("Perfil", "Peticiones", "Peticiones/s", "p95", "p99", "Errores"), [(n_, num(k[x]["peticiones"]), num(k[x]["rps"], 1), p95(x), num(k[x]["total"]["p(99)"]) + " ms", num(k[x]["error_pct"], 2) + " %") for x, n_ in (("normal", "Nominal, 20 usuarios"), ("usuarios200", "ERS, 200 usuarios"), ("volumen", "Volumen, 20 usuarios y 5.020 fichas"), ("estres", "Estrés, hasta 800 usuarios"))], (5.5, 2.2, 2.2, 2, 2, 2))
figura("informe/fig/carga.png", "Percentil 95 por perfil de carga frente al límite de la ERS", 14)
P(f"Con los datos semilla el sistema cumple el umbral, incluso con 200 usuarios. Con 5.020 fichas el p95 sube a {p95('volumen')} aunque solo haya 20 usuarios. El listado de pacientes devuelve toda la tabla en cada consulta, sin paginación, y la API, que ejecuta JavaScript en un solo hilo, retrasa también operaciones livianas como la búsqueda por RUT. La prueba de estrés es informativa: no hubo errores y se alcanzaron {num(k['estres']['rps'])} peticiones por segundo. El generador de carga corrió en el mismo equipo que la aplicación, por lo que las cifras no equivalen a las de un servidor productivo.")
P(f"En móvil, la página principal tardó {num(HM['lcp'] / 1000, 1)} s en mostrar su contenido principal, frente al límite de 2 s. El factor más visible es un único archivo JavaScript de 1,46 MB (511 KB comprimido) que se descarga completo antes de mostrar la primera pantalla.")
H("5.6 Análisis dinámico con OWASP ZAP", 2)
z = {i: [a for s_ in J(f"zap/{i}.json")["site"] for a in s_["alerts"]] for i in ("web", "api")}; nz = lambda i, r: sum(a["riskdesc"].startswith(r) for a in z[i]); assert nz("web", "High") == nz("api", "High") == 0
P(f"El análisis pasivo de la interfaz entregó {nz('web', 'Medium')} alertas medias y {nz('web', 'Low')} bajas: falta la política de seguridad de contenido, la protección contra clickjacking y la verificación de integridad de recursos. El análisis activo de la API, autenticado como administrador y guiado por OpenAPI, entregó {nz('api', 'Medium')} alerta media (CORS abierto) y {nz('api', 'Low')} bajas. No hubo alertas altas.")
P("Este resultado no prueba que la API sea segura. El 95 % de las respuestas fueron códigos 4xx, porque ZAP usa identificadores genéricos, y la herramienta no conoce las reglas de cada rol. Los defectos críticos se encontraron con los casos de abuso, no con el escáner.")
figura("evidencias/rep-zap-api.png", "Resumen del reporte de OWASP ZAP sobre la API", 13.5, recorte=(0, 0, 1, .62))
H("5.7 Pruebas no ejecutadas", 2)
tabla("Pruebas pendientes y condición para realizarlas", ("Prueba", "Motivo", "Condición"), [
    ("Usabilidad con adultos mayores", "No hubo participantes", "Protocolo del anexo G con consentimiento"), ("Disponibilidad de 99,5 % (NFR-DIS-1)", "Requiere un mes de medición", "Ambiente productivo con monitoreo"), ("Respaldo y recuperación (NFR-SEG-7)", "No existe política ni procedimiento", "Implementar el plan de la sección 7.4"), ("Safari en equipo Apple", "Se usó el motor WebKit en Windows", "Equipo macOS o servicio en la nube"),
    ("Dos últimas versiones de cada navegador", "Se probó una sola versión de cada uno", "Ampliar la matriz en el pipeline"), ("CSRF", "El token viaja en cabecera, no en cookie", "Probar si se migra a cookies")], (5.5, 4.7, 5))

# ------------------------------------------------------------------ 6
H("6. Resultados, evidencias y capturas")
H("6.1 Resultado global", 2)
figura("informe/fig/resultados.png", "Casos aprobados y fallidos por iteración", 15)
tp = {}
for c in T: g = re.split(r"[ /,]", c["tipo"])[0]; tp.setdefault({"Normativo": "Normativa", "Portabilidad": "Mantenibilidad"}.get(g, g), []).append(c)
tabla("Resultado por tipo de prueba", ("Tipo", "Casos", "Aprobados", "Fallidos", "Aprobación"), [(g, len(v), ok(v), len(v) - ok(v), pct(ok(v), len(v))) for g, v in sorted(tp.items(), key=lambda x: -len(x[1]))] + [("**Total**", len(T), ok(T), len(T) - ok(T), pct(ok(T), len(T)))], (5, 2.5, 2.5, 2.5, 2.5))
P("Las funciones cotidianas operan: los tres perfiles ingresan, el médico busca pacientes y registra exámenes con varios documentos, y el paciente revisa y descarga sus resultados. Las fallas se concentran en lo que no se ve en un uso normal: permisos, sesión, registro de actividad, conservación de datos y comportamiento en los límites.")
H("6.2 Registro de defectos", 2)
P("Cada defecto agrupa los casos que lo evidencian. Para efectos de auditoría, los críticos y altos se tratan como no conformidades mayores, los medios como no conformidades menores y los bajos como observaciones.")
tabla(f"Defectos detectados ({len(D)})", ("ID", "Sev.", "Defecto", "Casos", "CVSS", "Referencia"), [(x["id"], x["sev"], x["titulo"], ", ".join(a[3:] for a in x["casos"]), num(x["cvss"], 1) if x["cvss"] else "—", x["ref"]) for x in D], (1.2, 1.5, 5.6, 2, 1.2, 4.3))
H("6.3 Defectos críticos", 2)
P("**D-01 a D-03. El control de acceso por rol se puede eludir.** La eliminación de usuarios y toda la gestión de roles responden sin pedir identificación. Además, un paciente recién registrado puede crear una cuenta de administrador y un médico puede cambiar su propio rol. Como el registro es público, cualquier visitante puede obtener el control total. La protección existe en la interfaz, pero no en la API, que es donde la ERS la exige.")
ev = lambda i, a, b, n: [re.sub(r" \(\d+ ms\)", "", e)[:n] for e in C[i]["ev"][a:b]]
P("Respuestas registradas sin autenticación (CP-07 y CP-08) y con una cuenta de paciente (CP-09):")
codigo("\n".join(ev("CP-07", 0, 1, 85) + ev("CP-08", 0, 2, 85) + ev("CP-09", 1, 2, 85)))
P("**D-04. Basta conocer un RUT para quedarse con la ficha de otra persona.** Si el paciente fue ingresado por un médico y todavía no tiene cuenta, quien se registre con su RUT queda vinculado a la ficha. En la prueba, un tercero se registró y leyó las alergias y enfermedades crónicas de un paciente ficticio creado para el caso. El RUT no es secreto en Chile, por lo que no sirve como prueba de identidad.")
P("**D-05. La pantalla de acceso publica las credenciales del administrador.** El diálogo «Guía Inicial» muestra usuario y contraseña de los tres perfiles. El propio texto advierte que el software tiene errores intencionales con fines académicos; se informa porque llevarlo a producción anularía el resto de los controles.")
figura("evidencias/ui-login-credenciales.png", "Credenciales por defecto visibles sin iniciar sesión (CP-69)", 13.5)
P("**D-06. Las contraseñas se guardan en texto plano.** La consulta a la base de datos mostró que ninguna contraseña tiene hash. Quien acceda a un respaldo puede ingresar como cualquier usuario. Su puntaje CVSS es menor porque exige acceso previo a la base; se clasifica como crítica porque afecta a todas las cuentas y contradice un requisito expreso.")
H("6.4 Regresiones y defectos altos", 2)
P("**D-08. El paciente no puede abrir el detalle de su examen.** La versión agregó un conteo de documentos con GROUP BY y el filtro por paciente quedó después de esa cláusula. PostgreSQL rechaza la consulta y la interfaz muestra un error. Médico y administrador no lo notan porque no usan ese filtro, lo que explica que pasara inadvertido.")
figura("evidencias/ui-paciente-detalle-error.png", "Error al abrir el detalle como paciente (CP-64)", 14, recorte=(0, 0, 1, .62))
P("**D-09. Solo se aceptan archivos PDF.** La ERS pide PDF, DOC, PPT, JPG y PNG. La versión anterior aceptaba JPG y PNG, según la comparación del código. Hoy los formatos restantes producen un error 500.")
P("**D-15 y D-16. Eliminar no funciona como se espera.** Cuando el administrador elimina un usuario recibe un error 500, aunque el usuario sí se borra y no queda registro. El médico no puede eliminar exámenes pese a RF-3.3. Cuando lo hace el administrador, el examen y sus documentos desaparecen de la base de datos, en contra de la eliminación lógica pedida y de la conservación de 15 años de la ficha clínica.")
P(f"**D-20. La fecha de nacimiento aparece con un día menos.** En el caso CP-80 se obtuvo: {C['CP-80']['obtenido']}. La API envía la fecha con hora UTC y el navegador la convierte a la hora de Chile. En salud la fecha de nacimiento se usa para confirmar la identidad, de modo que el error es relevante aunque parezca visual. Se descubrió al revisar una captura, lo que muestra el valor de la exploración manual junto a la automatización.")
P("**D-14. La auditoría no es confiable.** No se registran las consultas de fichas ni las descargas, y cualquier usuario autenticado puede insertar eventos falsos. Así no es posible demostrar quién accedió a un antecedente.")
figura("evidencias/ui-auditoria.png", "Auditoría: registra ingresos y altas, no lecturas ni descargas", 14)
H("6.5 Usabilidad y compatibilidad", 2)
P(f"El recorrido principal funcionó en Chrome, Firefox, WebKit y Edge, y en un teléfono y una tableta emulados. También se completó solo con teclado. El análisis con axe-core entregó {C['CP-71']['obtenido']}. El caso más visible es el botón «Crear cuenta», con un contraste de 1,14:1 cuando el mínimo es 4,5:1. En un teléfono, el formulario de acceso queda comprimido y el campo de usuario mide 124 px.")
par(("evidencias/ui-registro.png", (0, .1, .5, .9)), ("evidencias/resp-360-login.png", (0, 0, 1, 1)), "Izquierda: registro con contraste insuficiente en el botón. Derecha: acceso en un teléfono de 360 px")
H("6.6 Funciones nuevas que operan correctamente", 2)
P("La carga múltiple de documentos y el flujo que parte por el paciente cumplen lo solicitado. También resistieron las pruebas de inyección SQL y de XSS almacenado, y los tokens manipulados fueron rechazados.")
figura("evidencias/ui-examen-listado.png", "Examen registrado por el médico con tres documentos (CP-62)", 14, recorte=(0, 0, 1, .63))
figura("evidencias/ui-mis-resultados.png", "Resultados y descarga desde la sesión del paciente (CP-63)", 14, recorte=(0, 0, 1, .8))
H("6.7 Ética en la comunicación de resultados", 2)
P("Las pruebas se limitaron al entorno local y usaron datos ficticios. El informe muestra también lo que funciona, declara lo que no se ejecutó, separa hecho de interpretación y omite secretos. Los defectos se describen por su efecto y causa, sin atribuirlos a personas. En un caso real, los hallazgos críticos se comunicarían de inmediato y por un canal reservado, y las evidencias se conservarían con acceso restringido.")

# ------------------------------------------------------------------ 7
H("7. Propuesta de mejora")
H("7.1 Plan correctivo", 2)
P("Los plazos se cuentan desde el 14 de diciembre de 2026. Un defecto se cierra solo cuando aprueban sus casos y la regresión completa.")
RESP = {"D-12": "DevOps", "D-18": "DevOps", "D-05": "Frontend", "D-23": "Frontend", "D-24": "Frontend", "D-26": "Frontend", "D-17": "Backend y legal"}
tabla("Acciones por defecto", ("ID", "Sev.", "Acción", "Responsable", "Plazo", "Cierre (CP)"), [(x["id"], x["sev"], x["fix"], RESP.get(x["id"], "Backend"), f"{x['dias']} días", ", ".join(a[3:] for a in x["casos"])) for x in D], (1.2, 1.5, 7, 2.3, 1.6, 2))
H("7.2 Mejoras de calidad y seguridad", 2)
L("**Un solo control de acceso.** Hoy cada archivo de rutas repite su propia verificación y por eso hay omisiones. Se propone un middleware que deniegue por defecto y exija declarar el rol en cada ruta.", "**Corrección en la causa.** El detalle del examen se repara moviendo el filtro al WHERE; no basta con ocultar el mensaje.", "**Transacciones.** La operación y su registro de auditoría deben confirmarse juntos.", "**Paginación en servidor** para pacientes, exámenes y auditoría.", "**Pruebas unitarias** de permisos, RUT y contraseñas, con al menos 80 % de cobertura en esos módulos.")
P("El siguiente fragmento resume la corrección de D-01 a D-03. Es una propuesta: no se aplicó ni se probó sobre el código entregado.")
codigo('''const exigirRol = (...roles) => async (req, res, next) => {
  try {
    const usuario = getUserFromAuthHeader(req);
    if (!usuario) return res.status(401).json({ error: "No autorizado" });
    const { rows } = await pool.query(
      `SELECT r.nombre FROM usuario_roles ur JOIN roles r ON r.id = ur.rol_id
       WHERE ur.usuario_id = $1`, [usuario.usuarioId]);
    if (!rows.some((r) => roles.includes(r.nombre)))
      return res.status(403).json({ error: "Acceso denegado" });
    next();
  } catch (err) { next(err); }
};
app.use("/roles", exigirRol("admin"), rolesRoutes);
router.delete("/:id", exigirRol("admin"), eliminarUsuario);''')
H("7.3 Automatización y controles en CI/CD", 2)
P("El diagrama integra los controles usados en esta iteración a un flujo continuo. Cada etapa tiene una puerta con un criterio objetivo: si no se cumple, el cambio no avanza.")
figura("informe/fig/pipeline.png", "Pipeline propuesto con controles de seguridad automatizados")
P("La definición para GitHub Actions está en QA/ci/github-actions-qa.yml. Sus herramientas se ejecutaron localmente, pero el flujo completo no se ha ejecutado en GitHub. Con el código actual las puertas rechazarían el cambio: hay tres secretos, ocho hallazgos SAST de nivel ERROR y defectos críticos abiertos. Los 47 casos de la suite principal de Playwright tardan cerca de un minuto y medio, lo que permite ejecutarlos en cada cambio.")
H("7.4 Plan de mantenimiento y su evaluación", 2)
P("El proyecto no incluye un plan de mantenimiento. Se propone el siguiente, que cubre los cuatro tipos de mantenimiento y los requerimientos NFR-DIS y NFR-SEG-7.")
tabla("Plan de mantenimiento propuesto", ("Tipo", "Actividad", "Frecuencia", "Indicador"), [
    ("Correctivo", "Resolver defectos según severidad y repetir la regresión", "Al detectarse", "Críticos en operación: 72 h o menos"), ("Preventivo", "Actualizar dependencias e imágenes; renovar certificados y claves", "Mensual", "0 críticas con parche disponible"), ("Preventivo", "Respaldo completo diario e incremental cada hora, cifrado y fuera del servidor", "Diaria y horaria", "RPO de 1 h o menos"),
    ("Preventivo", "Ensayo de restauración en ambiente aislado", "Trimestral", "RTO de 4 h o menos"), ("Adaptativo", "Revisar cambios legales y versiones de navegador", "Trimestral", "Ley 21.719 cubierta antes del 15-10-2027"), ("Perfectivo", "Revisar rendimiento, accesibilidad y satisfacción", "Semestral", "p95 < 300 ms; SUS de 68 o más")], (2.2, 7, 2.5, 4))
P("**Evaluación.** Se comparó la situación actual con lo que el plan necesita para funcionar. El resultado indica qué debe resolverse antes de operar.")
tabla("Evaluación de preparación para el mantenimiento", ("Criterio", "Evidencia actual", "Brecha"), [("Plataforma vigente", "Node 18 sin soporte", "Alta"), ("Respaldo y recuperación", "Sin política ni automatización en el repositorio", "Alta"), ("Monitoreo y alertas", "No se encontró configuración; los errores van a la consola", "Alta"), ("Migraciones de datos", "Un volcado inicial, sin migraciones versionadas", "Alta"), ("Documentación técnica", "OpenAPI cubre 26 de 32 endpoints", "Media"), ("Modularidad", "Verificación de permisos repetida por módulo; complejidad máxima 22", "Media"), ("Pruebas de regresión", f"Suite de {len(T)} casos repetible", "Baja")], (4.2, 8, 2.2))
P("Las actualizaciones se harían en una ventana semanal anunciada, con respaldo previo, migración versionada, prueba en un ambiente previo y un procedimiento de reversión ensayado. Un objetivo mensual de 99,5 % permite cerca de 3,6 horas de indisponibilidad, presupuesto que debe incluir estas ventanas.")
H("7.5 Mejoras de cumplimiento legal", 2)
L("Solicitar consentimiento específico, con casilla sin marcar, y guardar fecha y versión del texto aceptado.", "Reescribir la política de privacidad con responsable, finalidad, base legal, plazos y canal de ejercicio de derechos. Hoy su fecha de «última actualización» es siempre la del día en que se abre.", "Registrar cada lectura y descarga de ficha, y conservar los antecedentes al menos 15 años con eliminación lógica.", "Elaborar una evaluación de impacto y un registro de tratamientos antes del 15 de octubre de 2027.", "Definir un procedimiento de incidentes. Si el prestador queda sujeto a la Ley 21.663, la alerta temprana debe enviarse en un máximo de 3 horas, la actualización en 72 horas y el informe final en 15 días.")
H("7.6 Indicadores de mejora continua", 2)
P("Los resultados se comunicarían en tres niveles: aviso automático al autor del cambio, tablero semanal para el equipo y resumen mensual de riesgo para la jefatura. Cada defecto que escape a producción debe terminar en un caso de prueba nuevo.")
tabla("Indicadores y metas", ("Indicador", "02-11-2026", "13-12-2026", "Meta de liberación"), [("Aprobación de los 28 casos comunes", pct(11, 28), pct(ok(REG), 28), "100 %"), ("Aprobación total", pct(11, 28), pct(ok(T), len(T)), "95 % o más"), ("Defectos críticos abiertos", "No comparable", NSEV["Crítica"], "0"), ("Cumplimiento de la matriz de roles", "No medido", pct(NRB - desv, NRB), "100 %"), ("Requerimientos cubiertos", "No comparable", pct(len(cub), len(datos.REQ)), "100 %"), ("p95 con volumen", "No medido", p95("volumen"), "Menos de 300 ms"), ("LCP móvil en inicio", "No medido", num(HM["lcp"] / 1000, 1) + " s", "Menos de 2 s")], (5.5, 3, 3, 3.5))

# ------------------------------------------------------------------ 8
H("8. Conclusiones sobre calidad, seguridad y cumplimiento normativo")
P(f"**Calidad.** Los flujos principales funcionan y responden con rapidez con pocos datos. La calidad, sin embargo, no es estable: la actualización corrigió dos defectos e introdujo dos regresiones que una suite automatizada habría detenido. La aprobación de {pct(ok(T), len(T))} está lejos del 95 % definido como criterio.")
P(f"**Seguridad.** La mejora anunciada en el control de acceso es parcial. Las lecturas clínicas quedaron protegidas por rol, pero {desv} de {NRB} combinaciones se desvían y hay varios caminos para obtener permisos de administrador. Mientras existan, los demás controles pierden valor. Los seis defectos críticos impiden cumplir el criterio de aceptación de la ERS.")
P("**Cumplimiento normativo.** Según esta evaluación técnica, el sistema no cumple hoy obligaciones de la Ley 19.628 y de la Ley 20.584 sobre consentimiento, exactitud, cuidado, reserva y conservación. La postergación de la Ley 21.719 hasta octubre de 2027 da tiempo para corregir el diseño, pero no elimina las exigencias actuales.")
P("**Sobre el plan.** Ajustar el plan permitió detectar problemas que la versión anterior no veía: la toma de una ficha por RUT, la elevación de privilegios del médico, la degradación por volumen y la fecha de nacimiento incorrecta. También mostró los límites de las herramientas: los escáneres genéricos no encontraron ninguno de esos cuatro. Los encontraron los casos construidos a partir de los requerimientos y la revisión de evidencias.")
P("**Recomendación.** No liberar la versión. Corregir D-01 a D-06 en siete días, repetir la regresión, resolver los defectos altos y realizar la evaluación de usabilidad con adultos mayores antes de una nueva decisión.")

# ------------------------------------------------------------------ 9
H("9. Anexos")
H("Anexo A. Referencias", 2)
L("Biblioteca del Congreso Nacional de Chile. Leyes 19.628, 20.422, 20.584, 21.459, 21.663 y 21.719. https://www.bcn.cl/leychile", "Biblioteca del Congreso Nacional de Chile. (2026). Ley 21.855. https://www.bcn.cl/leychile/navegar?idNorma=1230520", "CreaLab SpA. (2026). Especificación de requerimientos de software: Sistema de exámenes médicos Cuidarte+ (versión 2.0).", "Duoc UC. (2026). Material de la asignatura ISY1102 Seguridad y Calidad en el Desarrollo de Software.", "FIRST. Common Vulnerability Scoring System v3.1. https://www.first.org/cvss/v3.1/specification-document", "ISO/IEC 25010:2023; ISO/IEC 27001:2022; ISO/IEC/IEEE 29119.", "OWASP Foundation. (2025). OWASP Top 10:2025. https://owasp.org/Top10/2025/", "W3C. (2023). Web Content Accessibility Guidelines (WCAG) 2.2. https://www.w3.org/TR/WCAG22/")
H("Anexo B. Cobertura de los indicadores de logro", 2)
tabla("Indicadores de logro y sección donde se desarrollan", ("IL", "Contenido", "Sección"), [("1.1", "Rol de la calidad y cumplimiento", "1.4, 2.5"), ("1.2", "Requerimientos funcionales y no funcionales", "2.1 a 2.4"), ("1.3", "Usabilidad, rendimiento y compatibilidad", "4.4, 5.5, 6.5"), ("1.4", "Plan: estrategia, objetivos, recursos y cronograma", "1.3, 3.2 a 3.6"), ("1.5", "Consistencia y cobertura del plan", "3.7"), ("2.1", "Estrategias con seguridad y normativa", "3.2, 3.3"), ("2.2", "Casos de prueba", "4"), ("2.3", "Análisis estático", "5.4"), ("2.4", "Ciclos documentados con estándares", "3.6, 5"), ("2.5", "Informe con evidencia, ética y mejora continua", "6, 7.6"), ("3.1", "Enfoques y herramientas de pruebas de seguridad", "3.5, 5.3 a 5.6"), ("3.2", "Diagrama de controles de seguridad automatizados", "7.3"), ("3.3", "Automatización", "5.1, 7.3"), ("3.4", "Evaluación del plan de mantenimiento", "7.4"), ("3.5", "Comunicación de resultados y mejora continua", "6.7, 7.6")], (1.5, 9, 4.5))
H("Anexo C. Fragmentos de código", 2)
P("**C.1 Eliminación de usuarios sin verificar identidad** (BACKEND/src/routes/users.js, línea 601). El token se lee después de borrar y solo para la auditoría.")
codigo('''router.delete("/:id", async (req, res) => {
  try {
    const result = await pool.query(
      "DELETE FROM usuarios WHERE id=$1 RETURNING *",
      [req.params.id]
    );
    ...
    const authUser = getUserFromAuthHeader(req);''')
P("**C.2 Origen de la regresión D-08** (BACKEND/src/routes/examenes.js, ruta GET /:id).")
codigo('''       WHERE em.id = $1
       GROUP BY em.id, tem.nombre, p.rut, ...
    `;
    ...
      query += ` AND em.paciente_id = $2`;   // queda después del GROUP BY''')
P("**C.3 Vinculación de la ficha con solo el RUT, D-04** (BACKEND/src/routes/auth.js, línea 128).")
codigo('''if (pacienteExistente) {
  await pool.query(
    "UPDATE pacientes SET usuario_id = $1 WHERE rut = $2",
    [user.id, normalizedRut]
  );''')
P("**C.4 Caso automatizado CP-80** (QA/e2e/tests/ui.spec.mjs).")
codigo('''const db = sql("SELECT to_char(fecha_nacimiento,'DD-MM-YYYY') FROM pacientes ...");
await entrar(page, "medico"); await buscar(page, "16789456-K");
const ui = (await page.getByText("Fecha de Nacimiento:").locator("..")
  .innerText()).split(":")[1].trim();
expect(ui).toBe(db);''')
H("Anexo D. Vectores CVSS 3.1", 2)
tabla("Vector y puntaje base de los defectos de seguridad", ("ID", "Vector", "Puntaje"), [(x["id"], x["vector"], num(x["cvss"], 1)) for x in D if x["vector"]], (2, 10, 2.5), 8)
H("Anexo E. Evidencias complementarias", 2)
figura("evidencias/ui-paciente-encontrado.png", "Búsqueda por RUT y acceso a los exámenes del paciente (CP-60)", 13)
figura("evidencias/ui-confirmar-eliminacion.png", "Confirmación previa a eliminar un examen (CP-66)", 13)
figura("evidencias/ui-xss-neutralizado.png", "Contenido con script mostrado como texto (CP-68)", 13, recorte=(0, 0, 1, .7))
figura("evidencias/rep-lighthouse.png", "Lighthouse en móvil, página principal (CP-79)", 12, recorte=(0, 0, 1, .95))
H("Anexo F. Reproducción de las pruebas", 2)
P("Desde la raíz del proyecto, con Docker en ejecución:")
codigo('''docker compose up -d
node QA/tests/run-api-tests.mjs
k6 run -e PERFIL=normal QA/performance/carga.js
cd QA/e2e
npm ci
npx playwright install
npx playwright test --project=principal''')
tabla("Ubicación de las evidencias", ("Carpeta", "Contenido"), [("QA/tests y QA/e2e", "Suites automatizadas"), ("QA/performance, QA/static y QA/ci", "Carga, reglas SAST y pipeline propuesto"), ("QA/reports", "Resultados JSON y reportes HTML de cada herramienta, línea base y SBOM"), ("QA/evidencias", "Capturas")], (6, 9))
H("Anexo G. Protocolo de usabilidad propuesto (no ejecutado)", 2)
L("**Participantes:** cinco adultos mayores, con consentimiento firmado y posibilidad de retirarse.", "**Tareas:** registrarse, iniciar sesión, encontrar un resultado, descargar un documento y cerrar sesión, en un teléfono.", "**Medidas:** éxito por tarea, tiempo, errores, ayudas y cuestionario SUS.", "**Aceptación:** ningún bloqueo mayor, 80 % de tareas completas sin ayuda y SUS promedio de 68 o más.", "**Privacidad:** datos ficticios, sin grabar rostro y con resultados anónimos.")

cp = d.core_properties; cp.author, cp.title, cp.language, cp.comments = AUTOR, "Informe de ejecución actualizada del plan de pruebas: Cuidarte+", "es-CL", ""
d.save(QA.parent / "Informe_Ejecucion_Plan_de_Pruebas_CuidartePlus.docx"); print("ok", NT, NSEV, len(cub), {g: len(v) for g, v in tp.items()}, len(FUN), len(SEGU), len(OTR))

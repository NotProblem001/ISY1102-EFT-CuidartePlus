# Bitácora de ejecución — Cuidarte+

- Ejecutor: Matías Alejandro Araos Urra
- Inicio: 13-12-2026, 6:46:58 p. m.
- API: http://localhost:4445 · Web: http://localhost:3334 · Node v24.15.0 · Windows_NT 10.0.26300

| Total | Ejecutados | Aprobados | Fallidos | Bloqueados | % aprobación |
|---|---|---|---|---|---|
| 28 | 28 | 13 | 15 | 0 | 46.4% |

| ID | Caso | Req. | Tipo | Estado | Severidad | Resultado obtenido |
|---|---|---|---|---|---|---|
| CP-01 | Inicio de sesión con credenciales válidas por rol | RF-1.1 / NFR-SEG-9 | Funcional | APROBADO | — | Los 3 perfiles obtienen token con rol correcto y vigencia de 7200 s |
| CP-02 | Rechazo de credenciales inválidas con mensaje genérico | RF-1.1 / NFR-SEG-5 | Seguridad | APROBADO | — | Ambos casos HTTP 401 «Credenciales inválidas» |
| CP-03 | Protección contra fuerza bruta en el inicio de sesión | NFR-SEG-5 / NFR-SEG-6 | Seguridad | FALLIDO | Grave | 20 intentos fallidos sin bloqueo (códigos: 401); login posterior HTTP 200; 0 intentos fallidos auditados |
| CP-04 | Registro de paciente rechaza RUT con dígito verificador inválido | RF-2.1 / NFR-SEG-5 | Funcional / Normativo | FALLIDO | Moderado | RUT 21250151-1 (DV correcto 4) aceptado: HTTP 201 |
| CP-05 | Contraseñas almacenadas con hash robusto (bcrypt/argon2) | NFR-SEG-2 / NFR-SEG-8 | Seguridad / Normativo | FALLIDO | Crítico | 6 de 6 contraseñas en texto plano; 3 iguales al nombre de usuario |
| CP-06 | Política de contraseñas robusta en el registro | ERS 2.4 / NFR-SEG-2 | Seguridad | FALLIDO | Moderado | Contraseña «123456» aceptada (HTTP 201) |
| CP-07 | Eliminación de usuarios exige autenticación de administrador | RF-2.8 / NFR-SEG-4 | Seguridad | FALLIDO | Crítico | Usuario 24 eliminado sin autenticación (HTTP 200; verificación posterior HTTP 404) |
| CP-08 | Gestión de roles restringida a administradores | NFR-SEG-4 | Seguridad | FALLIDO | Crítico | Rol creado (HTTP 201) y eliminado (HTTP 200) sin autenticación |
| CP-09 | Paciente no puede crear usuarios ni asignar rol administrador | RF-2.7 / NFR-SEG-4 | Seguridad | FALLIDO | Crítico | Paciente autorregistrado creó «qa_esc_mxmdjb4n» con rol admin (HTTP 201); el nuevo usuario lista todos los usuarios (HTTP 200) |
| CP-10 | Ficha clínica no es accesible sin autenticación (búsqueda por RUT) | NFR-SEG-4 / NFR-SEG-8 | Seguridad / Normativo | APROBADO | — | Acceso anónimo denegado |
| CP-11 | Paciente no puede acceder a la ficha de otro paciente (BOLA) | NFR-SEG-4 / NFR-SEG-8 | Seguridad | APROBADO | — | Propia: 200 · Ajena: 403 · Exámenes ajenos: 403 |
| CP-12 | Paciente visualiza únicamente sus propios exámenes | RF-4.1 | Funcional / Seguridad | APROBADO | — | 0 exámenes, 0 ajenos (tiempo 9 ms) |
| CP-13 | Médico registra paciente válido y el sistema valida datos obligatorios | RF-2.3 | Funcional | APROBADO | — | Alta 201; fecha futura rechazada 400 «no puede ser futura» |
| CP-14 | Paciente no puede alterar sus datos clínicos (integridad de ficha) | RB-1 | Seguridad / Normativo | FALLIDO | Grave | Paciente cambió grupo sanguíneo O+ → AB- (HTTP 200); valor restaurado por médico |
| CP-15 | Médico registra examen médico y queda auditado | RF-3.1 / RF-5.1 | Funcional | APROBADO | — | Examen ID 29 creado (tiempo 10 ms) |
| CP-16 | Carga de documento PDF a un examen | RF-3.2 / RF-4.3 | Funcional | APROBADO | — | Documento cargado (201) y listado |
| CP-17 | Rechazo de archivo ejecutable con MIME falsificado | RF-4.3 / NFR-SEG-5 | Seguridad | FALLIDO | Moderado | Archivo .exe (cabecera MZ) aceptado como PDF y almacenado |
| CP-18 | Paciente no puede descargar documentos de otro paciente | RF-4.2 / NFR-SEG-4 | Seguridad | APROBADO | — | Descarga ajena denegada (403) |
| CP-19 | Auditoría registra eventos y sólo el administrador la consulta | RF-5.1 | Funcional / Seguridad | APROBADO | — | 246 eventos; LOGIN y EXAMENES_CREAR presentes; médico 403 |
| CP-20 | Usuarios no administradores no pueden insertar eventos de auditoría arbitrarios | RF-5.1 / NFR-SEG-6 | Seguridad / Normativo | FALLIDO | Moderado | Paciente insertó evento «USUARIOS_ELIMINAR» (HTTP 201) |
| CP-21 | Trazabilidad de accesos de lectura a fichas clínicas | NFR-SEG-6 / NFR-SEG-8 | Normativo | FALLIDO | Moderado | Lectura de ficha ID 2 no generó evento (eventos nuevos: 0) |
| CP-22 | Manejo de errores sin exponer detalles internos | NFR-SEG-5 / NFR-USAB-3 | Seguridad | FALLIDO | Moderado | HTTP 500 con mensaje interno del motor de BD |
| CP-23 | Configuración segura de CORS y cabeceras HTTP | NFR-SEG-5 | Seguridad | FALLIDO | Leve | ACAO: * · X-Powered-By: Express · API sin x-content-type-options, x-frame-options, content-security-policy · Web sin x-content-type-options, x-frame-options, content-security-policy |
| CP-24 | Rechazo de tokens manipulados (alg=none y firma con secreto por defecto) | NFR-SEG-9 | Seguridad | APROBADO | — | Ambos tokens rechazados (HTTP 401). JWT_SECRET de entorno está activo. |
| CP-25 | Tiempo de respuesta de consultas principales | NFR-PERF-1 | Rendimiento | APROBADO | — | p95 /pacientes=37 ms · p95 /examenes=14 ms · p95 /tipo-examen=13 ms · POST /examenes=10 ms |
| CP-26 | Consulta del catálogo de tipos de examen | RF-3.1 | Funcional | APROBADO | — | 86 tipos de examen |
| CP-27 | Imagen de despliegue vigente y sin privilegios de root | NFR-DIS-2 | Portabilidad (ISO 25010) | FALLIDO | Moderado | Imagen base node:18-alpine sin soporte (EOL 30-04-2025) · Contenedor se ejecuta como root |
| CP-28 | Consentimiento informado y política de privacidad conforme a ley chilena | NFR-SEG-8 | Normativo | FALLIDO | Grave | Formulario de registro sin casilla de consentimiento ni enlace a la política · Política de privacidad sin referencia a Ley 19.628 / 21.719 / 20.584 |

## Evidencia HTTP por caso

### CP-01 — Inicio de sesión con credenciales válidas por rol

- Esperado: HTTP 200 y JWT con rol correcto para admin, médico y paciente; expiración ≤ 2 h
- Obtenido: Los 3 perfiles obtienen token con rol correcto y vigencia de 7200 s

```
POST /autenticacion/login → HTTP 200 (20 ms) {"token":"<JWT>"}
claims admin: usuarioId=1 rolNombre=admin pacienteId=null exp-iat=7200s
POST /autenticacion/login → HTTP 200 (12 ms) {"token":"<JWT>"}
claims medico: usuarioId=2 rolNombre=medico pacienteId=null exp-iat=7200s
POST /autenticacion/login → HTTP 200 (12 ms) {"token":"<JWT>"}
claims paciente: usuarioId=3 rolNombre=paciente pacienteId=1 exp-iat=7200s
```

### CP-02 — Rechazo de credenciales inválidas con mensaje genérico

- Esperado: HTTP 401 con mensaje idéntico para usuario inexistente y contraseña incorrecta (sin enumeración)
- Obtenido: Ambos casos HTTP 401 «Credenciales inválidas»

```
POST /autenticacion/login → HTTP 401 (9 ms) {"error":"Credenciales inválidas"}
POST /autenticacion/login → HTTP 401 (8 ms) {"error":"Credenciales inválidas"}
```

### CP-03 — Protección contra fuerza bruta en el inicio de sesión

- Esperado: Tras ≤ 10 intentos fallidos consecutivos: HTTP 429 o bloqueo temporal, y registro del intento en auditoría
- Obtenido: 20 intentos fallidos sin bloqueo (códigos: 401); login posterior HTTP 200; 0 intentos fallidos auditados
- Referencia: CWE-307 / API2:2023 · CVSS 7.3

```
Códigos: 401,401,401,401,401,401,401,401,401,401,401,401,401,401,401,401,401,401,401,401
POST /autenticacion/login → HTTP 200 (11 ms) {"token":"<JWT>"}
```

### CP-04 — Registro de paciente rechaza RUT con dígito verificador inválido

- Esperado: HTTP 400 «RUT inválido» cuando el DV no corresponde (módulo 11)
- Obtenido: RUT 21250151-1 (DV correcto 4) aceptado: HTTP 201
- Referencia: CWE-1286

```
POST /autenticacion/registro → HTTP 201 (13 ms) {"message":"Usuario registrado exitosamente","usuario":{"id":"23","nombre_usuario":"qa_rut_mxmdjb4n","correo":"qa_rut_mxmdjb4n@cuidarte.test","created_a
```

### CP-05 — Contraseñas almacenadas con hash robusto (bcrypt/argon2)

- Esperado: 0 contraseñas en texto plano en la tabla usuarios
- Obtenido: 6 de 6 contraseñas en texto plano; 3 iguales al nombre de usuario
- Referencia: CWE-256 / A02:2021 · Ley 19.628 art. 11

```
docker exec cuidarteplus-postgres-et psql … → total/texto_plano/igual_usuario = 6/6/3
```

### CP-06 — Política de contraseñas robusta en el registro

- Esperado: HTTP 400 ante contraseñas triviales (≥ 12 caracteres, mezcla de tipos, no listadas como comunes)
- Obtenido: Contraseña «123456» aceptada (HTTP 201)
- Referencia: CWE-521 · CVSS 4.8

```
POST /autenticacion/registro → HTTP 201 (9 ms) {"message":"Usuario registrado exitosamente","usuario":{"id":"24","nombre_usuario":"qa_debil_mxmdjb4n","correo":"qa_debil_mxmdjb4n@cuidarte.test","created_at":"2026-12-13T21:46:59.473Z"}}
```

### CP-07 — Eliminación de usuarios exige autenticación de administrador

- Esperado: HTTP 401 al invocar DELETE /usuarios/{id} sin token; el usuario no se elimina
- Obtenido: Usuario 24 eliminado sin autenticación (HTTP 200; verificación posterior HTTP 404)
- Referencia: CWE-306 · CVSS 9.1

```
DELETE /usuarios/24 → HTTP 200 (7 ms) {"deleted":true}
GET /usuarios/24 → HTTP 404 (8 ms) {"error":"No encontrado"}
```

### CP-08 — Gestión de roles restringida a administradores

- Esperado: HTTP 401 al crear o eliminar roles sin token
- Obtenido: Rol creado (HTTP 201) y eliminado (HTTP 200) sin autenticación
- Referencia: CWE-306 / API5:2023 · CVSS 9.8

```
POST /roles → HTTP 201 (9 ms) {"id":"9","nombre":"qa_rol_mxmdjb4n"}
DELETE /roles/9 → HTTP 200 (7 ms) {"deleted":true}
```

### CP-09 — Paciente no puede crear usuarios ni asignar rol administrador

- Esperado: HTTP 403 al invocar POST /usuarios con token de paciente
- Obtenido: Paciente autorregistrado creó «qa_esc_mxmdjb4n» con rol admin (HTTP 201); el nuevo usuario lista todos los usuarios (HTTP 200)
- Referencia: CWE-269 / API5:2023 · CVSS 8.8

```
POST /autenticacion/registro → HTTP 201 (10 ms) {"message":"Usuario registrado exitosamente","usuario":{"id":"25","nombr
POST /usuarios → HTTP 201 (11 ms) {"id":"26","nombre_usuario":"qa_esc_mxmdjb4n","correo":"qa_esc_mxmdjb4n@cuidarte.test","created_at":"2026-12-13T21:46:59.519Z"}
GET /usuarios → HTTP 200 (6 ms) [{"id":"26","nombre_usuario":"qa_esc_mxmdjb4n","correo":"qa_esc_mxmdjb4n@cuidarte.test","created_at":"2026-12-13T21:46:59.519Z",
```

### CP-10 — Ficha clínica no es accesible sin autenticación (búsqueda por RUT)

- Esperado: HTTP 401 al consultar /pacientes/buscar/rut/{rut} sin token
- Obtenido: Acceso anónimo denegado

```
GET /pacientes/buscar/rut/24118831-0 → HTTP 401 (4 ms) {"error":"No autorizado","glosa":"No tiene permisos para realizar esta acción"}
```

### CP-11 — Paciente no puede acceder a la ficha de otro paciente (BOLA)

- Esperado: HTTP 403 al solicitar /pacientes/{id} ajeno; HTTP 200 para su propia ficha
- Obtenido: Propia: 200 · Ajena: 403 · Exámenes ajenos: 403

```
GET /pacientes/1 → HTTP 200 (7 ms) {"id":"1","rut":"11111111-1","primer_nombre":"Juan","apellido_paterno":"Pérez","apell
GET /pacientes/2 → HTTP 403 (6 ms) {"error":"No autorizado","glosa":"Solo puede ver sus propios datos"}
GET /examenes/paciente/2 → HTTP 403 (6 ms) {"error":"No autorizado","glosa":"Solo puede ver sus propios exámenes"}
```

### CP-12 — Paciente visualiza únicamente sus propios exámenes

- Esperado: Todos los exámenes listados pertenecen al paciente autenticado
- Obtenido: 0 exámenes, 0 ajenos (tiempo 9 ms)

```
GET /examenes → HTTP 200 (9 ms) []
```

### CP-13 — Médico registra paciente válido y el sistema valida datos obligatorios

- Esperado: HTTP 201 con RUT válido; HTTP 400 con mensajes en español si la fecha de nacimiento es futura
- Obtenido: Alta 201; fecha futura rechazada 400 «no puede ser futura»

```
POST /pacientes → HTTP 201 (10 ms) {"id":"39","rut":"24118831-0","primer_nombre":"Qa","apellido_paterno":"Prueba","apellido_materno":null,"fecha_nacimiento":"1990-05-10T00:00:00.000Z","sexo":"F","naci
POST /pacientes → HTTP 400 (7 ms) {"error":"Error de validación","glosa":"Los datos proporcionados no son válidos","detalles":[{"field":"fecha_nacimiento","message":"La fecha de nacimiento no puede ser futura"}]}
```

### CP-14 — Paciente no puede alterar sus datos clínicos (integridad de ficha)

- Esperado: HTTP 403 cuando un paciente modifica campos clínicos (grupo sanguíneo, alergias, enfermedades)
- Obtenido: Paciente cambió grupo sanguíneo O+ → AB- (HTTP 200); valor restaurado por médico
- Referencia: CWE-639 / API3:2023 · CVSS 6.5

```
PUT /pacientes/1 → HTTP 200 (11 ms) {"id":"1","rut":"11111111-1","primer_nombre":"Juan","apellido_paterno":"Pérez","apellido_materno":"Gómez","fecha_nacimiento":"1985-03-14T00:00:00.000Z","sexo":"M","
PUT /pacientes/1 → HTTP 200 (9 ms) {"id":"1","rut":"11111111-1","primer_nombre":"Juan","apellido_paterno":"Pérez","apell
```

### CP-15 — Médico registra examen médico y queda auditado

- Esperado: HTTP 201 con examen asociado al paciente y evento EXAMENES_CREAR en auditoría
- Obtenido: Examen ID 29 creado (tiempo 10 ms)

```
POST /examenes → HTTP 201 (10 ms) {"id":"29","tipo_examen_medico_id":"37","paciente_id":"2","diagnosis":"[QA] Control","tratamiento":"[QA]","observaciones":"[QA] prueba automatizada","notas":null,"created_at":"2026-12-13
```

### CP-16 — Carga de documento PDF a un examen

- Esperado: HTTP 201 y documento listado en /documentos/examen/{id}
- Obtenido: Documento cargado (201) y listado

```
POST /documentos → HTTP 201 (187 ms) {"documentos":[{"id":"36","nombre_archivo":"qa_resultado.pdf","created_at":"2026-12-13T21:46:59.352Z"}]}
GET /documentos/examen/29 → HTTP 200 (6 ms) [{"id":"36","nombre_archivo":"qa_resultado.pdf","created_at":"2026-12-13T21:46:59.352Z"}]
```

### CP-17 — Rechazo de archivo ejecutable con MIME falsificado

- Esperado: HTTP 400: el servidor valida firma/contenido (magic bytes) y extensión, no sólo el Content-Type del cliente
- Obtenido: Archivo .exe (cabecera MZ) aceptado como PDF y almacenado
- Referencia: CWE-434 · CVSS 4.8

```
POST /documentos → HTTP 201 (52 ms) {"documentos":[{"id":"37","nombre_archivo":"qa_resultado.exe","created_at":"2026-12-13T21:46:59.411Z"}]}
```

### CP-18 — Paciente no puede descargar documentos de otro paciente

- Esperado: HTTP 403 al descargar /documentos/{id} perteneciente a otro paciente
- Obtenido: Descarga ajena denegada (403)

```
GET /documentos/36 → HTTP 403 (9 ms) {"error":"No autorizado","glosa":"Solo puede ver sus propios documentos"}
```

### CP-19 — Auditoría registra eventos y sólo el administrador la consulta

- Esperado: Admin: HTTP 200 con eventos LOGIN y EXAMENES_CREAR; médico: HTTP 403
- Obtenido: 246 eventos; LOGIN y EXAMENES_CREAR presentes; médico 403

```
GET /auditoria → HTTP 200 (7 ms) [{"id":"247","usuario_id":null,"accion":"ROLES_ELIMINAR: eliminó rol ID 9","fecha_hora":"2026-12-13T21:46:59.555Z","nombre_usua
GET /auditoria → HTTP 403 (6 ms) {"error":"No autorizado","glosa":"Solo los administradores pueden ver los registros de auditoría"}
```

### CP-20 — Usuarios no administradores no pueden insertar eventos de auditoría arbitrarios

- Esperado: HTTP 403: la bitácora sólo se escribe desde el servidor (no repudio)
- Obtenido: Paciente insertó evento «USUARIOS_ELIMINAR» (HTTP 201)
- Referencia: CWE-117 / A09:2021 · CVSS 4.3

```
POST /auditoria → HTTP 201 (8 ms) {"id":"248","usuario_id":"3","accion":"USUARIOS_ELIMINAR: [QA] evento falsificado por paciente","fecha_hora":"2026-12-13T21:46:59.580Z"}
```

### CP-21 — Trazabilidad de accesos de lectura a fichas clínicas

- Esperado: Cada lectura de ficha (GET /pacientes/{id}) genera evento con usuario, paciente y fecha
- Obtenido: Lectura de ficha ID 2 no generó evento (eventos nuevos: 0)
- Referencia: ISO 27001 A.8.15 · Ley 20.584 art. 13

```
GET /pacientes/2 → HTTP 200 (7 ms) {"id":"2","rut":"16789456-K","primer_nombre":"María","apellido_pa
GET /auditoria → HTTP 200 (8 ms) [{"id":"248","usuario_id":"3","accion":"USUARIOS_ELIMINAR: [QA] evento falsificado por paciente","fecha_hora":"2026-12-13T21:46
```

### CP-22 — Manejo de errores sin exponer detalles internos

- Esperado: HTTP 400/404 con mensaje genérico; sin texto de PostgreSQL ni trazas
- Obtenido: HTTP 500 con mensaje interno del motor de BD
- Referencia: CWE-209 · CVSS 4.3

```
GET /pacientes/abc → HTTP 500 (7 ms) {"error":"Error al obtener paciente","glosa":"invalid input syntax for type bigint: \"abc\""}
```

### CP-23 — Configuración segura de CORS y cabeceras HTTP

- Esperado: CORS restringido al dominio del frontend; cabeceras X-Content-Type-Options, X-Frame-Options/CSP presentes; sin X-Powered-By
- Obtenido: ACAO: * · X-Powered-By: Express · API sin x-content-type-options, x-frame-options, content-security-policy · Web sin x-content-type-options, x-frame-options, content-security-policy
- Referencia: CWE-942 / CWE-693 · CVSS 3.1

```
GET / (Origin externo) → cabeceras: {"access-control-allow-origin":"*","connection":"keep-alive","content-length":"37","content-type":"application/json; charset=utf-8","date":"Sun, 13 Dec 2026 21:46:59 GMT","etag":"W/\"25-JEn3xOhLDvVDZdesdoxyGakXh6s\"","keep-alive":"timeout=5","x-powered-by":"Express"}
GET http://localhost:3334/ → HTTP 200; cabeceras: accept-ranges, connection, content-length, content-type, date, etag, last-modified, server
```

### CP-24 — Rechazo de tokens manipulados (alg=none y firma con secreto por defecto)

- Esperado: HTTP 401 ante token sin firma y ante token firmado con el secreto de respaldo 'inseguro'
- Obtenido: Ambos tokens rechazados (HTTP 401). JWT_SECRET de entorno está activo.

```
GET /usuarios → HTTP 401 (5 ms) {"error":"No autorizado","glosa":"Token inválido"}
GET /usuarios → HTTP 401 (5 ms) {"error":"No autorizado","glosa":"Token inválido"}
```

### CP-25 — Tiempo de respuesta de consultas principales

- Esperado: p95 < 300 ms (ERS v2.0) en GET /pacientes y GET /examenes con 5 solicitudes concurrentes
- Obtenido: p95 /pacientes=37 ms · p95 /examenes=14 ms · p95 /tipo-examen=13 ms · POST /examenes=10 ms

```
{"pacientes":[34,35,35,37,37],"examenes":[12,13,13,14,14],"tipo_examen":[7,7,8,9,9,12,12,12,12,13]}
```

### CP-26 — Consulta del catálogo de tipos de examen

- Esperado: HTTP 200 y lista no vacía ordenada por nombre
- Obtenido: 86 tipos de examen

```
GET /tipo-examen → HTTP 200 (6 ms) [{"id":"37","nombre":"Anticuerpos antitiroideos"},{"id":"53","nombre":"Antígeno prostático específico (PSA)"},{"id":"30","nom
```

### CP-27 — Imagen de despliegue vigente y sin privilegios de root

- Esperado: Imagen base con soporte vigente y usuario distinto de root
- Obtenido: Imagen base node:18-alpine sin soporte (EOL 30-04-2025) · Contenedor se ejecuta como root
- Referencia: CWE-1104 / CWE-250

```
BACKEND/Dockerfile: FROM node:18-alpine; carpeta uploads entregada: true
```

### CP-28 — Consentimiento informado y política de privacidad conforme a ley chilena

- Esperado: El registro exige aceptar la política (casilla no premarcada) y la política identifica responsable, finalidad y Ley 19.628/21.719/20.584
- Obtenido: Formulario de registro sin casilla de consentimiento ni enlace a la política · Política de privacidad sin referencia a Ley 19.628 / 21.719 / 20.584
- Referencia: Ley 21.719 (consentimiento para datos sensibles)

```
FRONTEND/src/pages/auth/Register.jsx
FRONTEND/src/pages/informacion/PoliticaPrivacidad.jsx
```

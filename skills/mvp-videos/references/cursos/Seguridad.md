# Seguridad

Videos: 10. Nombre en las specs: Seguridad.

## 01 - Introducción a la seguridad informática y la tríada CIA
*Spec:* `specs/Seguridad - 01 - Introducción a la seguridad informática y la tríada CIA.json` · Fuente: diapositivas de clase

### Introducción a la seguridad y la ==tríada CIA==
*Confidencialidad · Integridad · Disponibilidad · estados de los datos*
<sub>Repaso privados · Seguridad</sub>
> Narración: Repaso de seguridad. Tema uno: introducción a la seguridad informática y la tríada C I A. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es la seguridad informática?
- Que la **funcionalidad no se vea afectada** y que **nadie ni nada resulte comprometido** en una **transacción o envío de datos**
- Aplica a **todos los campos**: banca, salud, gobierno, educación, industria
- Se apoya en informes como el **Verizon Data Breach Investigations Report (DBIR)**, que muestra incidentes en **todas las áreas**
- Implicación: **mucho trabajo y faltan técnicos y profesionales**
> Narración: La seguridad informática busca que la funcionalidad no se vea afectada y que nadie ni nada resulte comprometido en una transacción o envío de datos. Aplica a todos los campos: banca, salud, gobierno, educación e industria. Se apoya en informes como el Verizon Data Breach Investigations Report, que muestra incidentes en todas las áreas. Y la implicación es que hay mucho trabajo y faltan técnicos y profesionales.

### La tríada CIA
| Pilar | Qué garantiza | Amenaza típica | Control típico |
|---|---|---|---|
| **Confidencialidad** | Solo los **autorizados** acceden a la información | Fuga de datos, espionaje | **Cifrado**, control de acceso |
| **Integridad** | La información **no se altera** sin autorización | Modificación de datos o de software | **Hash**, firmas, control de versiones |
| **Disponibilidad** | Los sistemas y datos **están accesibles** cuando se necesitan | DoS, ransomware, fallas | **Redundancia**, respaldos, DRP |

*Nota:* CIA = Confidentiality, Integrity, Availability
> Narración: La confidencialidad garantiza que solo los autorizados accedan a la información; la amenaza es la fuga de datos o el espionaje; el control típico, el cifrado y el control de acceso. La integridad garantiza que la información no se altere sin autorización; la amenaza es la modificación de datos o del software; el control, los hash, las firmas y el control de versiones. Y la disponibilidad garantiza que los sistemas y datos estén accesibles cuando se necesitan; la amenaza es el D o S, el ransomware o las fallas; el control, la redundancia, los respaldos y el plan de recuperación.

### Estados de los datos: dónde debe existir seguridad
1. **1. En reposo (origen)** — Almacenados en disco o base de datos: cifrado de disco y control de acceso
2. **2. En tránsito** — Viajando por la red hacia el destino: TLS, VPN
3. **3. En reposo en el destino** — Almacenados otra vez en el destino: mismos controles que en el origen
> Narración: Estados de los datos. Uno: en reposo en el origen, almacenados en disco o en una base de datos; se protegen con cifrado de disco y control de acceso. Dos: en tránsito, viajando por la red hacia el destino; se protegen con T L S y V P N. Y tres: en reposo en el destino, almacenados otra vez; con los mismos controles que en el origen. La seguridad debe recorrer los tres estados.

### Por qué la seguridad es difícil
**Evolución de los sistemas**
- **Mainframe:** nunca se pensó que se **interconectaría**
- **Cliente–servidor:** el cliente pide y el servidor responde
- **Red grande e Internet:** aumenta la superficie de ataque
- La seguridad se agregó **después**, no en el diseño inicial
**Preguntas clave: ¿quién, cuándo, a quién?**
- **Autenticación:** responde **quién** es
- **Control de acceso:** qué **puede hacer** y **cuándo**
- **Aislamiento de procesos:** impide que uno afecte a otro
- Aplica a **integridad de software**, **de datos** y **control de acceso**
> Narración: En la evolución de los sistemas, el mainframe nunca se pensó para interconectarse. En cliente servidor, el cliente pide y el servidor responde. Con la red grande e Internet aumenta la superficie de ataque. Y la seguridad se agregó después, no en el diseño inicial. Las preguntas clave son quién, cuándo y a quién. La autenticación responde quién es. El control de acceso define qué puede hacer y cuándo. El aislamiento de procesos impide que uno afecte a otro. Y todo esto aplica a la integridad de software, la integridad de datos y el control de acceso.

### Proyectos del curso
- **Proyecto 1:** ataque simple a una página web por defecto: **inyección SQL dinámica**
- **Proyecto 2:** **spoofing manual**
- **Proyecto 3:** **cracking de Wi-Fi** (WEP/WPA)
- Siempre en **entornos autorizados y de laboratorio**: es seguridad **ofensiva con fines defensivos**
> Narración: Los proyectos del curso. Proyecto uno: un ataque simple a una página web por defecto, con inyección S Q L dinámica. Proyecto dos: spoofing manual. Y proyecto tres: cracking de Wi Fi, W E P y W P A. Siempre en entornos autorizados y de laboratorio: es seguridad ofensiva con fines defensivos.

### Quiz: Un atacante modifica el monto de una transferencia bancaria mientras viaja por la red. ¿Qué pilar de la CIA se viola?
- a) Confidencialidad
- b) Disponibilidad
- c) Autenticidad
- d) Integridad
**Correcta: d** — Se alteró la información sin autorización: integridad.

### Quiz: Un ataque de denegación de servicio (DoS) afecta principalmente a:
- a) La disponibilidad
- b) La confidencialidad
- c) La integridad
- d) El no repudio
**Correcta: a** — Impide que los usuarios accedan al servicio.

### Quiz: ¿Cuál de estos NO es un estado de los datos que debe protegerse?
- a) En reposo en el origen
- b) En tránsito
- c) En reposo en el destino
- d) En colores
**Correcta: c** — Los estados son: reposo (origen), tránsito y reposo en el destino.

### Caso práctico
**Enunciado:** Clasifique cada incidente por pilar de la CIA: (1) un empleado lee salarios sin permiso; (2) un atacante cambia el precio de un producto en la base de datos; (3) un ransomware cifra los servidores y la tienda no abre; (4) ¿en qué estado está un correo mientras viaja por Internet y cómo se protege? ==Resuelva.==
**Solución:**
- (1) **Confidencialidad**: acceso no autorizado a información
- (2) **Integridad**: datos alterados sin autorización
- (3) **Disponibilidad**: el servicio no está accesible
- (4) **En tránsito**: se protege con **TLS/VPN** (cifrado)

### Resumen para el examen
- **Seguridad:** que la funcionalidad no se afecte y nada ni nadie se comprometa
- **CIA:** Confidencialidad · Integridad · Disponibilidad
- **Estados de los datos:** en reposo (origen) · en tránsito · en reposo (destino)
- **Proyectos:** inyección SQL, spoofing manual, cracking Wi-Fi
> Narración: Para llevar al examen. La seguridad busca que la funcionalidad no se afecte y que nada ni nadie se comprometa. La tríada C I A es confidencialidad, integridad y disponibilidad. Los datos deben protegerse en reposo en el origen, en tránsito y en reposo en el destino. Y los proyectos son inyección S Q L, spoofing manual y cracking de Wi Fi.

## 02 - Seguridad en el desarrollo de software y ataques web
*Spec:* `specs/Seguridad - 02 - Seguridad en el desarrollo de software y ataques web.json` · Fuente: diapositivas de clase

### Seguridad en el ==desarrollo de software== y ataques web
*Integridad · CVE y 0-day · SQL Injection · XSS · CSRF · OWASP Top 10*
<sub>Repaso privados · Seguridad</sub>
> Narración: Repaso de seguridad. Tema dos: seguridad en el desarrollo de software y ataques web. Después, tres preguntas tipo examen y un caso aplicado.

### Aplicaciones distribuidas: qué proteger
| Aspecto | Qué significa | Ejemplo |
|---|---|---|
| **Integridad del software** | El programa **no se altera** y no confía en datos del cliente | Un **GPS falso** engaña a la app (caso Pokémon Go) |
| **Integridad de los datos** | Los datos **se mantienen correctos y actualizados** | Un precio o saldo **modificado** sin autorización |
| **Control de acceso** | Solo quien **debe** accede y **cuándo debe** | **Sesión expirada**, cambio de contraseña, último acceso |

*Nota:* Evolución: mainframe → cliente–servidor → redes grandes: cada paso añade más puntos de ataque
> Narración: En aplicaciones distribuidas hay que proteger tres aspectos. La integridad del software: el programa no se altera y no confía en datos del cliente; por ejemplo, un G P S falso que engaña a la app, como en el caso de Pokémon Go. La integridad de los datos: se mantienen correctos y actualizados; por ejemplo, un precio o saldo modificado sin autorización. Y el control de acceso: solo quien debe accede, y cuando debe; por ejemplo, la sesión expirada, el cambio de contraseña y el último acceso. De mainframe a cliente servidor y a redes grandes, cada paso añade más puntos de ataque.

### Sistema operativo y gestión remota
**Qué hace un SO**
- **Procesos:** inician, se ejecutan y finalizan
- **Memoria:** asigna **CPU, memoria y atención** a cada proceso
- **Interrupciones y drivers:** comunican software con hardware
- **Interfaz:** **GUI** (gráfica) o **CLI** (línea de comandos)
**Aislamiento y KVM**
- **Aislamiento de procesos:** un proceso no debe afectar a otro
- **KVM / gestión remota** (iDRAC, iLO, IMM): controla el servidor **sin GUI ni CLI local**
- Se accede por **IP**: debe estar **protegida y segmentada**
- **Autenticación:** responde la primera pregunta: **¿quién?**
> Narración: Un sistema operativo gestiona procesos, que inician, se ejecutan y finalizan; memoria, asignando C P U, memoria y atención a cada proceso; interrupciones y drivers, que comunican el software con el hardware; y la interfaz, gráfica o de línea de comandos. El aislamiento de procesos impide que uno afecte a otro. La gestión remota K V M, como i D R A C, i L O e I M M, controla el servidor sin interfaz local; se accede por I P, así que debe estar protegida y segmentada. Y la autenticación responde la primera pregunta: quién.

### Vulnerabilidades, CVE y 0-day
| Concepto | Definición |
|---|---|
| **Vulnerabilidad** | **Debilidad** que puede explotarse |
| **CVE / CVSS** | **Identificador público** (CVE-AAAA-NNNN) / **gravedad de 0 a 10** |
| **Antivirus** | Detecta malware conocido por **firma**, y por **heurística** |
| **0-day** | Explota una falla **sin parche** (0 días para corregir) |
| **Pentesting** | Prueba de penetración **autorizada** |

*Nota:* Un antivirus por firmas NO detecta un 0-day: hacen falta heurística, parches y monitoreo
> Narración: Una vulnerabilidad es una debilidad en software, hardware o configuración que puede explotarse. El C V E es un identificador público de una vulnerabilidad, con formato C V E, año, número. El C V S S es una puntuación de gravedad de cero a diez. El antivirus detecta malware conocido por su firma, y además usa heurística y comportamiento. Un ataque de día cero explota una vulnerabilidad sin parche: el fabricante tuvo cero días para corregirla. Y el pentesting es una prueba de penetración autorizada para hallar fallas antes que un atacante. Un antivirus por firmas no detecta un día cero: hacen falta heurística, parches y monitoreo.

### Ataques web clásicos y su defensa
| Ataque | Cómo funciona | Defensa principal |
|---|---|---|
| **SQL Injection** | Datos del usuario se **concatenan** en una consulta SQL y alteran su lógica | **Consultas parametrizadas**, validación y **mínimo privilegio** |
| **XSS** (Cross-Site Scripting) | Un **script malicioso** se ejecuta en el **navegador de otra víctima** (reflejado, almacenado o DOM) | **Codificar la salida**, validar entradas y **CSP** |
| **CSRF** | Obliga al **navegador autenticado** de la víctima a enviar una **acción no deseada** | **Tokens anti-CSRF** y cookies **SameSite** |

*Nota:* Los tres se originan en confiar en datos que no se validan o en sesiones sin verificar
> Narración: En SQL Injection, los datos del usuario se concatenan en una consulta S Q L y alteran su lógica. La defensa principal: consultas parametrizadas, validación y mínimo privilegio. En X S S, un script malicioso se ejecuta en el navegador de otra víctima; puede ser reflejado, almacenado o de D O M. La defensa: codificar la salida, validar entradas y C S P. Y en C S R F se obliga al navegador autenticado de la víctima a enviar una acción no deseada. La defensa: tokens anti C S R F y cookies SameSite. Los tres se originan en confiar en datos que no se validan o en sesiones sin verificar.

### OWASP Top 10 (edición 2021)
**A01 – A05**
- **A01** Control de acceso roto
- **A02** Fallas criptográficas
- **A03** Inyección (SQL, comandos…)
- **A04** Diseño inseguro
- **A05** Configuración de seguridad incorrecta
**A06 – A10**
- **A06** Componentes vulnerables y obsoletos
- **A07** Fallas de identificación y autenticación
- **A08** Fallas de integridad de software y datos
- **A09** Fallas de registro y monitoreo
- **A10** SSRF (falsificación de solicitudes del lado del servidor)
> Narración: OWASP Top 10, edición dos mil veintiuno. A cero uno: control de acceso roto. A cero dos: fallas criptográficas. A cero tres: inyección. A cero cuatro: diseño inseguro. A cero cinco: configuración de seguridad incorrecta. A cero seis: componentes vulnerables y obsoletos. A cero siete: fallas de identificación y autenticación. A cero ocho: fallas de integridad de software y datos. A cero nueve: fallas de registro y monitoreo. Y A diez: S S R F, falsificación de solicitudes del lado del servidor.

### Quiz: La defensa más eficaz contra la inyección SQL es:
- a) Ocultar el formulario
- b) Usar consultas parametrizadas (prepared statements)
- c) Cambiar el color de la página
- d) Aumentar el tamaño de la contraseña
**Correcta: b** — Separan el código SQL de los datos del usuario.

### Quiz: Un ataque de día cero (0-day) es aquel que:
- a) Dura cero segundos
- b) Solo ocurre el día cero del mes
- c) Usa solo antivirus
- d) Explota una vulnerabilidad sin parche disponible
**Correcta: d** — El fabricante aún no tiene corrección publicada.

### Quiz: En un XSS almacenado, el script malicioso:
- a) Se guarda en el sitio y se ejecuta en el navegador de otros usuarios
- b) Se ejecuta solo en el servidor
- c) Borra la base de datos
- d) Cifra el disco
**Correcta: a** — Afecta a cada usuario que visualiza el contenido guardado.

### Caso práctico
**Enunciado:** Una app arma su consulta así: SELECT … WHERE usuario='«texto»' AND clave='«texto»', pegando lo que escribe el usuario. Además, el foro guarda comentarios sin filtrar y los muestra a todos. (1) ¿Qué vulnerabilidad tiene el login? (2) ¿Qué pilar de la CIA compromete? (3) ¿Cómo se corrige? (4) ¿Qué ataque permite el foro y cómo se previene? ==Resuelva.==
**Solución:**
- (1) **SQL Injection** (entrada concatenada en la consulta)
- (2) **Confidencialidad** (acceso no autorizado) e **integridad** de los datos
- (3) **Consultas parametrizadas**, validación de entradas y **mínimo privilegio** en la BD
- (4) **XSS almacenado** → **codificar la salida**, filtrar entradas y usar **CSP**

### Resumen para el examen
- **Integridad** de software y datos + **control de acceso** en aplicaciones distribuidas
- **CVE** = identificador · **CVSS** 0–10 · **0-day** = sin parche
- **SQLi** (consultas parametrizadas) · **XSS** (codificar salida, CSP) · **CSRF** (tokens, SameSite)
- **OWASP Top 10:** A01 Control de acceso roto, A02 Cripto, A03 Inyección…
> Narración: Para llevar al examen. Integridad de software y datos, y control de acceso, en aplicaciones distribuidas. C V E es el identificador, C V S S va de cero a diez, y un día cero es sin parche. S Q L Injection se previene con consultas parametrizadas; X S S, codificando la salida y con C S P; y C S R F, con tokens y SameSite. Y en el OWASP Top 10: A cero uno, control de acceso roto; A cero dos, criptografía; A cero tres, inyección.

## 03 - Control de acceso
*Spec:* `specs/Seguridad - 03 - Control de acceso.json` · Fuente: diapositivas de clase

### ==Control de acceso==
*Tipos · servicios AAA · categorías · factores · modelos DAC, MAC y RBAC*
<sub>Repaso privados · Seguridad</sub>
> Narración: Repaso de seguridad. Tema tres: control de acceso. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es el control de acceso?
- Habilidad de **permitir o denegar** el uso de un **objeto** (recurso o sistema) a un **sujeto** (usuario, proceso, servicio)
- Responde **quién**, **qué** y **cuándo** (**who, what, when**); aquí pesa más el **cuándo**
- Puede aplicarse por **objeto** o por **actividad**
- Su objetivo es **reducir los riesgos**
> Narración: El control de acceso es la habilidad de permitir o denegar el uso de un objeto, como un recurso o sistema, a un sujeto, que puede ser un usuario, un proceso o un servicio. Responde quién, qué y cuándo; aquí pesa más el cuándo. Puede aplicarse por objeto o por actividad. Y su objetivo es reducir los riesgos.

### Tipos de control de acceso (por función)
| Tipo | Qué hace |
|---|---|
| **Preventivo** | **Evita** el incidente (roles, restricciones) |
| **Detectivo** | **Detecta** lo sospechoso (logs, cámaras) |
| **Correctivo** | **Remedia**; mitiga **temporalmente** |
| **Disuasivo** | **Desalienta** al atacante (avisos) |
| **Recuperación** | **Restaura**; toma tiempo (afecta **disponibilidad**) |
| **Compensatorio** | **Vía alterna** al mismo fin |

*Nota:* Todos buscan reducir riesgo; el correctivo solo mitiga de forma temporal
> Narración: Los tipos de control de acceso por función. El preventivo evita el incidente: roles y restricciones. El detectivo detecta comportamiento sospechoso: logs, alertas y cámaras. El correctivo remedia la violación y mitiga solo de forma temporal: por ejemplo, bloquear un usuario. El disuasivo desalienta al atacante: avisos y sanciones. El de recuperación restaura sistemas o datos; toma tiempo y afecta la disponibilidad: los respaldos. Y el compensatorio ofrece una vía alterna para el mismo fin, y reduce el tiempo de recuperación.

### Servicios de control de acceso (AAA)
1. **1. Identificación** — El sujeto dice quién es (usuario)
2. **2. Autenticación** — Demuestra que es quien dice (contraseña, token, biometría)
3. **3. Autorización** — Se le dan permisos según usuario o rol (whitelist / blacklist)
4. **4. Auditoría (accountability)** — Se registran las acciones: responsabilidad y evidencia legal
> Narración: Los servicios de control de acceso, A A A. Uno: identificación; el sujeto dice quién es. Dos: autenticación; demuestra que es quien dice, con contraseña, token o biometría. Tres: autorización; se le dan permisos según usuario o rol, con listas blancas o negras. Y cuatro: auditoría o accountability; se registran las acciones, para dar responsabilidad y evidencia legal.

### Categorías de control y factores de autenticación
**Categorías**
- **Administrativo:** políticas, administración de **cuentas**, **logs** y bitácoras
- **Técnico:** **autenticación (LDAP)**, cifrado, firewalls
- **Físico:** puertas, cerraduras, guardias, cercas
- Con **SLAs** se puede exigir control físico a un proveedor
**Factores de autenticación**
- **Algo que sé:** contraseña o PIN (**1 factor**)
- **Algo que tengo:** token, tarjeta, celular (**2 factores**)
- **Algo que soy:** huella, rostro (**3 factores**)
- **Más factores = más seguridad** · **SSO**: una sola autenticación para varios sistemas
> Narración: Las categorías de control. Administrativo: políticas, administración de cuentas, logs y bitácoras. Técnico: autenticación, con L D A P, cifrado y firewalls. Físico: puertas, cerraduras, guardias y cercas. Con S L A se puede exigir control físico a un proveedor. Los factores de autenticación. Algo que sé: contraseña o P I N, un factor. Algo que tengo: token, tarjeta o celular, dos factores. Algo que soy: huella o rostro, tres factores. Más factores significa más seguridad. Y el S S O permite una sola autenticación para varios sistemas.

### Modelos de control de acceso
| Modelo | Quién decide | Idea clave |
|---|---|---|
| **DAC** (discrecional) | El **dueño** del objeto | Asigna permisos a usuarios o grupos (**rwx**) |
| **MAC** (obligatorio) | El **sistema** (políticas centrales) | **Etiquetas de clasificación** (secreto, confidencial…) |
| **RBAC** (por roles) | La **organización** | Permisos por **rol** (p. ej. finanzas, administrador) |
| **ABAC** (por atributos) | Una **política dinámica** | Usuario, recurso, hora, ubicación |

*Nota:* Linux: r = 4, w = 2, x = 1 · ejemplo 640 → dueño rw-, grupo r--, otros ---. Directorio: Active Directory y LDAP
> Narración: En el modelo D A C, discrecional, decide el dueño del objeto y asigna permisos a usuarios o grupos, con lectura, escritura y ejecución. En M A C, obligatorio, decide el sistema con políticas centrales y etiquetas de clasificación. En R B A C, por roles, la organización asigna permisos por rol, como finanzas o administrador. Y en A B A C, por atributos, una política dinámica usa usuario, recurso, hora y ubicación. En Linux, r vale cuatro, w dos y x uno; por ejemplo, seiscientos cuarenta es dueño lectura y escritura, grupo lectura y otros nada. Y los directorios son Active Directory y L D A P.

### Quiz: La huella dactilar es un factor de autenticación del tipo:
- a) Algo que sé
- b) Algo que tengo
- c) Algo que soy
- d) Algo que escribo
**Correcta: c** — La biometría es inherente a la persona: algo que soy.

### Quiz: En el modelo RBAC los permisos se asignan según:
- a) El rol del usuario
- b) La hora del día solamente
- c) La contraseña
- d) El nombre del archivo
**Correcta: a** — Los permisos se agrupan por rol y se asignan a los usuarios.

### Quiz: Un aviso de «acceso solo a personal autorizado» es un control:
- a) Correctivo
- b) Detectivo
- c) De recuperación
- d) Disuasivo
**Correcta: d** — Busca desalentar al atacante.

### Caso práctico
**Enunciado:** Un banco exige contraseña y un código en el celular para entrar al sistema. (1) ¿Cuántos factores y de qué tipo? (2) Un archivo tiene permisos 750: ¿qué puede hacer cada uno? (3) Una cámara en la bóveda, ¿qué tipo de control es? (4) Tras un ataque se bloquea la cuenta comprometida: ¿qué tipo? ==Resuelva.==
**Solución:**
- (1) **2 factores**: **algo que sé** (contraseña) + **algo que tengo** (celular)
- (2) **750 = rwxr-x---**: dueño **rwx**, grupo **r-x**, otros **nada**
- (3) **Detectivo** (y también **disuasivo**), categoría **física**
- (4) **Correctivo**: mitiga temporalmente la violación

### Resumen para el examen
- **Control de acceso:** permitir o denegar a un sujeto el uso de un objeto (quién, qué, cuándo)
- **Tipos:** preventivo, detectivo, correctivo, disuasivo, recuperación, compensatorio
- **AAA:** identificación, autenticación, autorización, auditoría · **3 factores:** sé, tengo, soy
- **Modelos:** DAC (dueño) · MAC (sistema) · RBAC (roles) · ABAC (atributos)
> Narración: Para llevar al examen. El control de acceso permite o deniega a un sujeto el uso de un objeto: quién, qué y cuándo. Los tipos son preventivo, detectivo, correctivo, disuasivo, de recuperación y compensatorio. A A A es identificación, autenticación, autorización y auditoría, y los tres factores son algo que sé, algo que tengo y algo que soy. Y los modelos son D A C, por el dueño; M A C, por el sistema; R B A C, por roles; y A B A C, por atributos.

## 04 - Seguridad en redes I: OSI-TCP-IP y Wi-Fi (WEP-WPA2)
*Spec:* `specs/Seguridad - 04 - Seguridad en redes I: OSI-TCP-IP y Wi-Fi (WEP-WPA2).json` · Fuente: diapositivas de clase

### Seguridad en redes I: ==OSI, TCP/IP== y Wi-Fi
*Capas · puertos y flags · ICMP y TTL · WEP, WPA2 y WPA3*
<sub>Repaso privados · Seguridad</sub>
> Narración: Repaso de seguridad. Tema cuatro: seguridad en redes, primera parte: modelos O S I y TCP I P, y Wi Fi con W E P y W P A dos. Después, tres preguntas tipo examen y un caso aplicado.

### Modelo OSI y su equivalencia con TCP/IP
| Capa OSI | PDU | Ejemplo | TCP/IP |
|---|---|---|---|
| **7 Aplicación** | Datos | HTTP, DNS | Aplicación |
| **6 Presentación** | Datos | Cifrado, formato | Aplicación |
| **5 Sesión** | Datos | Sesiones | Aplicación |
| **4 Transporte** | Segmento | TCP, UDP (puertos) | Transporte |
| **3 Red** | Paquete | IP, ICMP | Internet |
| **2 Enlace** | Trama | Ethernet, MAC | Acceso a red |
| **1 Física** | Bits | Cable, radio | Acceso a red |

*Nota:* El protocolo más usado es TCP/IP · Capas 6 y 7: abstracciones, no entendibles para una persona · Base para el troubleshooting
> Narración: Modelo O S I y su equivalencia con TCP I P. Capa siete, aplicación: datos, con H T T P y D N S. Capa seis, presentación: cifrado y formato. Capa cinco, sesión. Estas tres son la capa de aplicación de TCP I P. Capa cuatro, transporte: segmentos, con TCP y U D P y puertos. Capa tres, red: paquetes, con I P e I C M P; en TCP I P es Internet. Capa dos, enlace: tramas, con Ethernet y M A C. Y capa uno, física: bits, por cable o radio. Las dos últimas son acceso a red en TCP I P. El protocolo más usado es TCP I P; las capas seis y siete son abstracciones; y el modelo es la base del troubleshooting.

### Qué hay dentro de un paquete
**Campos que se observan**
- **Puerto de destino:** identifica el **servicio** (80, 443, 22…)
- **Banderas TCP (flags):** **SYN** inicia la conversación; cada flag vale **0** (inactiva) o **1** (activa)
- **TTL:** número de **saltos (hops)** que puede dar el paquete
- **ICMP:** mensajes de control; **ping** es el más sencillo
**Ideas clave de seguridad**
- Se **pueden enviar paquetes sin cifrar**: el cifrado **no es obligatorio** en la red base
- Por eso se usan **TLS, VPN, IPsec** para proteger
- **Traceroute** usa el **TTL** para descubrir cada salto de la ruta
- Las herramientas de **captura** muestran estos campos
> Narración: Dentro de un paquete se observan: el puerto de destino, que identifica el servicio; las banderas TCP, donde S Y N inicia la conversación y cada flag vale cero o uno; el T T L, el número de saltos que puede dar el paquete; e I C M P, mensajes de control, donde el ping es el más sencillo. Ideas clave de seguridad: se pueden enviar paquetes sin cifrar, porque el cifrado no es obligatorio en la red base; por eso se usan T L S, V P N e I P sec. Traceroute usa el T T L para descubrir cada salto de la ruta. Y las herramientas de captura muestran estos campos.

### Seguridad Wi-Fi: de WEP a WPA3
| Protocolo | Cifrado | Estado |
|---|---|---|
| **WEP** | **RC4** con **IV de 24 bits**, integridad CRC-32 | **Roto**: no usar |
| **WPA** | **RC4 + TKIP** (parche temporal de WEP) | **Obsoleto** |
| **WPA2** (802.11i) | **AES-CCMP**; **Personal (PSK)** o **Enterprise (802.1X)** | **Estándar actual**, seguro con buena clave |
| **WPA3** | **SAE** (reemplaza al PSK), AES de 128 o 192 bits | **Más seguro**: protege contra diccionario offline |

*Nota:* WPA2 usa un saludo de 4 vías (4-way handshake) para derivar las claves de sesión
> Narración: Seguridad Wi Fi, de W E P a W P A tres. W E P usa R C cuatro con un I V de veinticuatro bits e integridad C R C treinta y dos; está roto: no se debe usar. W P A usa R C cuatro con T K I P, un parche temporal de W E P; es obsoleto. W P A dos, el estándar ochocientos dos punto once i, usa A E S C C M P, en modo Personal, con clave compartida, o Enterprise, con ochocientos dos punto uno X; es el estándar actual, seguro con buena clave. Y W P A tres usa S A E, que reemplaza a la clave compartida, y A E S de ciento veintiocho o ciento noventa y dos bits; es más seguro, porque protege contra el diccionario offline. W P A dos usa un saludo de cuatro vías para derivar las claves de sesión.

### Por qué fallan y cómo defender
**Debilidades conocidas**
- **WEP:** el **IV de 24 bits** (16 777 216 valores) **se repite**; con suficiente tráfico se puede **recuperar la clave**
- **WPA2-PSK:** si se captura el saludo, una **clave débil** cae por **ataque de diccionario offline**
- **WPS con PIN** facilita adivinar la clave
- Un **punto de acceso falso** (evil twin) engaña a usuarios
**Medidas de defensa**
- Usar **WPA3**, o **WPA2-AES** con **clave larga y única**
- **Deshabilitar WPS** y el WEP
- **WPA2-Enterprise (802.1X)** en empresas
- **Segmentar** la red de invitados, actualizar el firmware y **monitorear** puntos de acceso no autorizados
> Narración: Las debilidades conocidas. En W E P, el I V de veinticuatro bits, con dieciséis millones setecientos setenta y siete mil doscientos dieciséis valores, se repite, y con suficiente tráfico se puede recuperar la clave. En W P A dos con clave compartida, si se captura el saludo, una clave débil cae por ataque de diccionario offline. W P S con P I N facilita adivinar la clave. Y un punto de acceso falso, evil twin, engaña a usuarios. Las medidas de defensa. Usar W P A tres, o W P A dos con A E S y clave larga y única. Deshabilitar W P S y W E P. Usar W P A dos Enterprise, con ochocientos dos punto uno X, en empresas. Y segmentar la red de invitados, actualizar el firmware y monitorear puntos de acceso no autorizados.

### Quiz: ¿En qué capa del modelo OSI se manejan los puertos TCP/UDP?
- a) Física
- b) Enlace
- c) Transporte
- d) Red
**Correcta: c** — El transporte usa puertos y segmentos.

### Quiz: La debilidad principal de WEP es:
- a) Usa AES-256
- b) No cifra nada
- c) Solo funciona a 2,4 GHz
- d) Un IV de solo 24 bits que se repite
**Correcta: d** — La reutilización del IV permite recuperar la clave.

### Quiz: WPA2 protege los datos con el cifrado:
- a) AES-CCMP
- b) RC4 con IV de 24 bits
- c) ROT13
- d) Ninguno
**Correcta: a** — WPA2 usa AES en modo CCMP.

### Caso práctico
**Enunciado:** Una cafetería usa Wi-Fi con WEP. Un punto de acceso genera 1 000 paquetes por segundo. (1) ¿Cuántos valores de IV existen? (2) ¿En cuánto tiempo se agotan (y se repiten)? (3) ¿Por qué WPA2-PSK con «12345678» sigue siendo débil? (4) Dos medidas para mejorarla. ==Resuelva.==
**Solución:**
- (1) **2²⁴ = 16 777 216** valores
- (2) **16 777 216 ÷ 1 000 ≈ 16 777 s ≈ 4,7 horas**
- (3) Está en **diccionarios**: cae por ataque de **diccionario offline** tras capturar el saludo
- (4) **WPA3 o WPA2-AES con clave larga y única**; **deshabilitar WPS** (y WEP)

### Resumen para el examen
- **OSI 7 capas** ↔ **TCP/IP 4 capas** · puertos en **transporte**, TTL e ICMP en **red**
- **Cifrado no es obligatorio** en la red base → TLS, VPN, IPsec
- **WEP** roto (IV 24 bits) · **WPA2** AES-CCMP · **WPA3** SAE
- **Defensa:** clave larga y única, WPA3, sin WPS, 802.1X, segmentación
> Narración: Para llevar al examen. O S I tiene siete capas y TCP I P cuatro; los puertos están en transporte, y el T T L y el I C M P en red. El cifrado no es obligatorio en la red base, por eso se usan T L S, V P N e I P sec. W E P está roto por su I V de veinticuatro bits; W P A dos usa A E S C C M P; y W P A tres usa S A E. Y la defensa: clave larga y única, W P A tres, sin W P S, con ochocientos dos punto uno X y segmentación.

## 05 - Seguridad en redes II: dispositivos de defensa y ataques
*Spec:* `specs/Seguridad - 05 - Seguridad en redes II: dispositivos de defensa y ataques.json` · Fuente: diapositivas de clase

### Seguridad en redes II: ==defensa== y ataques
*Firewall · proxy · WAF · SIEM · DoS/DDoS · spoofing · MITM · diccionario*
<sub>Repaso privados · Seguridad</sub>
> Narración: Repaso de seguridad. Tema cinco: seguridad en redes, segunda parte: dispositivos de defensa y ataques. Después, tres preguntas tipo examen y un caso aplicado.

### Dónde se ubican los dispositivos
**Internet → Router → Firewall / WAF / IPS → Reverse proxy / balanceador → Switch → servidores**
- **Internet**: Origen del tráfico
- **Router**: Primera frontera
- **Firewall / WAF / IPS**: Filtrado e inspección
- **Reverse proxy / balanceador**: Oculta y reparte
- **Switch → servidores**: WebApps (+RASP), BD, PCs
*SIEM recibe los logs de todos · defensa en profundidad: varias capas, no una sola*
> Narración: Dónde se ubican los dispositivos. El tráfico viene de Internet y llega al router, la primera frontera. Luego pasa por el firewall, el W A F y el I P S, que filtran e inspeccionan. Después, un reverse proxy o balanceador, que oculta y reparte. Y un switch lleva a los servidores: aplicaciones web, con R A S P, la base de datos y las P C. El S I E M recibe los logs de todos. Es defensa en profundidad: varias capas, no una sola.

### Dispositivos de red
| Dispositivo | Función |
|---|---|
| **Firewall** (iptables, Windows Firewall) | Analiza **paquete por paquete** y decide **qué pasa y qué no** |
| **NGFW** (firewall de nueva generación) | Firewall + **inspección profunda**, control de **aplicaciones** e **IPS** |
| **Forward proxy** | Representa al **cliente** hacia Internet: filtra y **oculta al usuario** |
| **Reverse proxy** | Representa al **servidor**: **enmascara la tecnología**, la **IP** y la **versión de la BD** |
| **Balanceador** | Reparte el tráfico entre servidores: **alta disponibilidad** |

*Nota:* Forward proxy: protege al que sale · Reverse proxy: protege al servidor (lo ve el desarrollador de la app)
> Narración: El firewall, como iptables o Windows Firewall, analiza paquete por paquete y decide qué pasa y qué no. El N G F W, firewall de nueva generación, añade inspección profunda, control de aplicaciones e I P S. El forward proxy representa al cliente hacia Internet: filtra y oculta al usuario. El reverse proxy representa al servidor: enmascara la tecnología, la I P y la versión de la base de datos. Y el balanceador reparte el tráfico entre servidores, para dar alta disponibilidad.

### Dispositivos de aplicación y monitoreo
| Dispositivo | Función |
|---|---|
| **WAF** (Web Application Firewall) | Inspecciona **HTTP/HTTPS (capa 7)**: bloquea **SQLi, XSS**… |
| **DBF** (Database Firewall) | Vigila y bloquea **consultas SQL** anómalas hacia la BD |
| **RASP** | Corre **dentro de la aplicación**: analiza su **ejecución** para detectar ataques |
| **IDS / IPS** | **IDS detecta y alerta**; **IPS está en línea y bloquea** |
| **SIEM** | **Centraliza y correlaciona logs** y alertas de todos los dispositivos |
| **Anti-DDoS** (p. ej. Arbor) | **Absorbe o filtra** tráfico de ataques volumétricos |

*Nota:* Cada uno cubre una capa distinta: ninguno reemplaza a los demás
> Narración: El W A F inspecciona H T T P y H T T P S, capa siete, y bloquea S Q L i, X S S y más. El D B F vigila y bloquea consultas S Q L anómalas hacia la base de datos. El R A S P corre dentro de la aplicación y analiza su ejecución para detectar ataques. El I D S detecta y alerta; el I P S está en línea y bloquea. El S I E M centraliza y correlaciona los logs y alertas de todos los dispositivos. Y el anti D D o S, como Arbor, absorbe o filtra el tráfico de ataques volumétricos. Cada uno cubre una capa distinta: ninguno reemplaza a los demás.

### Ataques de red y su contramedida
| Ataque | Cómo funciona | Contramedida |
|---|---|---|
| **DoS / DDoS** | Un origen o **muchos (botnet)** saturan el servicio | **Anti-DDoS**, límites de tasa, balanceo |
| **IP spoofing** | **Falsifica la IP** de origen | **Filtrado de ingreso/egreso** (BCP 38) |
| **MITM** | El atacante **se coloca en medio** y lee o altera | **Cifrado** (TLS), DAI, VPN |
| **Diccionario** | Prueba **palabras probables** de una lista | **Claves largas**, bloqueo, MFA |
| **Fuerza bruta** | Prueba **todas las combinaciones** | **Longitud**, bloqueo, MFA |

*Nota:* Diccionario: lista corta y rápida · Fuerza bruta: exhaustiva y lenta
> Narración: En un D o S o D D o S, un origen o muchos, una botnet, saturan el servicio; la contramedida es el anti D D o S, los límites de tasa y el balanceo. En el I P spoofing se falsifica la I P de origen; se combate con filtrado de ingreso y egreso. En el M I T M, el atacante se coloca en medio y lee o altera; se combate con cifrado, D A I y V P N. En el ataque de diccionario, se prueban palabras probables de una lista; se combate con claves largas, bloqueo y M F A. Y en la fuerza bruta se prueban todas las combinaciones; se combate con longitud, bloqueo y M F A. El diccionario es una lista corta y rápida; la fuerza bruta es exhaustiva y lenta.

### Quiz: ¿Qué dispositivo inspecciona HTTP/HTTPS y bloquea SQL Injection y XSS?
- a) Switch
- b) Router
- c) WAF
- d) Balanceador
**Correcta: c** — El WAF protege aplicaciones web en capa 7.

### Quiz: Un beneficio del reverse proxy es:
- a) Aumenta el ancho de banda del usuario
- b) Elimina la necesidad de firewall
- c) Cifra la contraseña de la Wi-Fi
- d) Enmascarar la tecnología, la IP y la versión de la BD del servidor
**Correcta: d** — El cliente solo ve al proxy, no al backend.

### Quiz: ¿Qué herramienta centraliza y correlaciona los logs de varios dispositivos?
- a) SIEM
- b) NAT
- c) DHCP
- d) RASP
**Correcta: a** — El SIEM reúne y correlaciona eventos de seguridad.

### Caso práctico
**Enunciado:** Una tienda en línea quiere proteger su web. (1) ¿Qué dispositivo oculta la versión de la BD y reparte la carga? (2) ¿Cuál bloquea SQLi en HTTP? (3) ¿Cuál correlaciona los logs de todo? (4) Una clave de 6 letras minúsculas: ¿cuántas combinaciones por fuerza bruta (26⁶) frente a un diccionario de 10 000 palabras? ==Resuelva.==
**Solución:**
- (1) **Reverse proxy** (con **balanceador**)
- (2) **WAF** (y **DBF** para consultas SQL a la BD)
- (3) **SIEM**
- (4) **26⁶ = 308 915 776** vs **10 000**: el diccionario es ≈ **30 000 veces** menor → conviene usar claves **largas**

### Resumen para el examen
- **Firewall/NGFW** (paquetes, apps) · **WAF** (HTTP, capa 7) · **DBF** (SQL) · **RASP** (dentro de la app)
- **Forward proxy** protege al cliente · **Reverse proxy** protege al servidor · **Balanceador** reparte
- **IDS** detecta · **IPS** bloquea · **SIEM** correlaciona logs
- **DoS/DDoS, spoofing, MITM, diccionario, fuerza bruta** y sus contramedidas
> Narración: Para llevar al examen. El firewall y el N G F W filtran paquetes y aplicaciones; el W A F, H T T P en capa siete; el D B F, S Q L; y el R A S P, dentro de la app. El forward proxy protege al cliente, el reverse proxy al servidor, y el balanceador reparte la carga. El I D S detecta, el I P S bloquea y el S I E M correlaciona logs. Y los ataques son D o S, D D o S, spoofing, M I T M, diccionario y fuerza bruta, cada uno con su contramedida.

## 06 - Criptografía y PKI
*Spec:* `specs/Seguridad - 06 - Criptografía y PKI.json` · Fuente: diapositivas de clase

### ==Criptografía== y PKI
*Simétrico · asimétrico · hash · CA y RA · certificados · ataques*
<sub>Repaso privados · Seguridad</sub>
> Narración: Repaso de seguridad. Tema seis: criptografía y P K I. Después, tres preguntas tipo examen y un caso aplicado.

### Familias de algoritmos criptográficos
| Familia | Clave | Ejemplos | Uso |
|---|---|---|---|
| **Simétrico** | **Una sola** clave compartida | AES, 3DES, ChaCha20 | **Cifrar datos** (rápido) |
| **Asimétrico** | **Par**: pública y privada | RSA, ECC, Diffie-Hellman | **Claves, firmas** |
| **Hash** | **Sin clave** (unidireccional) | SHA-256 (MD5 y SHA-1 rotos) | **Integridad**, contraseñas |
| **Firma digital** | Privada firma, **pública verifica** | RSA, ECDSA | **Autenticidad y no repudio** |

*Nota:* Principio de Kerckhoffs: la seguridad debe estar en la clave, no en ocultar el algoritmo
> Narración: El simétrico usa una sola clave compartida; ejemplos A E S, triple D E S y ChaCha veinte; sirve para cifrar datos de forma rápida. El asimétrico usa un par de claves, pública y privada; ejemplos R S A, E C C y Diffie Hellman; sirve para claves y firmas. El hash no usa clave, es unidireccional; ejemplos S H A doscientos cincuenta y seis, y M D cinco y S H A uno ya están rotos; sirve para integridad y contraseñas. Y la firma digital: la privada firma y la pública verifica; da autenticidad y no repudio. Según el principio de Kerckhoffs, la seguridad debe estar en la clave, no en ocultar el algoritmo.

### Simétrico vs asimétrico
**Simétrico**
- **Misma clave** cifra y descifra
- **Muy rápido**: ideal para grandes volúmenes
- Problema: **compartir la clave** de forma segura
- Con **n** personas: **n(n − 1)/2** claves
**Asimétrico**
- **Pública** (se comparte) y **privada** (se guarda)
- **Más lento**: usa matemáticas pesadas
- Resuelve la **distribución de claves** y las **firmas**
- Con **n** personas: **n pares** de claves
> Narración: En el simétrico, la misma clave cifra y descifra. Es muy rápido, ideal para grandes volúmenes. Su problema es compartir la clave de forma segura. Con n personas hacen falta n por n menos uno entre dos claves. En el asimétrico hay una clave pública, que se comparte, y una privada, que se guarda. Es más lento. Resuelve la distribución de claves y las firmas. Con n personas hacen falta n pares de claves.

### Cifrado híbrido (así funciona TLS)
1. **1. El servidor presenta su certificado** — Con su clave pública, firmado por una CA
2. **2. El cliente valida el certificado** — Cadena de confianza, fechas, dominio
3. **3. Se acuerda una clave de sesión** — Con cifrado asimétrico o Diffie-Hellman
4. **4. Los datos viajan cifrados** — Con cifrado simétrico (AES) usando esa clave de sesión
> Narración: Cifrado híbrido, como funciona T L S. Uno: el servidor presenta su certificado, con su clave pública, firmado por una C A. Dos: el cliente valida el certificado: cadena de confianza, fechas y dominio. Tres: se acuerda una clave de sesión, con cifrado asimétrico o Diffie Hellman. Y cuatro: los datos viajan cifrados con cifrado simétrico, A E S, usando esa clave de sesión.

### PKI: infraestructura de clave pública
| Componente | Función |
|---|---|
| **CA** (Certificate Authority) | **Firma los certificados**: es la entidad de confianza |
| **RA** (Registration Authority) | **Verifica la identidad** del solicitante antes de que la CA firme |
| **Certificado X.509** | Une **identidad + clave pública**, con **emisor, validez y firma** |
| **CRL / OCSP** | Indican qué certificados fueron **revocados** |
| **Cadena de confianza** | **Raíz → intermedia → certificado final**; la raíz está en el almacén del sistema |

*Nota:* Si la CA es de confianza, el navegador confía en los certificados que ella firma
> Narración: La C A, autoridad certificadora, firma los certificados: es la entidad de confianza. La R A, autoridad de registro, verifica la identidad del solicitante antes de que la C A firme. El certificado X quinientos nueve une identidad y clave pública, con emisor, validez y firma. C R L y O C S P indican qué certificados fueron revocados. Y la cadena de confianza va de la raíz a la intermedia y al certificado final; la raíz está en el almacén del sistema. Si la C A es de confianza, el navegador confía en los certificados que ella firma.

### Tipos de certificado según los dominios (DNS)
| Tipo | Cubre | Ejemplo |
|---|---|---|
| **Simple** (un dominio) | **Un solo** nombre DNS | www.tienda.com |
| **Múltiple** (SAN) | **Varios** nombres distintos en un certificado | tienda.com, api.tienda.com, otro.net |
| **Wildcard** (comodín) | **Todos los subdominios** de un nivel | *.tienda.com |

*Nota:* Validación: DV (dominio) · OV (organización) · EV (validación extendida) · Gestión de claves: generar, distribuir, almacenar (HSM), rotar, revocar, destruir
> Narración: El certificado simple cubre un solo nombre D N S, como www punto tienda punto com. El múltiple, S A N, cubre varios nombres distintos en un certificado. Y el wildcard, o comodín, cubre todos los subdominios de un nivel, como asterisco punto tienda punto com. La validación puede ser D V, de dominio; O V, de organización; o E V, de validación extendida. Y la gestión de claves incluye generar, distribuir, almacenar, en un H S M, rotar, revocar y destruir.

### Métodos de ataque a la criptografía
| Ataque | Idea | Defensa |
|---|---|---|
| **Fuerza bruta** | Probar **todas las claves** | **Claves largas** (AES-256) |
| **Diccionario / rainbow tables** | Comparar **hashes** de claves comunes | **Sal (salt)** y hash lento (bcrypt) |
| **MITM** | Certificado falso para interceptar | **Validar la cadena**, HSTS |
| **Colisión de hash** | Dos mensajes con el **mismo hash** | No usar **MD5/SHA-1** |
| **Implementación** | Fallas en el **software**, no en el algoritmo | **Parches**, librerías probadas |

*Nota:* Casi nunca se rompe el algoritmo: se ataca la clave, la implementación o a la persona
> Narración: En la fuerza bruta se prueban todas las claves; la defensa son claves largas, como A E S doscientos cincuenta y seis. En diccionario y rainbow tables se comparan hashes de claves comunes; la defensa es la sal y un hash lento como bcrypt. En el M I T M se usa un certificado falso para interceptar; la defensa es validar la cadena y H S T S. En la colisión de hash, dos mensajes tienen el mismo hash; no se debe usar M D cinco ni S H A uno. Y en los ataques a la implementación, las fallas están en el software, no en el algoritmo; la defensa son parches y librerías probadas. Casi nunca se rompe el algoritmo: se ataca la clave, la implementación o a la persona.

### Quiz: Para verificar una firma digital se usa:
- a) La clave privada del receptor
- b) La clave pública del firmante
- c) Una clave simétrica compartida
- d) El hash de la contraseña
**Correcta: b** — Se firma con la privada y se verifica con la pública del firmante.

### Quiz: Un certificado wildcard como *.tienda.com cubre:
- a) Todos los subdominios de un nivel de tienda.com
- b) Un solo dominio
- c) Cualquier dominio de Internet
- d) Solo la IP del servidor
**Correcta: a** — Por ejemplo: api.tienda.com, mail.tienda.com, www.tienda.com.

### Quiz: En una PKI, ¿quién firma los certificados?
- a) La RA
- b) El usuario final
- c) El navegador
- d) La CA
**Correcta: d** — La CA firma; la RA verifica la identidad previamente.

### Caso práctico
**Enunciado:** Una empresa de 20 personas quiere comunicaciones cifradas entre todos. Su sitio usa www.tienda.com, api.tienda.com y mail.tienda.com. (1) ¿Cuántas claves simétricas necesitaría entre todos? (2) ¿Y pares asimétricos? (3) ¿Qué certificado conviene para los tres nombres? (4) ¿Quién verifica la identidad y quién firma? ==Resuelva.==
**Solución:**
- (1) **n(n − 1)/2 = 20 × 19 / 2 = 190 claves**
- (2) **20 pares** (una pública y una privada por persona)
- (3) **Wildcard** *.tienda.com (o **múltiple/SAN** con los tres nombres)
- (4) La **RA verifica** la identidad y la **CA firma** el certificado

### Resumen para el examen
- **Simétrico** (AES, una clave) · **asimétrico** (RSA, par) · **hash** (SHA-256) · **firma** (privada firma, pública verifica)
- **TLS híbrido:** asimétrico para la clave de sesión, simétrico para los datos
- **PKI:** **CA firma**, **RA verifica**, certificado X.509, CRL/OCSP, cadena de confianza
- **Certificados:** simple, múltiple (SAN), wildcard · **Ataques:** fuerza bruta, diccionario, MITM, colisión
> Narración: Para llevar al examen. Simétrico, como A E S, con una clave; asimétrico, como R S A, con un par; hash, como S H A doscientos cincuenta y seis; y firma, donde la privada firma y la pública verifica. T L S es híbrido: asimétrico para la clave de sesión y simétrico para los datos. En la P K I, la C A firma y la R A verifica, con certificado X quinientos nueve, C R L y O C S P, y cadena de confianza. Los certificados pueden ser simples, múltiples o wildcard. Y los ataques son fuerza bruta, diccionario, M I T M y colisión.

## 07 - Arquitectura y diseño seguro: modelos y hardening
*Spec:* `specs/Seguridad - 07 - Arquitectura y diseño seguro: modelos y hardening.json` · Fuente: diapositivas de clase

### Arquitectura y ==diseño seguro==: modelos y hardening
*Nube · privada · híbrida · local · air gap · anillos · defensa en profundidad*
<sub>Repaso privados · Seguridad</sub>
> Narración: Repaso de seguridad. Tema siete: arquitectura y diseño seguro: modelos y hardening. Después, tres preguntas tipo examen y un caso aplicado.

### Modelos de despliegue y seguridad
| Modelo | Idea | Ventajas / responsabilidad |
|---|---|---|
| **Nube pública** (SaaS, PaaS) | Servicios de un proveedor | **Mantenimiento, parcheo, SLA**, fácil de configurar |
| **Nube privada** (IaaS) | **Infraestructura propia o dedicada**: servidores, CPU, VLAN | **Uso exclusivo**; todo acceso **justificado y autorizado** |
| **Híbrida** | **Pública + privada/local** conectadas | **Alta disponibilidad**; responde con servicio local |
| **Local (on-premise)** | Todo en las **instalaciones propias** | **No dependo de nadie**, pero soy **responsable de todo** |

*Nota:* Se decide según datos, costo, cumplimiento y control requerido
> Narración: La nube pública, con S a a S y P a a S, ofrece servicios de un proveedor; ventajas: mantenimiento, parcheo y S L A, y es fácil de configurar. La nube privada, con I a a S, es infraestructura propia o dedicada, con servidores, C P U y V LAN; tiene uso exclusivo, y todo acceso debe estar justificado y autorizado. La híbrida combina pública y privada o local; da alta disponibilidad y puede responder con servicio local. Y la local, on premise, está todo en las instalaciones propias: no dependo de nadie, pero soy responsable de todo. Se decide según datos, costo, cumplimiento y control requerido.

### Sistemas cerrados y abiertos: air gap
**Cerrado vs abierto**
- **Cerrado (0):** no interactúa con el ambiente exterior
- **Abierto (1):** puede interactuar a distancia (red)
- **Air-gapped:** **aislado físicamente** de cualquier red externa
- Es **binario**: o hay conexión, o no la hay
**Dónde se usa**
- Infraestructura **crítica** a nivel mundial
- Sistemas **militares**, **industriales (SCADA)**, energía
- Cuanto **más cerca del anillo 0**, más **aislado**
- Costo: **difícil de actualizar** y de operar
> Narración: Un sistema cerrado, cero, no interactúa con el ambiente exterior; uno abierto, uno, puede interactuar a distancia, por red. Air gapped significa aislado físicamente de cualquier red externa. Es binario: o hay conexión, o no la hay. Se usa en infraestructura crítica a nivel mundial: sistemas militares, industriales, S C A D A y de energía. Cuanto más cerca del anillo cero, más aislado. Y su costo es que es difícil de actualizar y de operar.

### Anillos de protección y zonas
**Anillo 0 → Anillo 1 → Anillo 2 → DMZ → Internet**
- **Anillo 0**: Crítico: aislado (air gap)
- **Anillo 1**: Datos y servidores internos
- **Anillo 2**: Aplicaciones y usuarios
- **DMZ**: Servicios públicos expuestos
- **Internet**: No confiable
*Se cataloga la infraestructura y se asigna un anillo según su prioridad; la DMZ es la zona intermedia expuesta*
> Narración: Anillos de protección y zonas. Anillo cero: lo crítico, aislado con air gap. Anillo uno: datos y servidores internos. Anillo dos: aplicaciones y usuarios. La D M Z: servicios públicos expuestos. Y Internet: no confiable. Se cataloga la infraestructura y cada recurso, y se le asigna un anillo según su prioridad. La D M Z es la zona intermedia expuesta.

### Defensa en profundidad (defense in depth)
**Principio**
- **Varias capas** de defensa: si una falla, otra protege
- **Priorizar** la infraestructura **más expuesta a ataques**
- **Mientras más indefensa, más defensas** se ponen
- **Combinar al menos dos** controles
**Capas típicas**
- **Perímetro:** firewall, WAF, IPS
- **Red:** segmentación, VLAN, DMZ
- **Datos:** **criptografía**, **DBF**
- **Personas y procesos:** MFA, mínimo privilegio, auditoría
> Narración: La defensa en profundidad usa varias capas de defensa: si una falla, otra protege. Se prioriza la infraestructura más expuesta a ataques: mientras más indefensa, más defensas se ponen. Y se combinan al menos dos controles. Las capas típicas: perímetro, con firewall, W A F e I P S; red, con segmentación, V LAN y D M Z; datos, con criptografía y D B F; y personas y procesos, con M F A, mínimo privilegio y auditoría.

### Hardening: endurecer un sistema
1. **1. Auditar los componentes** — Qué software, servicios y puertos existen
2. **2. Eliminar o detener lo innecesario** — Menos componentes = menor superficie de ataque
3. **3. Cerrar puertos** — Solo los necesarios (p. ej. con iptables)
4. **4. Credenciales y cuentas** — Cambiar las de fábrica; quitar cuentas sobrantes
5. **5. Permisos y parches** — Grupos con mínimo privilegio; actualizaciones al día
> Narración: Hardening, endurecer un sistema. Uno: auditar los componentes: qué software, servicios y puertos existen. Dos: eliminar o detener lo innecesario; menos componentes, menor superficie de ataque. Tres: cerrar puertos, dejando solo los necesarios, por ejemplo con iptables. Cuatro: cambiar las credenciales de fábrica y quitar las cuentas sobrantes. Y cinco: asignar permisos por grupos con mínimo privilegio y mantener los parches al día.

### Quiz: Un sistema «air-gapped» es aquel que:
- a) Está en la nube pública
- b) Está aislado físicamente de redes externas
- c) Usa solo Wi-Fi
- d) Tiene muchos firewalls en línea
**Correcta: b** — No tiene conexión con redes externas: es un sistema cerrado.

### Quiz: ¿Cuál de estas acciones NO forma parte del hardening?
- a) Cerrar puertos innecesarios
- b) Aplicar parches de seguridad
- c) Eliminar cuentas que no se usan
- d) Mantener las credenciales por defecto
**Correcta: d** — Las credenciales de fábrica son una vulnerabilidad conocida.

### Quiz: La defensa en profundidad consiste en:
- a) Combinar varias capas de defensa
- b) Usar un único firewall muy potente
- c) Ocultar el algoritmo de cifrado
- d) Apagar los servidores de noche
**Correcta: a** — Si una capa falla, otra sigue protegiendo.

### Caso práctico
**Enunciado:** Una clínica monta un servidor nuevo (admin/admin) con puertos 23 (Telnet), 22 (SSH), 80, 443 y 3306 (base de datos) abiertos; solo debe ofrecer una web de citas y guardar historiales. (1) ¿Qué modelo de despliegue conviene para historiales con alta disponibilidad y control? (2) ¿Qué puertos cerraría o restringiría? (3) ¿Qué haría con la cuenta admin/admin? (4) ¿Qué capas combinaría? ==Resuelva.==
**Solución:**
- (1) **Híbrida**: datos sensibles en **privada/local** + web pública con alta disponibilidad
- (2) **Cerrar 23** (Telnet) y **3306** (BD); **restringir 22** a IPs de gestión; **dejar 80/443** (con redirección a HTTPS)
- (3) **Cambiar la credencial** y **eliminar o renombrar** la cuenta por defecto; **MFA**
- (4) **Firewall + WAF + cifrado + DBF**, **segmentación** (DMZ para la web) y **parches**

### Resumen para el examen
- **Modelos:** nube pública (SaaS/PaaS) · privada (IaaS) · híbrida · local
- **Air gap:** aislado de redes externas (0 cerrado / 1 abierto) · **anillos** + **DMZ**
- **Defensa en profundidad:** varias capas combinadas (firewall, cifrado, DBF)
- **Hardening:** auditar, quitar lo innecesario, cerrar puertos, cambiar credenciales, permisos y parches
> Narración: Para llevar al examen. Los modelos son nube pública, con S a a S y P a a S; privada, con I a a S; híbrida; y local. El air gap es el aislamiento de redes externas; cero es cerrado y uno es abierto; y hay anillos de protección y D M Z. La defensa en profundidad combina varias capas, como firewall, cifrado y D B F. Y el hardening consiste en auditar, quitar lo innecesario, cerrar puertos, cambiar credenciales, ajustar permisos y aplicar parches.

## 08 - Gobernanza, políticas y cumplimiento
*Spec:* `specs/Seguridad - 08 - Gobernanza, políticas y cumplimiento.json` · Fuente: diapositivas de clase

### ==Gobernanza==, políticas y cumplimiento
*Misión y metas · tipos de política · SLA · NIST/ISO · riesgo · clasificación de datos*
<sub>Repaso privados · Seguridad</sub>
> Narración: Repaso de seguridad. Tema ocho: gobernanza, políticas y cumplimiento. Después, tres preguntas tipo examen y un caso aplicado.

### Gobernanza: alinear la seguridad con la organización
**Misión, metas y objetivos**
- **Misión:** la **razón de ser** de la organización
- **Metas (goals):** lo que se espera lograr a **mediano plazo**; deben ser **medibles y realistas**
- **Objetivos:** **hitos (milestones)**, metas cortas o resultados esperados
- La seguridad **ayuda a lograrlos**; estos pueden **cambiar**
**Activos y valor**
- Todo activo tiene un **valor** para la organización
- El valor **decae con el tiempo** (**depreciación**)
- Se protege **según su valor**: más valor, más control
- Base para el **análisis de riesgos**
> Narración: La misión es la razón de ser de la organización. Las metas son lo que se espera lograr a mediano plazo; deben ser medibles y realistas. Los objetivos son hitos, metas cortas o resultados esperados. La seguridad ayuda a lograrlos, y estos pueden cambiar. Todo activo tiene un valor para la organización, y ese valor decae con el tiempo, es decir, se deprecia. Se protege según su valor: más valor, más control. Y es la base del análisis de riesgos.

### Tipos de política
| Tipo | Qué hace | Ejemplo |
|---|---|---|
| **Regulatoria** | **Obligatoria**; su incumplimiento tiene **penalización** | Uso de VPN, protocolos permitidos, bloqueo de spam, **prohibido estacionarse en retroceso** |
| **Consultiva (advisory)** | **Previene o alerta** de las **consecuencias** de no seguir buenas prácticas | Aviso: «el uso indebido puede sancionarse» |
| **Informativa** | **Informa**, sin advertir ni obligar | **Extintor** con instrucciones, **salida de emergencia** |

*Nota:* Pregunta de examen: «prohibido estacionarse en retroceso» → política regulatoria
> Narración: La política regulatoria es obligatoria, y su incumplimiento tiene penalización; por ejemplo, el uso de V P N, los protocolos permitidos, el bloqueo de spam, o prohibido estacionarse en retroceso. La política consultiva, advisory, previene o alerta de las consecuencias de no seguir buenas prácticas. Y la informativa informa, sin advertir ni obligar; por ejemplo, un extintor con instrucciones o una salida de emergencia. Pregunta de examen: prohibido estacionarse en retroceso es una política regulatoria.

### Jerarquía de documentos de seguridad
| Documento | Carácter | Descripción |
|---|---|---|
| **Política** | **Obligatoria**, alto nivel | Declaración de la dirección: qué se debe hacer |
| **Estándar (standard)** | **Obligatorio** | Requisitos **a alto nivel** que se deben cumplir |
| **Línea base (baseline)** | **Mínimo requerido** | Base y **prerrequisitos** para cumplir los estándares |
| **Guía (guideline)** | **No obligatoria** | **Buenas prácticas** recomendadas |
| **Procedimiento** | **Operativo** | **Pasos** (como un algoritmo) para implementar |

*Nota:* De lo general a lo específico: política → estándar → línea base → guía → procedimiento
> Narración: La política es obligatoria y de alto nivel: la declaración de la dirección de qué se debe hacer. El estándar es obligatorio: requisitos a alto nivel que se deben cumplir. La línea base es el mínimo requerido: la base y los prerrequisitos para cumplir los estándares. La guía no es obligatoria: son buenas prácticas recomendadas. Y el procedimiento es operativo: los pasos, como un algoritmo, para implementar. Va de lo general a lo específico.

### Terceros: outsourcing, SLA e identidad
- **Outsourcing:** **contratar a otras empresas** para tareas o personal
- **SLA (Service Level Agreement):** acuerdo con terceros que fija el **desempeño y la reacción mínimos** del servicio (redes, sistemas, aplicaciones, seguridad)
- La **RSE** (responsabilidad social empresarial) **no es un estándar**: son **buenas prácticas**
- **Gestión de identidad:** facturación, **orden de compra** y autorización deben existir para **acceder a los recursos**
> Narración: Outsourcing es contratar a otras empresas para tareas o personal. El S L A, acuerdo de nivel de servicio, es el acuerdo con terceros que fija el desempeño y la reacción mínimos del servicio, sea de redes, sistemas, aplicaciones o seguridad. La R S E, responsabilidad social empresarial, no es un estándar: son buenas prácticas. Y en la gestión de identidad, la facturación, la orden de compra y la autorización deben existir para acceder a los recursos.

### Marcos y normativas de cumplimiento
| Marco | Ámbito |
|---|---|
| **NIST** (p. ej. SP 800-53) | Marco de **controles** (manejado por **controles**) |
| **ISO/IEC 27001** | Marco de **dominios**: «gemelo» de NIST |
| **HIPAA** | **Datos de salud** (EE. UU.) |
| **PCI DSS** | **Tarjetas de pago** |
| **GDPR** | **Datos personales** de la UE |
| **ITIL** | **Gestión de servicios** de TI |
| **COBIT** | **Gobierno y gestión** de TI |

*Nota:* NIST e ISO son marcos de control complementarios: NIST organiza por controles; ISO, por dominios
> Narración: N I S T es un marco de controles. I S O veintisiete mil uno es un marco de dominios, y es el gemelo de N I S T. H I P A A protege datos de salud en Estados Unidos. P C I D S S, tarjetas de pago. G D P R, datos personales de la Unión Europea. I T I L, la gestión de servicios de T I. Y C O B I T, el gobierno y gestión de T I. N I S T e I S O son marcos de control complementarios: N I S T organiza por controles; I S O, por dominios.

### Análisis cuantitativo de riesgos
- Pérdida por incidente (SLE): `SLE = AV × EF` — AV = valor del activo · EF = factor de exposición (% que se pierde)
- Pérdida anual esperada (ALE): `ALE = SLE × ARO` — ARO = tasa anual de ocurrencia (veces por año)
- Respuestas al riesgo: `mitigar · transferir (seguro) · aceptar · evitar` — Un control vale la pena si cuesta menos que la pérdida que evita
> Narración: La pérdida por incidente, S L E, es el valor del activo por el factor de exposición, el porcentaje que se pierde. La pérdida anual esperada, A L E, es el S L E por la tasa anual de ocurrencia, las veces por año. Y las respuestas al riesgo son mitigar, transferir, con un seguro, aceptar o evitar. Un control vale la pena si cuesta menos que la pérdida que evita.

### Clasificación de la información
| Nivel | Ejemplo | Control |
|---|---|---|
| **Pública** | Sitio web, folletos | Sin restricción |
| **Interna** | Memos, directorios | Solo personal |
| **Confidencial** | Contratos, nóminas | Acceso por necesidad |
| **Restringida / secreta** | Secretos industriales, historiales | Cifrado + control estricto |

*Nota:* Militar: unclassified → confidential → secret → top secret · El dueño del dato lo clasifica; el nivel define quién accede y cómo se protege
> Narración: La información pública, como un sitio web o folletos, no tiene restricción. La interna, como memos y directorios, es solo para el personal. La confidencial, como contratos y nóminas, tiene acceso por necesidad. Y la restringida o secreta, como secretos industriales e historiales, requiere cifrado y control estricto. En el ámbito militar: no clasificado, confidencial, secreto y ultra secreto. El dueño del dato lo clasifica, y el nivel define quién accede y cómo se protege.

### Quiz: «Está prohibido estacionarse en retroceso» es una política de tipo:
- a) Informativa
- b) Consultiva
- c) Regulatoria
- d) Guía
**Correcta: c** — Es obligatoria y su incumplimiento se penaliza: regulatoria.

### Quiz: Un SLA es:
- a) Un acuerdo con terceros que fija desempeño y reacción mínimos
- b) Un estándar de cifrado
- c) Una política informativa
- d) Un tipo de firewall
**Correcta: a** — Define los niveles mínimos de servicio acordados.

### Quiz: La pérdida anual esperada (ALE) se calcula como:
- a) AV + EF
- b) SLE ÷ ARO
- c) AV − SLE
- d) SLE × ARO
**Correcta: d** — ALE = SLE × ARO.

### Caso práctico
**Enunciado:** Un servidor vale US$100 000; un incidente destruye el 40 % y ocurre 0,5 veces al año. (1) Calcule SLE. (2) Calcule ALE. (3) ¿Conviene un control de US$8 000 al año que elimina el riesgo? (4) ¿Qué tipo de política es «los empleados deben usar VPN fuera de la oficina» y qué marco rige los pagos con tarjeta? ==Resuelva.==
**Solución:**
- (1) **SLE = 100 000 × 0,40 = US$40 000**
- (2) **ALE = 40 000 × 0,5 = US$20 000** al año
- (3) **Sí**: el control cuesta **8 000** y evita **20 000** de pérdida anual esperada
- (4) **Regulatoria** (obligatoria); **PCI DSS** para tarjetas de pago

### Resumen para el examen
- **Misión** (razón de ser) · **metas** medibles · **objetivos** (hitos)
- **Políticas:** regulatoria (obligatoria) · consultiva (alerta) · informativa · **Estándar > baseline > guía > procedimiento**
- **SLA** con terceros · **NIST** (controles) e **ISO 27001** (dominios) · HIPAA, PCI DSS, GDPR, ITIL, COBIT
- **Riesgo:** SLE = AV×EF · ALE = SLE×ARO · **clasificación:** pública, interna, confidencial, restringida
> Narración: Para llevar al examen. Misión es la razón de ser; las metas son medibles; los objetivos son hitos. Las políticas pueden ser regulatorias, obligatorias; consultivas, que alertan; o informativas. Y la jerarquía es estándar, línea base, guía y procedimiento. El S L A es con terceros; N I S T es de controles e I S O veintisiete mil uno de dominios; y también H I P A A, P C I D S S, G D P R, I T I L y C O B I T. En riesgo: S L E es A V por E F, y A L E es S L E por A R O. Y la información se clasifica en pública, interna, confidencial y restringida.

## 09 - Continuidad del negocio (BCP) y recuperación ante desastres (DRP)
*Spec:* `specs/Seguridad - 09 - Continuidad del negocio (BCP) y recuperación ante desastres (DRP).json` · Fuente: diapositivas de clase

### Continuidad del negocio y recuperación ante desastres
*BCP, DRP y alta disponibilidad*
<sub>Seguridad · Tema 9</sub>
> Narración: En este video repasamos la continuidad del negocio, B C P, la recuperación ante desastres, D R P, y la alta disponibilidad, con failover, failback y split brain.

### BCP vs DRP
**BCP**
- **Continuidad del negocio**
- Mantener los procesos críticos operando durante un incidente
- Visión amplia: personas, procesos y tecnología
- Responde a cualquier suceso
**DRP**
- **Recuperación ante desastres**
- Restaurar los sistemas de T I tras el desastre
- Apunta a ==0 pérdida== de datos
- Es parte del B C P
> Narración: El B C P es el plan para que el negocio siga operando ante cualquier incidente, e incluye personas, procesos y tecnología. El D R P es la parte técnica: restaurar los sistemas después de un desastre, apuntando a cero pérdida de datos. El D R P forma parte del B C P.

### Métricas de recuperación
- RTO: `Tiempo máximo para restaurar el servicio` — Recovery Time Objective · ¿cuánto puede estar caído?
- RPO: `Pérdida máxima de datos aceptable (en tiempo)` — Recovery Point Objective · define cada cuánto se respalda
- MTD: `MTD ≥ RTO + WRT` — Maximum Tolerable Downtime · WRT = tiempo de verificar y reanudar
> Narración: El R T O es el tiempo máximo para restaurar el servicio. El R P O es la pérdida máxima de datos aceptable, medida en tiempo, y define cada cuánto se respalda. El M T D es el tiempo máximo tolerable de caída, y debe ser mayor o igual al R T O más el tiempo de verificar y reanudar.

### Sitios alternos
| Sitio | Equipo | Datos | Recuperación | Costo |
|---|---|---|---|---|
| Hot | Completo | Casi en tiempo real | Minutos u horas | Alto |
| Warm | Parcial | Respaldos recientes | Horas o días | Medio |
| Cold | Solo espacio | Ninguno | Días o semanas | Bajo |

*Nota:* A menor RTO, mayor costo
> Narración: Un sitio caliente tiene equipo completo y datos casi en tiempo real, recupera en minutos y es el más caro. El tibio tiene equipo parcial y respaldos recientes. El frío solo ofrece espacio y tarda días o semanas, pero cuesta poco. A menor R T O, mayor costo.

### Respaldos y automatización
- **Completo, incremental, diferencial**
- **Regla 3-2-1**: 3 copias, 2 medios, 1 fuera del sitio
- **Snapshots** virtuales para volver rápido
- Respaldar FW, proxy, SIEM, routers, switches, WAF
- **SNMP** y consola central: backups automáticos con push
> Narración: Hay respaldos completos, incrementales y diferenciales. La regla tres, dos, uno pide tres copias, en dos medios, una fuera del sitio. Los snapshots virtuales permiten volver rápido. También se respaldan firewall, proxy, S I E M, routers, switches y W A F; cada uno con su interfaz, por eso se automatiza con S N M P y una consola central que hace push, en lugar de ir uno por uno.

### Alta disponibilidad (HA)
| Modo | Funcionamiento | Licencias |
|---|---|---|
| Activo-activo | Ambos nodos trabajan | Se pagan las dos |
| Activo-pasivo | Uno espera; pasa config y cola | Se comparten |
| Pasivo-pasivo | No conocen la config del otro | Levantar manual |

*Nota:* HA = sin punto único de falla · cuesta el doble
> Narración: Alta disponibilidad significa no tener un punto único de falla, y cuesta el doble. En activo-activo ambos nodos trabajan y se pagan las dos licencias. En activo-pasivo uno espera y, si el activo falla, recibe la configuración y la cola; el ping confirma que la tarjeta de red está viva. En pasivo-pasivo los nodos no conocen la configuración del otro y se levanta manualmente.

### Failover, failback y split brain
1. **Falla el nodo activo**
2. **Failover: el rol pasa al otro nodo**
3. **Se repara el nodo primario**
4. **Failback: el rol regresa al primario**
5. **Split brain: ambos creen ser el activo**
> Narración: Si el nodo activo falla, ocurre el failover: el rol pasa al otro nodo. Cuando el primario se repara, el failback le devuelve el rol. El peor escenario es el split brain, donde ambos nodos creen ser el activo y comparten recursos.

### Quiz: Un plan que define el tiempo máximo para restaurar un servicio se mide con:
- a) RPO
- b) RTO
- c) MTD de red
- d) SNMP
**Correcta: b** — El R T O es el tiempo objetivo de recuperación del servicio.

### Quiz: Si se hace respaldo cada 4 horas, ¿qué se está definiendo?
- a) RTO de 4 horas
- b) Un sitio frío
- c) Un RPO de hasta 4 horas
- d) Failback
**Correcta: c** — El R P O es la pérdida máxima de datos en el tiempo, igual al intervalo de respaldo.

### Quiz: Ambos nodos creen ser el activo y comparten recursos. Esto se llama:
- a) Failover
- b) Failback
- c) Activo-activo
- d) Split brain
**Correcta: d** — Es el split brain, el escenario más peligroso de un cluster.

### Caso práctico
**Enunciado:** Un banco respalda su base de datos cada 6 horas. Su RTO es de 2 horas y el servidor principal falla a las 10:00. El último respaldo fue a las 06:00. El sitio alterno es caliente.
**Solución:**
- **RPO real**: 4 horas de datos perdidos (06:00 a 10:00)
- El respaldo cada 6 h permite hasta **6 h** de pérdida: RPO = 6 h
- **RTO**: el servicio debe volver antes de las **12:00**
- Sitio caliente: cumple el RTO de 2 h
- Para reducir pérdida: respaldos más frecuentes o replicación

### Resumen para el examen
- **BCP** = el negocio sigue; **DRP** = restaurar T I
- **RTO** tiempo de recuperación · **RPO** pérdida de datos
- Sitios: hot, warm, cold
- **HA**: activo-activo, activo-pasivo, pasivo-pasivo
- **Failover**, **failback**, **split brain**
> Narración: Para llevar al examen: B C P mantiene el negocio y D R P restaura T I. R T O es tiempo de recuperación y R P O es pérdida de datos. Hay sitios caliente, tibio y frío. La alta disponibilidad puede ser activo-activo, activo-pasivo o pasivo-pasivo, con failover, failback y el riesgo de split brain.

## 10 - Temas de investigación: Deep Web, Silk Road y Blockchain
*Spec:* `specs/Seguridad - 10 - Temas de investigación: Deep Web, Silk Road y Blockchain.json` · **Aviso:** Basado en las guías de investigación del curso y en conocimiento general

### Deep Web, Silk Road y Blockchain
*Anonimato, mercados ocultos y registros distribuidos*
<sub>Seguridad · Tema 10</sub>
> Narración: En este video repasamos los tres temas de investigación del curso: la Deep Web y Tor, el caso de Silk Road, y la tecnología Blockchain con sus riesgos de seguridad.

### Capas de internet
| Capa | Qué es | Ejemplo |
|---|---|---|
| Surface web | Indexada por buscadores | Wikipedia, noticias |
| Deep web | No indexada; requiere acceso | Correo, banca, intranets |
| Dark web | Redes ocultas con software especial | Sitios .onion en Tor |

*Nota:* Deep web no es lo mismo que dark web
> Narración: La web superficial es lo que indexan los buscadores. La deep web es todo lo que no está indexado y requiere credenciales, como el correo o la banca en línea. La dark web es una parte de la deep web, accesible con software especial, como los sitios punto onion de Tor. Deep web no es lo mismo que dark web.

### Tor: enrutamiento cebolla
**Cliente → Guard → Middle → Exit → Destino**
- **Cliente**: Cifra en 3 capas
- **Guard**: Conoce tu IP
- **Middle**: No conoce a nadie
- **Exit**: Ve el destino
- **Destino**: Ve la IP del exit
*Cada nodo quita una capa de cifrado y solo conoce al anterior y al siguiente*
> Narración: Tor cifra el mensaje en tres capas, como una cebolla. El nodo de entrada conoce tu dirección I P. El nodo intermedio no conoce ni al origen ni al destino. El nodo de salida ve el destino, y el destino solo ve la I P del nodo de salida. Cada nodo quita una capa y solo conoce al anterior y al siguiente.

### Silk Road (2011–2013)
- Mercado negro en Tor, pagos en **Bitcoin**
- Fundado por **Ross Ulbricht** (“Dread Pirate Roberts”)
- Usaba **escrow** y reputación de vendedores
- Cerrado por el **FBI en octubre de 2013**
- Condenado a cadena perpetua en 2015
> Narración: Silk Road fue un mercado negro en Tor que operó de 2011 a 2013 y aceptaba pagos en Bitcoin. Lo creó Ross Ulbricht, conocido como Dread Pirate Roberts. Usaba un sistema de depósito en garantía y reputación de vendedores. El F B I lo cerró en octubre de 2013 y Ulbricht fue condenado a cadena perpetua en 2015.

### Cómo lo encontraron
| Error | Consecuencia |
|---|---|
| Publicó con su correo real en un foro | Vinculó su identidad al sitio |
| Pregunta técnica con el mismo correo | Se relacionó con el código del sitio |
| Fuga de la I P del servidor | Se ubicó la infraestructura |
| Compras con su identidad | Se rastreó el flujo del dinero |

*Nota:* El fallo fue operacional, no del cifrado de Tor
> Narración: A Ulbricht no lo descubrieron rompiendo Tor. Publicó con su correo real en un foro, hizo una pregunta técnica con el mismo correo, hubo una fuga de la I P del servidor y se rastreó el flujo del dinero. El fallo fue operacional, no del cifrado de Tor.

### Cómo funciona Blockchain
1. **Se crea una transacción**
2. **Los nodos la validan**
3. **Se agrupa en un bloque con hash**
4. **Minado: prueba de trabajo**
5. **El bloque se enlaza al anterior**
> Narración: Se crea una transacción y los nodos la validan. Luego se agrupa en un bloque con un hash. Mediante la prueba de trabajo, los mineros compiten por cerrarlo, y finalmente el bloque se enlaza al anterior mediante su hash, lo que vuelve el registro inmutable.

### Bitcoin vs Ethereum
**Bitcoin**
- Creado por **Satoshi Nakamoto** (2008–2009)
- Moneda digital descentralizada
- Prueba de trabajo
- Sin intermediarios bancarios
**Ethereum**
- Propuesto por **Vitalik Buterin** (2015)
- Soporta **smart contracts**
- Código que se ejecuta solo
- Ataque a The DAO en 2016
> Narración: Bitcoin lo creó Satoshi Nakamoto entre 2008 y 2009: una moneda digital descentralizada, con prueba de trabajo y sin bancos. Ethereum lo propuso Vitalik Buterin en 2015 y soporta smart contracts, código que se ejecuta solo. En 2016 sufrió el ataque a The DAO, por una falla en el código del contrato.

### Riesgos y hacks
| Ataque | Descripción |
|---|---|
| Phishing | Roba la frase semilla o clave privada |
| Ataque del 51% | Controlar la mayoría del poder de cálculo |
| Falla en smart contract | Error de código explotado (The DAO) |
| Hack a exchanges | Robo de fondos custodiados (Mt. Gox) |

*Nota:* Quien tiene la clave privada controla los fondos
> Narración: Los ataques más comunes son el phishing para robar la clave privada, el ataque del cincuenta y uno por ciento, fallas de código en los smart contracts y el hackeo a casas de cambio, como Mt. Gox. Quien tiene la clave privada controla los fondos.

### Quiz: La parte de internet no indexada por buscadores, como el correo o la banca en línea, se llama:
- a) Dark web
- b) Deep web
- c) Surface web
- d) Red Tor
**Correcta: b** — Es la deep web; la dark web es solo una parte de ella.

### Quiz: En Tor, ¿qué nodo conoce la dirección I P real del cliente?
- a) Exit
- b) Middle
- c) Guard
- d) Destino
**Correcta: c** — El nodo de entrada, o guard, es el único que conoce la I P del cliente.

### Quiz: ¿Cómo fue identificado el administrador de Silk Road?
- a) Rompieron el cifrado de Tor
- b) Un fallo de Bitcoin
- c) Un virus en el navegador
- d) Por errores operacionales como usar su correo real
**Correcta: d** — Fue por errores operacionales, no por vulnerar Tor.

### Caso práctico
**Enunciado:** Una empresa quiere registrar contratos de forma que nadie pueda alterarlos después. Usa una blockchain donde un atacante controla el 55% del poder de cálculo. ¿Qué riesgo existe y qué debería hacer la empresa?
**Solución:**
- **Riesgo**: ataque del **51%**, puede reescribir bloques recientes
- Podría hacer doble gasto o revertir transacciones
- Mitigar: red más grande y descentralizada
- Esperar más **confirmaciones** antes de dar por válido un registro
- Auditar los smart contracts y proteger las claves privadas

### Resumen para el examen
- **Deep web** ≠ **dark web**
- **Tor**: 3 capas, guard, middle, exit
- **Silk Road**: caído por errores operacionales
- **Blockchain**: bloques enlazados por hash
- Riesgos: phishing, 51%, smart contracts
> Narración: Para llevar al examen: la deep web no es la dark web. Tor usa tres capas con nodos guard, middle y exit. Silk Road cayó por errores operacionales. Blockchain enlaza bloques mediante hashes, y sus riesgos son el phishing, el ataque del cincuenta y uno por ciento y las fallas en los smart contracts.


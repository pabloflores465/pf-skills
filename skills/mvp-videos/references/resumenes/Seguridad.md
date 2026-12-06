<!-- hash: ea29ff595a57 -->
# Seguridad — resumen

## 01 - Introducción a la seguridad informática y la tríada CIA
**Conceptos clave**
- Seguridad: que la funcionalidad no se vea afectada y que nada ni nadie resulte comprometido en una transacción o envío de datos. Referencia: Verizon DBIR.
- Tríada CIA: Confidencialidad (solo autorizados; control: cifrado, control de acceso), Integridad (sin alteración no autorizada; control: hash, firmas, control de versiones), Disponibilidad (accesible cuando se necesita; amenazas DoS, ransomware, fallas; control: redundancia, respaldos, DRP).
- Estados de los datos: en reposo en origen (cifrado de disco, control de acceso), en tránsito (TLS, VPN), en reposo en destino (mismos controles que en origen).
- La seguridad se agregó después, no en el diseño inicial; preguntas clave: quién (autenticación), qué y cuándo (control de acceso), aislamiento de procesos.

**Reglas para el producto**
- Clasifica cada amenaza del producto por pilar CIA y asigna al menos un control a cada pilar.
- Cifra los datos sensibles en reposo (BD/disco) y en tránsito (TLS) en todo el recorrido, incluido el destino.
- Diseña la seguridad desde el inicio (autenticación, control de acceso y aislamiento), no como agregado posterior.

**Artefactos sugeridos**
- Tabla incidente → pilar CIA → control.
- Diagrama del flujo de datos marcando los tres estados (reposo origen, tránsito, reposo destino) y su control.

## 02 - Seguridad en el desarrollo de software y ataques web
**Conceptos clave**
- Aplicaciones distribuidas: integridad del software (no confiar en datos del cliente; caso GPS falso en Pokémon Go), integridad de datos (precio/saldo no modificado), control de acceso (sesión expirada, cambio de contraseña, último acceso).
- Gestión remota KVM (iDRAC, iLO, IMM) accesible por IP: debe estar protegida y segmentada.
- CVE (CVE-AAAA-NNNN, identificador público), CVSS (gravedad 0–10), 0-day (sin parche); antivirus por firma no detecta 0-day: heurística, parches y monitoreo. Pentesting = prueba autorizada.
- SQL Injection → consultas parametrizadas, validación, mínimo privilegio. XSS (reflejado, almacenado, DOM) → codificar la salida, validar entradas, CSP. CSRF → tokens anti-CSRF, cookies SameSite.
- OWASP Top 10 (2021): A01 Control de acceso roto, A02 Fallas criptográficas, A03 Inyección, A04 Diseño inseguro, A05 Configuración incorrecta, A06 Componentes vulnerables/obsoletos, A07 Fallas de identificación y autenticación, A08 Fallas de integridad de software y datos, A09 Fallas de registro y monitoreo, A10 SSRF.

**Reglas para el producto**
- Toda consulta SQL con parámetros (prepared statements); prohibido concatenar entrada del usuario.
- El usuario de BD de la app opera con mínimo privilegio.
- Codifica toda salida que renderice contenido de usuario y define una cabecera CSP.
- Toda acción que cambia estado en sesión web exige token anti-CSRF y cookies con SameSite.
- Valida en el servidor todo dato del cliente (precios, saldos, ubicación); nunca confíes en el cliente.
- Las sesiones expiran; registra último acceso y permite cambio de contraseña.
- Revisa el producto contra las 10 categorías OWASP 2021 antes de publicar; monitorea CVE de dependencias.

**Artefactos sugeridos**
- Checklist OWASP Top 10 por funcionalidad.
- Pruebas de SQLi y XSS almacenado sobre login y formularios (p. ej. foro/comentarios).

## 03 - Control de acceso
**Conceptos clave**
- Permitir/denegar a un sujeto el uso de un objeto: quién, qué y cuándo; objetivo: reducir riesgo.
- Tipos: preventivo, detectivo (logs, cámaras), correctivo (mitiga temporalmente, p. ej. bloquear usuario), disuasivo, recuperación (respaldos; afecta disponibilidad), compensatorio.
- AAA: identificación, autenticación, autorización (whitelist/blacklist, por usuario o rol), auditoría (accountability, evidencia legal).
- Categorías: administrativo, técnico (LDAP, cifrado, firewalls), físico; SLA para exigir control físico a un proveedor.
- Factores: algo que sé, algo que tengo, algo que soy; más factores = más seguridad; SSO.
- Modelos: DAC (dueño, rwx), MAC (etiquetas de clasificación), RBAC (roles), ABAC (atributos: usuario, recurso, hora, ubicación). Linux r=4, w=2, x=1 (640 = rw-r-----, 750 = rwxr-x---).

**Reglas para el producto**
- Implementa identificación, autenticación, autorización y auditoría como servicios separados.
- Asigna permisos por rol (RBAC) o atributos (ABAC), nunca usuario a usuario ad hoc.
- Ofrece MFA (algo que sé + algo que tengo) al menos para cuentas privilegiadas.
- Registra en bitácora toda acción relevante con sujeto, objeto y hora.
- Ante compromiso, bloquea la cuenta (correctivo) y documenta el control de recuperación.

**Artefactos sugeridos**
- Matriz rol × recurso × acción (RBAC).
- Tabla de controles por tipo (preventivo, detectivo, correctivo…) del producto.
- Cálculo de permisos octales para archivos/servidores.

## 04 - Seguridad en redes I: OSI-TCP-IP y Wi-Fi (WEP-WPA2)
**Conceptos clave**
- OSI 7 capas ↔ TCP/IP 4 capas; puertos en transporte (capa 4), IP/ICMP en red (capa 3); base del troubleshooting.
- Paquete: puerto destino (80, 443, 22…), flags TCP (SYN), TTL (saltos; usado por traceroute), ICMP (ping).
- El cifrado no es obligatorio en la red base → TLS, VPN, IPsec.
- WEP: RC4, IV de 24 bits (2²⁴ = 16 777 216; a 1 000 paq/s se agota en ≈ 4,7 h), CRC-32: roto. WPA: RC4+TKIP, obsoleto. WPA2 (802.11i): AES-CCMP, PSK o Enterprise 802.1X, 4-way handshake. WPA3: SAE, AES 128/192, resiste diccionario offline.
- Debilidades: clave PSK débil cae por diccionario offline; WPS con PIN; evil twin.

**Reglas para el producto**
- Todo tráfico de la aplicación viaja cifrado (TLS); nunca se asume la red como segura.
- Redes del entorno: WPA3 o WPA2-AES con clave larga y única; WEP y WPS deshabilitados; 802.1X en empresa.
- Segmenta la red de invitados y monitorea puntos de acceso no autorizados.

**Artefactos sugeridos**
- Tabla de puertos/servicios expuestos por capa.
- Cálculo de agotamiento de IV / espacio de claves.

## 05 - Seguridad en redes II: dispositivos de defensa y ataques
**Conceptos clave**
- Topología: Internet → Router → Firewall/WAF/IPS → Reverse proxy/balanceador → Switch → servidores (WebApps + RASP, BD); SIEM recibe logs de todos; defensa en profundidad.
- Firewall (iptables), NGFW (inspección profunda, apps, IPS), forward proxy (oculta al cliente), reverse proxy (enmascara tecnología, IP y versión de BD), balanceador (alta disponibilidad).
- WAF (HTTP/HTTPS capa 7: SQLi, XSS), DBF (consultas SQL anómalas), RASP (dentro de la app), IDS detecta/IPS bloquea, SIEM centraliza y correlaciona, anti-DDoS (Arbor).
- Ataques: DoS/DDoS (anti-DDoS, límites de tasa, balanceo), IP spoofing (filtrado ingreso/egreso BCP 38), MITM (TLS, DAI, VPN), diccionario y fuerza bruta (claves largas, bloqueo, MFA). 26⁶ = 308 915 776 vs diccionario de 10 000.

**Reglas para el producto**
- Publica la aplicación detrás de reverse proxy/balanceador; no expongas tecnología, IP ni versión de BD.
- Coloca un WAF delante de la app web.
- Aplica límites de tasa (rate limiting) en endpoints públicos y de login.
- Bloquea la cuenta tras intentos fallidos y exige claves largas + MFA contra diccionario/fuerza bruta.
- Envía los logs de todos los componentes a un sistema central (SIEM) con correlación.

**Artefactos sugeridos**
- Diagrama de red con ubicación de cada dispositivo de defensa.
- Cálculo de espacio de claves (fuerza bruta vs diccionario).

## 06 - Criptografía y PKI
**Conceptos clave**
- Simétrico (AES, 3DES, ChaCha20; n(n−1)/2 claves), asimétrico (RSA, ECC, Diffie-Hellman; n pares), hash (SHA-256; MD5 y SHA-1 rotos), firma digital (privada firma, pública verifica; autenticidad y no repudio). Principio de Kerckhoffs.
- TLS híbrido: certificado del servidor → validación (cadena, fechas, dominio) → clave de sesión (asimétrico/DH) → datos con AES.
- PKI: CA firma, RA verifica identidad, X.509, CRL/OCSP (revocación), cadena raíz → intermedia → final.
- Certificados: simple, múltiple (SAN), wildcard (*.dominio, un nivel); validación DV/OV/EV. Ciclo de claves: generar, distribuir, almacenar (HSM), rotar, revocar, destruir.
- Ataques: fuerza bruta (AES-256), diccionario/rainbow tables (salt + hash lento bcrypt), MITM (validar cadena, HSTS), colisión (no MD5/SHA-1), implementación (parches, librerías probadas).

**Reglas para el producto**
- Contraseñas almacenadas con hash lento con sal (bcrypt); nunca MD5/SHA-1 ni texto plano.
- Usa librerías criptográficas probadas; no inventes algoritmos ni dependas de ocultarlos.
- HTTPS con certificado válido de CA (SAN o wildcard según dominios) y cabecera HSTS.
- Datos sensibles cifrados con AES (preferible AES-256).
- Define procedimiento de rotación y revocación de claves/certificados; guarda claves fuera del código (HSM o gestor de secretos).

**Artefactos sugeridos**
- Inventario de certificados (dominios, tipo, vencimiento).
- Cálculo de número de claves simétricas vs asimétricas.
- Diagrama del handshake TLS.

## 07 - Arquitectura y diseño seguro: modelos y hardening
**Conceptos clave**
- Despliegue: nube pública SaaS/PaaS (parcheo, SLA), privada IaaS (uso exclusivo), híbrida (alta disponibilidad), local (responsable de todo); decisión por datos, costo, cumplimiento y control.
- Air gap: aislado físicamente (0 cerrado/1 abierto); anillos 0 (crítico) → 1 (datos) → 2 (apps/usuarios) → DMZ → Internet.
- Defensa en profundidad: varias capas, combinar al menos dos controles; perímetro (firewall, WAF, IPS), red (segmentación, VLAN, DMZ), datos (cripto, DBF), personas (MFA, mínimo privilegio, auditoría).
- Hardening: auditar componentes, eliminar lo innecesario, cerrar puertos (iptables), cambiar credenciales de fábrica y quitar cuentas sobrantes, permisos mínimos y parches.
- Caso: cerrar 23 (Telnet) y 3306 (BD), restringir 22 a IPs de gestión, 80/443 con redirección a HTTPS.

**Reglas para el producto**
- Justifica el modelo de despliegue (pública/privada/híbrida/local) según datos, costo y cumplimiento.
- La BD nunca expuesta a Internet (puerto 3306 cerrado públicamente); SSH solo desde IPs de gestión; HTTP redirige a HTTPS.
- Ningún entorno con credenciales por defecto; cuentas no usadas eliminadas.
- Servicios públicos en DMZ separada de datos internos.
- Combina al menos dos capas de control para cada activo expuesto.

**Artefactos sugeridos**
- Diagrama de anillos/zonas con DMZ.
- Checklist de hardening por servidor (puertos, cuentas, parches).

## 08 - Gobernanza, políticas y cumplimiento
**Conceptos clave**
- Misión, metas (medibles y realistas), objetivos (hitos); activos con valor que se deprecia; proteger según valor.
- Políticas: regulatoria (obligatoria con penalización), consultiva, informativa. Jerarquía: política → estándar → línea base → guía (no obligatoria) → procedimiento.
- SLA: fija desempeño y reacción mínimos de un tercero. RSE no es estándar.
- Marcos: NIST SP 800-53 (controles), ISO/IEC 27001 (dominios), HIPAA (salud), PCI DSS (tarjetas), GDPR (datos personales UE), ITIL, COBIT.
- Riesgo: SLE = AV × EF; ALE = SLE × ARO; respuestas: mitigar, transferir, aceptar, evitar; un control vale si cuesta menos que la pérdida evitada (ej. 100 000 × 0,4 = 40 000; × 0,5 = 20 000/año > control de 8 000).
- Clasificación: pública, interna, confidencial, restringida/secreta; el dueño del dato clasifica.

**Reglas para el producto**
- Clasifica cada dato del producto (pública/interna/confidencial/restringida) y aplica cifrado + control estricto a lo restringido.
- Identifica la normativa aplicable (PCI DSS si hay tarjetas, GDPR si hay datos personales de la UE, HIPAA si hay salud).
- Todo proveedor tercero con SLA que fije desempeño y tiempo de reacción mínimos.
- Justifica cada control con ALE: costo anual del control < ALE evitada.

**Artefactos sugeridos**
- Tabla de clasificación de datos.
- Cálculo SLE/ALE por riesgo principal.
- Matriz de cumplimiento normativo.

## 09 - Continuidad del negocio (BCP) y recuperación ante desastres (DRP)
**Conceptos clave**
- BCP: el negocio sigue (personas, procesos, tecnología); DRP: restaurar TI, parte del BCP, apunta a 0 pérdida.
- RTO (tiempo máximo de restauración), RPO (pérdida máxima de datos en tiempo = intervalo de respaldo), MTD ≥ RTO + WRT.
- Sitios hot (minutos/horas, alto costo), warm (horas/días), cold (días/semanas, bajo); a menor RTO, mayor costo.
- Respaldos completo/incremental/diferencial; regla 3-2-1; snapshots; respaldar FW, proxy, SIEM, routers, WAF; automatizar con SNMP y consola central.
- HA sin punto único de falla (cuesta el doble): activo-activo, activo-pasivo, pasivo-pasivo; failover, failback, split brain.

**Reglas para el producto**
- Define RTO y RPO numéricos para el producto y verifica que MTD ≥ RTO + WRT.
- Frecuencia de respaldo ≤ RPO definido.
- Respaldos con regla 3-2-1 (3 copias, 2 medios, 1 fuera del sitio), automatizados.
- Elimina puntos únicos de falla en componentes críticos y define el modo de HA y la prevención de split brain.
- Documenta procedimientos de failover y failback.

**Artefactos sugeridos**
- Tabla RTO/RPO/MTD por servicio.
- Cálculo de pérdida real de datos ante falla (ej. respaldo 06:00, falla 10:00 → 4 h).
- Diagrama de HA con failover.

## 10 - Temas de investigación: Deep Web, Silk Road y Blockchain (fuente: conocimiento general)
**Conceptos clave**
- Surface web, deep web (no indexada, requiere acceso), dark web (.onion en Tor); deep ≠ dark.
- Tor: 3 capas; guard conoce la IP del cliente, middle no conoce a nadie, exit ve el destino.
- Silk Road (2011–2013): cayó por errores operacionales (correo real, fuga de IP del servidor), no por romper Tor.
- Blockchain: transacción → validación → bloque con hash → prueba de trabajo → enlace al anterior (inmutable). Bitcoin (Nakamoto, 2008–2009), Ethereum (Buterin, 2015, smart contracts; The DAO 2016).
- Riesgos: phishing de clave privada/frase semilla, ataque del 51 %, fallas en smart contracts, hack a exchanges (Mt. Gox).

**Reglas para el producto**
- Evita fugas operacionales: no expongas la IP de origen del servidor ni vincules identidades personales a la infraestructura.
- Si se usa blockchain: espera varias confirmaciones antes de dar un registro por válido, audita los smart contracts y protege las claves privadas.

**Artefactos sugeridos**
- Análisis de riesgo de una blockchain (control del poder de cálculo, confirmaciones).

## Aplicación al MVP
1. Consultas SQL siempre parametrizadas, usuario de BD con mínimo privilegio y validación en servidor de todo dato del cliente (OWASP A03).
2. Contraseñas con hash lento con sal (bcrypt), MFA para cuentas privilegiadas, bloqueo tras intentos fallidos y rate limiting en login.
3. TLS en todo el tráfico con certificado válido + HSTS; datos sensibles cifrados en reposo.
4. Autorización por roles (matriz RBAC) y bitácora de auditoría de acciones relevantes (OWASP A01, A09).
5. Codificación de salida + CSP contra XSS; tokens anti-CSRF y cookies SameSite.
6. Hardening del despliegue: sin credenciales por defecto, BD no expuesta, solo 80/443 públicos, app detrás de reverse proxy/WAF.
7. RTO y RPO definidos, respaldos automáticos 3-2-1 con frecuencia ≤ RPO y prueba de restauración.
8. Clasificación de datos y verificación de normativa aplicable (GDPR, PCI DSS) antes de manejar datos personales o pagos.
9. Revisión de dependencias contra CVE y checklist OWASP Top 10 2021 antes de cada release.

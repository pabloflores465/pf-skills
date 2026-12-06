<!-- hash: 6018c3350360 -->
# Tecnología IP — resumen

Todos los videos de este curso se basan en el programa y en conocimiento general, sin diapositivas de clase.

## 01 - Introducción a TCP-IP y protocolos por capas
(fuente: conocimiento general)

**Conceptos clave**
- TCP/IP tiene 4 capas y OSI tiene 7. Equivalencias: Aplicación (= aplicación, presentación y sesión de OSI: HTTP, HTTPS, DNS, FTP, SMTP); Transporte (TCP, UDP); Internet (= red de OSI: IP, ICMP, ARP*); Acceso a red (= enlace y física: Ethernet, Wi-Fi). ARP suele ubicarse entre Internet y acceso a red.
- IP es de capa de red, sin conexión y de mejor esfuerzo. Se define en la RFC 791 (antecedente: RFC 760). Las RFC las publica el IETF. IP no garantiza entrega, orden ni ausencia de duplicados; eso lo resuelve TCP.
- Encapsulación: datos (aplicación) → segmento TCP o datagrama UDP (agrega puertos) → paquete (agrega IP) → trama (agrega MAC) → bits.
- TCP: orientado a conexión (saludo de 3 pasos), confiable (confirma, retransmite y ordena), control de flujo y congestión. Se usa en web, correo y archivos.
- UDP: sin conexión, sin confirmaciones, menor retardo y menos cabecera. Se usa en DNS, voz, video y juegos.
- `MSS = MTU − cabecera IP (20) − cabecera TCP (20)`. Con Ethernet: MTU 1 500 → MSS 1 460.

**Reglas aplicables a un producto de software**
- Elige el transporte de cada canal según lo que necesita: TCP cuando importan la entrega y el orden (API, archivos), UDP cuando importa más la latencia que la pérdida (voz, video, consultas cortas). Documenta la elección por canal.
- Calcula el número de segmentos de los envíos grandes con el MSS (MTU − 40 bytes), no con el MTU.

**Artefactos sugeridos**
- Tabla TCP/IP ↔ OSI con los protocolos que usa el producto.
- Diagrama de encapsulación (datos → segmento → paquete → trama → bits).
- Cálculo: 4 000 B ÷ 1 460 = 2,74 → 3 segmentos (1 460 + 1 460 + 1 080).

## 02 - Capas física, IP y TCP; NIC y router
(fuente: conocimiento general)

**Conceptos clave**
- La capa física transmite bits por cobre, fibra o radio. La NIC trabaja entre la capa física y la de enlace.
- La MAC tiene 48 bits (6 bytes en hexadecimal, p. ej. 00:1A:2B:3C:4D:5E). Los primeros 24 bits son el OUI, que identifica al fabricante.
- Campos de la cabecera IPv4: Versión (4 bits, valor 4); TTL (8 bits, baja 1 por router y el paquete se descarta al llegar a 0); Protocolo (8 bits: 6 = TCP, 17 = UDP, 1 = ICMP); IP de origen y de destino (32 bits cada una); campos de fragmentación (identificación, banderas, desplazamiento) para cuando se supera el MTU. La cabecera mínima mide 20 bytes.
- El router: (1) extrae el paquete y lee la IP destino; (2) elige en la tabla de rutas la coincidencia de prefijo más larga; (3) decrementa el TTL y, si llega a 0, descarta y envía ICMP; (4) reenvía con una nueva trama hacia la MAC del siguiente salto.
- Saludo de 3 vías: SYN (cliente, con su número de secuencia inicial) → SYN-ACK (servidor) → ACK (cliente).
- TCP usa secuencia y ACK, retransmisión, control de flujo (ventana) y de congestión. La cabecera UDP mide 8 bytes; UDP tolera la pérdida, pero no el retraso.
- Fragmentación: carga útil = 4 000 − 20 = 3 980 B; cada fragmento lleva 1 480 B → 1 480 + 1 480 + 1 020 = 3 fragmentos.

**Reglas aplicables a un producto de software**
- Cuando el producto o su infraestructura definan rutas, incluye una ruta por defecto (0.0.0.0/0) y resuelve con el prefijo más largo.
- Las conexiones del producto que exijan entrega confiable usan TCP. Lo que es sensible al retardo y tolera la pérdida usa UDP.

**Artefactos sugeridos**
- Diagrama de secuencia del saludo SYN / SYN-ACK / ACK.
- Ejercicio de tabla de rutas: 10.5.4.3 → 10.0.0.0/8 (R2); 8.8.8.8 → 0.0.0.0/0 (ISP).
- Cálculo de TTL (64 − 5 = 59) y de fragmentos.

## 03 - Direccionamiento IP y segmentación (subnetting)
(fuente: conocimiento general)

**Conceptos clave**
- Una IPv4 tiene 32 bits en 4 octetos, con una parte de red y otra de host. La máscara indica los bits de red (/24 = 255.255.255.0). Notación CIDR: dirección/prefijo.
- Fórmulas: hosts útiles = `2^h − 2` (se restan la dirección de red y la de broadcast); subredes = `2^n` (n = bits prestados); tamaño de bloque = `256 − octeto de la máscara` (máscara …192 → bloques de 64).
- Prefijos: /24 = 254 hosts, /25 = 126, /26 = 62, /27 = 30, /28 = 14, /30 = 2 (enlace punto a punto). Cada bit más de prefijo divide las direcciones a la mitad.
- Direcciones privadas (RFC 1918): 10.0.0.0/8, 172.16.0.0/12 (172.16 a 172.31) y 192.168.0.0/16. No se enrutan en Internet y salen por NAT. Especiales: 127.0.0.0/8 (loopback) y 169.254.0.0/16 (APIPA).
- VLSM: (1) ordena las subredes de mayor a menor; (2) elige el prefijo mínimo que cubra los hosts; (3) asigna bloques consecutivos sin solaparlos; (4) calcula la red, el rango útil y el broadcast de cada una.

**Reglas aplicables a un producto de software**
- Las redes internas del despliegue usan rangos RFC 1918, y cada subred tiene un plan VLSM documentado, sin bloques que se solapen.
- Si el producto valida o clasifica IP, trata como privadas exactamente 10/8, 172.16/12 y 192.168/16, y aparte loopback (127/8) y APIPA (169.254/16).

**Artefactos sugeridos**
- Tabla de direccionamiento con red, prefijo, rango útil y broadcast de cada subred.
- Cálculo VLSM sobre 192.168.10.0/24: .0/25 (100 hosts), .128/26 (50), .192/27 (20), .224/30 (2). La subred de 100 hosts tiene el rango útil .1–.126 y el broadcast .127.

## 04 - Seguridad en redes IP: ACL, VLAN y VPN
(fuente: conocimiento general)

**Conceptos clave**
- ACL estándar: filtra solo por IP de origen, se numera 1–99 (y 1300–1999) y se coloca cerca del destino.
- ACL extendida: filtra por origen, destino, protocolo y puerto, se numera 100–199 (y 2000–2699) y se coloca cerca del origen.
- Funcionamiento: se evalúa de arriba hacia abajo y gana la primera coincidencia; al final hay un deny implícito (deny any); se aplica por interfaz y sentido (in/out); usa máscara wildcard (/24 → 0.0.0.255; un solo equipo: `host`). Las reglas más específicas van primero.
- Ejemplo: `access-list 101 permit tcp 192.168.10.0 0.0.0.255 any eq 80` / `eq 443` y luego `ip access-group 101 in`.
- VLAN: varias redes lógicas sobre un switch físico, cada una con su propio dominio de broadcast. Para pasar de una VLAN a otra hace falta un router o un switch de capa 3. Un puerto de acceso lleva una VLAN sin etiqueta; un trunk lleva varias. 802.1Q añade una etiqueta de 4 bytes con un VID de 12 bits → 4 094 VLAN utilizables.
- VPN site-to-site: une dos redes con un túnel permanente y no requiere instalar nada en los equipos. VPN de acceso remoto: un usuario se conecta bajo demanda con un cliente VPN o desde el navegador. El túnel aporta confidencialidad e integridad sobre una red pública.

**Reglas aplicables a un producto de software**
- Las reglas de acceso de red del despliegue (security groups o ACL) terminan en denegar todo, y solo permiten de forma explícita los puertos necesarios (p. ej. 80 y 443).
- Ordena las reglas de filtrado de la más específica a la más general, porque gana la primera coincidencia.
- Separa los segmentos (p. ej. por función o entorno) en redes distintas y controla el tráfico entre ellos con reglas explícitas.
- El acceso administrativo remoto a la infraestructura pasa por una VPN, no por exposición directa.

**Artefactos sugeridos**
- Tabla de reglas ACL con línea, efecto, interfaz y sentido.
- Diagrama de VLAN y trunk 802.1Q.
- Ejercicio: `deny tcp 192.168.10.0 0.0.0.255 host 10.0.0.5 eq 23` seguido de `permit ip any any`, como ACL extendida en la interfaz de Ventas, sentido in.

## 05 - Criptografía en redes, protocolos seguros y cortafuegos
(fuente: conocimiento general)

**Conceptos clave**
- Servicios de seguridad: confidencialidad (cifrado), integridad (hash, HMAC), autenticación (certificados, firma, contraseñas) y no repudio (firma digital). Se complementan con la disponibilidad.
- Cifrado simétrico (AES): una sola clave compartida, muy rápido, bloques de 128 bits y claves de 128, 192 o 256 bits. Su problema es distribuir la clave.
- Cifrado asimétrico (RSA): par de claves pública y privada, más lento; se usa para intercambiar claves y para firmar. Se cifra con la clave pública del destinatario. Se firma con la privada y se verifica con la pública.
- Hash: resumen de tamaño fijo, unidireccional y con efecto avalancha. SHA-256 produce 256 bits. MD5 y SHA-1 ya no son seguros.
- Protocolos: TLS/HTTPS en el puerto 443 (autentica al servidor con un certificado y negocia una clave de sesión); SSH en el 22 (reemplaza a Telnet); IPsec en la capa de red (AH = integridad y autenticación; ESP = cifrado e integridad; modo transporte = protege solo la carga útil; modo túnel = encapsula el paquete completo y es el que usan las VPN).
- Firewall: filtrado de paquetes (sin estado, rápido y limitado); stateful (sigue cada conexión); proxy o de aplicación (inspecciona la capa 7, más seguro y más lento). La DMZ es una zona intermedia para los servidores públicos. Esquema típico: Internet → firewall → DMZ → firewall → red interna.
- Número de claves: simétricas = `n(n−1)/2` (10 personas → 45); asimétricas = n pares (10 pares, 20 claves).

**Reglas aplicables a un producto de software**
- Todo el tráfico externo va por HTTPS/TLS en el puerto 443 con certificado válido. No expongas protocolos en claro.
- No uses MD5 ni SHA-1 para integridad ni seguridad. Usa SHA-256 o un algoritmo superior, y HMAC cuando haga falta autenticar el mensaje.
- Cifra los datos voluminosos con AES (clave de 128, 192 o 256 bits). Reserva el cifrado asimétrico para intercambiar claves y para las firmas.
- La administración remota de los servidores se hace por SSH (22). Telnet queda prohibido.
- Los servicios públicos van en una DMZ o en una subred pública separada, y la base de datos y los servicios internos no son accesibles desde Internet.
- Las acciones que requieran no repudio llevan firma digital.

**Artefactos sugeridos**
- Tabla que relacione cada servicio de seguridad con el mecanismo que lo cubre en el producto.
- Diagrama Internet → firewall → DMZ → firewall → red interna.
- Cálculo de claves con n(n−1)/2 frente a n pares.

## 06 - Ataques comunes en redes IP
(fuente: conocimiento general)

**Conceptos clave**
- Sniffer: captura tráfico con la NIC en modo promiscuo y expone lo que viaja en claro (HTTP, FTP, Telnet, SMTP). Wireshark y tcpdump son herramientas legítimas de diagnóstico. Es un ataque pasivo y difícil de detectar.
- IP spoofing: falsifica la IP de origen. Es la base de los DoS por reflexión y funciona mejor sobre UDP que sobre TCP.
- ARP spoofing / MITM: ARP no autentica las respuestas, así que el atacante asocia su MAC a la IP del gateway y puede leer o modificar el tráfico antes de reenviarlo.
- DoS (un origen agota recursos); DDoS (muchos orígenes, botnet); SYN flood (llena la tabla de conexiones semiabiertas); amplificación o reflexión (consultas pequeñas a DNS o NTP con la IP de la víctima). `Factor de amplificación = tamaño de la respuesta ÷ tamaño de la consulta`.
- Contramedidas:
  - Sniffers: cifrar (TLS, SSH, IPsec), usar switches en lugar de hubs, 802.1X.
  - IP spoofing: filtrado de ingreso y egreso (BCP 38), uRPF, ACL anti-spoofing.
  - ARP spoofing / MITM: Dynamic ARP Inspection, DHCP snooping, VLAN, cifrado.
  - DoS: SYN cookies, límites de tasa, servicios anti-DDoS.
  - Detección: el IDS detecta y alerta; el IPS está en línea y bloquea.
  - Además: segmentación, parches y mínimo privilegio.

**Reglas aplicables a un producto de software**
- Ningún dato sensible viaja en claro. Todo canal (web, archivos, administración) va cifrado: HTTPS, SFTP, SSH.
- Los endpoints públicos tienen límites de tasa por cliente o por IP, y el servicio queda detrás de una protección anti-DDoS.
- No expongas resolvers DNS abiertos ni servicios UDP que amplifiquen respuestas.
- Aplica mínimo privilegio y una política de parches a los servidores del producto.

**Artefactos sugeridos**
- Tabla amenaza → contramedida aplicada al producto.
- Diagrama del flujo de ARP spoofing / MITM.
- Cálculo de amplificación: 3 000 ÷ 60 = 50×; 10 Mbps × 50 = 500 Mbps.

## 07 - Almacenamiento en red: SAN, iSCSI, NAS y RAID
(fuente: conocimiento general)

**Conceptos clave**
- NAS: entrega archivos sobre la LAN con NFS o SMB/CIFS, y el propio dispositivo gestiona el sistema de archivos. Es económico y adecuado para compartir documentos.
- SAN: entrega bloques por una red dedicada (Fibre Channel o iSCSI), y el servidor crea su propio sistema de archivos. Ofrece alto rendimiento para bases de datos y virtualización.
- iSCSI: comandos SCSI sobre TCP/IP en el puerto 3260. El initiator (servidor) accede al target, que ofrece una LUN que se ve como disco local. Es más económico que Fibre Channel.
- RAID con n discos de tamaño S:

  | Nivel | Técnica | Capacidad útil | Tolera |
  |---|---|---|---|
  | RAID 0 | striping | n·S | ningún fallo |
  | RAID 1 | espejo | S (con 2 discos) | 1 disco |
  | RAID 5 | paridad | (n−1)·S, mínimo 3 discos | 1 disco |
  | RAID 6 | doble paridad | (n−2)·S, mínimo 4 discos | 2 discos |
  | RAID 10 | espejos + striping | n·S/2, mínimo 4 discos | 1 por espejo |

- Comandos de mdadm:
  - Crear: `mdadm --create /dev/md0 --level=5 --raid-devices=3 /dev/sdb /dev/sdc /dev/sdd`.
  - Ver el estado: `cat /proc/mdstat` y `mdadm --detail /dev/md0`.
  - Formatear y montar: `mkfs.ext4 /dev/md0` y luego `mount /dev/md0 /datos`.
  - Simular un fallo y reemplazar el disco: `--fail`, `--remove` y `--add`.
- RAID no es un respaldo: no protege ante borrados ni ransomware. Regla 3-2-1: 3 copias, en 2 medios distintos, 1 fuera del sitio. Cifra los datos y los respaldos, y verifica su integridad con hash.
- Continuidad: alta disponibilidad con componentes redundantes. RPO = pérdida de datos aceptable, medida en tiempo. RTO = tiempo máximo para recuperar el servicio. Plan de recuperación ante desastres con pruebas periódicas.

**Reglas aplicables a un producto de software**
- Los respaldos de la base de datos siguen la regla 3-2-1, con al menos una copia fuera del sitio y, si es posible, fuera de línea. La redundancia del disco no cuenta como respaldo.
- Cifra los respaldos y verifica su integridad con hash.
- Define un RPO y un RTO numéricos para el producto, y prueba la restauración de forma periódica.
- Usa almacenamiento de bloques para la base de datos y de archivos para los documentos compartidos.

**Artefactos sugeridos**
- Tabla de niveles RAID con su capacidad y su tolerancia a fallos.
- Cálculo con 4 discos de 2 TB: RAID 0 = 8 TB, RAID 5 = 6 TB, RAID 10 = 4 TB.
- Plan de respaldo 3-2-1 con su RPO y RTO.
- Prueba: simular el fallo de un disco con mdadm y restaurar un respaldo.

## 08 - Internet de las Cosas (IoT)
(fuente: conocimiento general)

**Conceptos clave**
- Arquitectura: dispositivos (sensores que miden y actuadores que actúan) → gateway (traduce protocolos y agrega datos) → red (Wi-Fi, celular, LPWAN) → nube (almacena y analiza) → aplicación (paneles y decisiones).
- Tecnologías de acceso:
  - Wi-Fi: unos 100 m, velocidad alta, consumo alto.
  - BLE: 10–100 m, 1–2 Mbps, consumo muy bajo.
  - Zigbee: 10–100 m en malla, 250 kbps, consumo bajo.
  - LoRaWAN: 2–15 km, 0,3–50 kbps, consumo muy bajo.
  - NB-IoT: cobertura celular, decenas de kbps, consumo bajo.
  - Las LPWAN ofrecen largo alcance, baja velocidad y baterías que duran años.
- MQTT: publicación y suscripción por temas a través de un broker. Corre sobre TCP en el puerto 1883 (8883 con TLS), tiene QoS 0, 1 y 2 (a lo sumo una vez, al menos una vez, exactamente una vez) y una cabecera mínima de 2 bytes.
- CoAP: modelo REST (GET, POST, PUT, DELETE) sobre UDP en el puerto 5683, para dispositivos muy limitados. Admite observación de recursos y multicast.
- Retos y mitigación:
  - Seguridad: TLS, credenciales únicas, actualizaciones OTA, segmentación en VLAN.
  - Energía: modo de reposo, ciclo de trabajo bajo.
  - Escalabilidad: brokers en la nube, IPv6.
  - Interoperabilidad: estándares abiertos y gateways.

**Reglas aplicables a un producto de software**
- Si el producto integra dispositivos, usa MQTT con TLS (puerto 8883) y elige el QoS de cada tema de forma explícita.
- Cada dispositivo tiene credenciales únicas. No se permiten contraseñas por defecto.
- El producto contempla actualizaciones de firmware OTA, y los dispositivos van en un segmento de red aislado.

**Artefactos sugeridos**
- Diagrama dispositivos → gateway → red → nube → aplicación.
- Tabla comparativa de tecnologías de acceso.
- Cálculo con un mensaje de 100 B cada 10 min: 144 mensajes al día = 14 400 B al día. La batería dura 2 000 mAh ÷ 0,1 mA = 20 000 h ≈ 2,3 años.

## 09 - Virtualización, contenedores y computación en la nube
(fuente: conocimiento general)

**Conceptos clave**
- Hipervisor tipo 1 (bare-metal: ESXi, KVM, Xen, Hyper-V): se instala sobre el hardware y da mejor rendimiento; se usa en producción. Tipo 2 (VirtualBox, VMware Workstation): corre sobre un SO anfitrión; se usa para laboratorio.
- Una VM lleva un SO completo, ocupa GB, arranca en minutos y ofrece aislamiento fuerte; caben decenas por servidor. Un contenedor comparte el kernel, ocupa MB, arranca en segundos y aísla menos (namespaces y cgroups); caben cientos por servidor. Flujo de Docker: Dockerfile → imagen → contenedor. Kubernetes orquesta los contenedores.
- Modelos de servicio: IaaS (el cliente gestiona SO, runtime, aplicación y datos; p. ej. EC2), PaaS (gestiona aplicación y datos; p. ej. Heroku, App Service, App Engine) y SaaS (solo uso y configuración).
- Tipos de nube: pública, privada, híbrida y comunitaria. Características según NIST: autoservicio bajo demanda, acceso por red, recursos agrupados, elasticidad rápida y servicio medido.
- Alta disponibilidad: redundancia, balanceador de carga, clúster con failover y replicación entre zonas.
- Caída anual permitida: 99 % = 3,65 días; 99,9 % = 8,76 h; 99,99 % = 52,6 min; 99,999 % = 5,26 min.

**Reglas aplicables a un producto de software**
- Empaqueta cada servicio como imagen de contenedor generada desde un Dockerfile versionado.
- Si el equipo no quiere administrar servidores ni SO, despliega en PaaS.
- Fija un objetivo de disponibilidad numérico (p. ej. 99,9 % = 8,76 h de caída al año) y diseña para cumplirlo: redundancia, balanceador y failover.
- Replica los datos entre zonas cuando el objetivo de disponibilidad lo exija.

**Artefactos sugeridos**
- Tabla comparativa VM frente a contenedor.
- Tabla IaaS/PaaS/SaaS con lo que gestiona el cliente en cada caso.
- Cálculo de la caída permitida: 0,1 % × 8 760 h = 8,76 h.
- Diagrama de despliegue con balanceador y failover.

## 10 - Voz sobre IP (VoIP)
(fuente: conocimiento general)

**Conceptos clave**
- Flujo: voz → códec (digitaliza y comprime) → RTP/UDP/IP → red → receptor (jitter buffer, decodifica y reproduce).
- SIP: protocolo de texto parecido a HTTP, en el puerto 5060 (5061 con TLS). Mensajes: REGISTER, INVITE, ACK, BYE. Respuestas: 100 Trying, 180 Ringing, 200 OK. H.323 es la suite de la ITU-T, más antigua y compleja.
- RTP lleva la voz sobre UDP con número de secuencia y marca de tiempo. RTCP informa la pérdida y el jitter. Usa puertos dinámicos (p. ej. 10000–20000).
- Llamada: REGISTER → INVITE → 180 Ringing → 200 OK → ACK → RTP (un paquete cada 20 ms) → BYE → 200 OK.
- Códecs: G.711 (64 kbps, 160 B cada 20 ms; 8 000 muestras/s × 8 bits); G.729 (8 kbps, 20 B); G.722 (64 kbps, voz HD); Opus (6–510 kbps, variable).
- Ancho de banda: `pps = 1 000 ms ÷ intervalo` (20 ms → 50 pps). Tamaño del paquete = payload + 40 B (RTP 12 + UDP 8 + IP 20); Ethernet suma 18 B. Por llamada: G.711 = 80 kbps y G.729 = 24 kbps.
- QoS: latencia en un sentido < 150 ms (ITU-T G.114), jitter < 30 ms, pérdida < 1 %, MOS entre 4,0 y 4,5. La voz se marca con DSCP EF (46). Como PBX IP: Asterisk o FreePBX.

**Reglas aplicables a un producto de software**
- Si el producto transmite voz o tiempo real, el medio va por RTP/UDP, y la señalización va aparte y cifrada (SIP con TLS en el 5061).
- Define objetivos medibles de calidad en tiempo real: latencia < 150 ms en un sentido, jitter < 30 ms y pérdida < 1 %, y monitorízalos (RTCP).
- Dimensiona el ancho de banda por llamada con payload + 40 B × 8 × pps.

**Artefactos sugeridos**
- Diagrama de secuencia de una llamada SIP.
- Tabla de códecs.
- Cálculo para 10 llamadas: G.711 = 800 kbps y G.729 = 240 kbps.
- Tabla de objetivos de QoS.

## Aplicación al MVP
1. Exige HTTPS/TLS (443) con certificado válido en todo el tráfico externo y no permitas ningún canal en claro (HTTP, FTP, Telnet). La administración se hace solo por SSH o VPN. (05, 06)
2. Usa SHA-256 o un algoritmo superior para integridad (HMAC cuando haya que autenticar) y AES para cifrar datos. MD5 y SHA-1 quedan prohibidos. (05)
3. Las reglas de red del despliegue terminan en «denegar todo» y solo abren los puertos necesarios. La base de datos y los servicios internos quedan en una red privada (RFC 1918), sin acceso directo desde Internet. (03, 04, 05)
4. Pon límites de tasa en los endpoints públicos y protección anti-DDoS delante del servicio. (06)
5. Haz respaldos 3-2-1, cifrados y con verificación por hash. Define un RPO y un RTO numéricos y prueba la restauración. (07)
6. Fija un objetivo de disponibilidad medible (p. ej. 99,9 % = 8,76 h de caída al año) y añade redundancia, balanceo y failover según ese objetivo. (09)
7. Empaqueta los servicios en contenedores (Dockerfile versionado). Si el equipo es pequeño, despliega en PaaS. (09)
8. Elige y documenta el transporte de cada canal: TCP para datos que necesitan entrega confiable, UDP solo para tiempo real tolerante a pérdidas. (01, 02)
9. Solo si el MVP integra IoT o voz: MQTT sobre TLS (8883) con credenciales únicas y OTA para los dispositivos, y objetivos de QoS de voz (< 150 ms, jitter < 30 ms, pérdida < 1 %). (08, 10)

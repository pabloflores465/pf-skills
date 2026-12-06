# Tecnología IP

Videos: 10. Nombre en las specs: Tecnología IP.

## 01 - Introducción a TCP-IP y protocolos por capas
*Spec:* `specs/Tecnología IP - 01 - Introducción a TCP-IP y protocolos por capas.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Introducción a ==TCP/IP== y protocolos por capas
*4 capas · encapsulación · RFC 791 · protocolos*
<sub>Repaso privados · Tecnología IP</sub>
> Narración: Repaso de tecnología I P. Tema uno: introducción a TCP I P y protocolos por capas. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Modelo TCP/IP vs OSI
| TCP/IP (4 capas) | OSI (7 capas) | Protocolos representativos |
|---|---|---|
| **Aplicación** | Aplicación, presentación y sesión | **HTTP, HTTPS, DNS, FTP, SMTP** |
| **Transporte** | Transporte | **TCP, UDP** |
| **Internet** | Red | **IP, ICMP, ARP*** |
| **Acceso a red** | Enlace y física | **Ethernet, Wi-Fi** |

*Nota:* *ARP suele ubicarse entre Internet y acceso a red
> Narración: En TCP I P, la capa de aplicación agrupa las capas de aplicación, presentación y sesión de O S I; sus protocolos son H T T P, H T T P S, D N S, F T P y S M T P. La capa de transporte corresponde a la de transporte de O S I, con TCP y UDP. La capa Internet corresponde a la de red, con I P, I C M P y A R P. Y la capa de acceso a red agrupa enlace y física, con Ethernet y Wi Fi. A R P suele ubicarse entre Internet y acceso a red.

### Fundamentos de IP
- **IP (Internet Protocol)**: protocolo de **capa de red**, sin conexión y de **mejor esfuerzo**
- Definido en la **RFC 791** (la RFC 760 es su antecedente)
- Las **RFC** las publica el **IETF**
- **No garantiza** entrega, orden ni ausencia de duplicados: eso lo resuelve **TCP**
> Narración: I P, el Protocolo de Internet, es de capa de red, sin conexión y de mejor esfuerzo. Está definido en la R F C setecientos noventa y uno; la setecientos sesenta es su antecedente. Las R F C las publica el I E T F. Y I P no garantiza entrega, orden ni ausencia de duplicados: eso lo resuelve TCP.

### Encapsulación de datos
1. **1. Aplicación: datos** — El mensaje del usuario
2. **2. Transporte: segmento (TCP) o datagrama (UDP)** — Agrega puertos
3. **3. Internet: paquete** — Agrega direcciones IP
4. **4. Acceso a red: trama** — Agrega direcciones MAC
5. **5. Física: bits** — Señal en el medio
> Narración: Encapsulación de datos. En aplicación, el mensaje del usuario son los datos. En transporte, se forma un segmento, con TCP, o un datagrama, con U D P, agregando los puertos. En Internet, se forma el paquete, con direcciones I P. En acceso a red, la trama, con direcciones M A C. Y en la capa física son bits que viajan por el medio.

### TCP vs UDP
**TCP**
- **Orientado a conexión** (saludo de 3 pasos)
- **Confiable:** confirma, retransmite y ordena
- Control de **flujo y congestión**
- Web, correo, transferencia de archivos
**UDP**
- **Sin conexión**
- **No confiable:** sin confirmaciones
- **Menor retardo** y menos cabecera
- DNS, voz, video, juegos
> Narración: TCP es orientado a conexión, con saludo de tres pasos. Es confiable: confirma, retransmite y ordena, y controla el flujo y la congestión. Se usa en web, correo y transferencia de archivos. U D P es sin conexión y no confiable, sin confirmaciones, pero con menor retardo y menos cabecera. Se usa en D N S, voz, video y juegos.

### Quiz: ¿Cuántas capas tiene el modelo TCP/IP?
- a) 3
- b) 4
- c) 5
- d) 7
**Correcta: b** — TCP/IP tiene 4 capas; OSI tiene 7.

### Quiz: La unidad de datos (PDU) de la capa Internet es el:
- a) Segmento
- b) Trama
- c) Bit
- d) Paquete
**Correcta: d** — Internet trabaja con paquetes IP.

### Quiz: ¿Qué protocolo usa conexión, confirmaciones y retransmisión?
- a) TCP
- b) UDP
- c) IP
- d) ICMP
**Correcta: a** — TCP es confiable y orientado a conexión.

### Caso práctico
**Enunciado:** Un servidor envía 4 000 bytes de datos por TCP sobre Ethernet (MTU 1 500 bytes; cabeceras IP y TCP de 20 bytes cada una). (1) ¿Cuál es el MSS? (2) ¿Cuántos segmentos se necesitan? (3) ¿Qué lleva cada capa al encapsular? (4) ¿Qué protocolo usaría una consulta DNS y por qué? ==Resuelva.==
**Solución:**
- (1) **MSS = 1 500 − 20 − 20 = 1 460 bytes**
- (2) **4 000 ÷ 1 460 = 2,74 → 3 segmentos** (1 460 + 1 460 + 1 080)
- (3) **Transporte:** puertos · **Internet:** IP origen y destino · **Acceso:** MAC · **Física:** bits
- (4) **UDP**: consulta corta; **menor retardo** y sin conexión

### Resumen para el examen
- **TCP/IP:** aplicación, transporte, Internet, acceso a red (4 capas)
- **Encapsulación:** datos → segmento → paquete → trama → bits
- **IP** (RFC 791): sin conexión, mejor esfuerzo · **TCP** confiable · **UDP** rápido
- **MSS = MTU − cabeceras IP y TCP**
> Narración: Para llevar al examen. TCP I P tiene cuatro capas: aplicación, transporte, Internet y acceso a red. La encapsulación va de datos a segmento, paquete, trama y bits. I P, de la R F C setecientos noventa y uno, es sin conexión y de mejor esfuerzo; TCP es confiable y U D P es rápido. Y el M S S es el M T U menos las cabeceras I P y TCP.

## 02 - Capas física, IP y TCP; NIC y router
*Spec:* `specs/Tecnología IP - 02 - Capas física, IP y TCP; NIC y router.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Capas ==física, IP y TCP==; NIC y router
*MAC · TTL · fragmentación · handshake de 3 vías*
<sub>Repaso privados · Tecnología IP</sub>
> Narración: Repaso de tecnología I P. Tema dos: las capas física, I P y TCP, con la tarjeta de red y el router. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Capa física y tarjeta de red (NIC)
- La **capa física** transmite **bits** por el medio: cobre, fibra o radio
- La **NIC** conecta el equipo a la red y trabaja entre **física y enlace**
- La **dirección MAC** tiene **48 bits** (6 bytes, en hexadecimal): ej. **00:1A:2B:3C:4D:5E**
- Los primeros **24 bits** identifican al **fabricante (OUI)**
> Narración: La capa física transmite bits por el medio: cobre, fibra o radio. La N I C, tarjeta de red, conecta el equipo a la red y trabaja entre la capa física y la de enlace. La dirección M A C tiene cuarenta y ocho bits, seis bytes en hexadecimal, y los primeros veinticuatro bits identifican al fabricante, el O U I.

### Capa IP: campos clave de la cabecera IPv4
| Campo | Tamaño | Función |
|---|---|---|
| **Versión** | 4 bits | IPv4 = 4 |
| **TTL** | 8 bits | **Tiempo de vida**: baja 1 por router; al llegar a 0 se descarta |
| **Protocolo** | 8 bits | Qué lleva dentro: **6 = TCP**, **17 = UDP**, **1 = ICMP** |
| **IP origen / destino** | 32 bits c/u | Direcciones **lógicas** |
| **Fragmentación** | Identificación, banderas y desplazamiento | Divide si el paquete supera el **MTU** |

*Nota:* La cabecera mínima mide 20 bytes
> Narración: Campos clave de la cabecera I P versión cuatro. La versión, cuatro bits. El T T L, ocho bits, baja uno en cada router y, al llegar a cero, se descarta. El protocolo indica qué lleva dentro: seis es TCP, diecisiete es U D P y uno es I C M P. Las direcciones I P de origen y destino tienen treinta y dos bits cada una. Y la fragmentación divide el paquete si supera el M T U. La cabecera mínima mide veinte bytes.

### Router: enrutamiento salto a salto
1. **1. Recibe la trama y extrae el paquete** — Lee la IP destino
2. **2. Busca en la tabla de rutas** — Elige la coincidencia de prefijo más larga
3. **3. Decrementa el TTL** — Si llega a 0, descarta y envía ICMP
4. **4. Reenvía por la interfaz de salida** — Nueva trama con la MAC del siguiente salto
> Narración: El router hace enrutamiento salto a salto. Uno: recibe la trama, extrae el paquete y lee la I P destino. Dos: busca en la tabla de rutas y elige la coincidencia de prefijo más larga. Tres: decrementa el T T L; si llega a cero, descarta y envía un mensaje I C M P. Y cuatro: reenvía por la interfaz de salida, con una nueva trama con la M A C del siguiente salto.

### TCP: saludo de 3 vías (three-way handshake)
1. **1. Cliente → Servidor: SYN** — Solicita conexión con su número de secuencia inicial
2. **2. Servidor → Cliente: SYN-ACK** — Acepta y envía su propio número de secuencia
3. **3. Cliente → Servidor: ACK** — Confirma; la conexión queda establecida
> Narración: El saludo de tres vías de TCP. Uno: el cliente envía S Y N, solicitando conexión, con su número de secuencia inicial. Dos: el servidor responde S Y N A C K: acepta y envía su propio número de secuencia. Y tres: el cliente envía A C K, y la conexión queda establecida.

### Qué aporta TCP y cuándo usar UDP
**TCP (confiable)**
- **Números de secuencia y ACK**: orden y entrega
- **Retransmisión** de segmentos perdidos
- **Control de flujo** (ventana) y de **congestión**
- Para web, correo, archivos
**UDP (rápido)**
- **Sin conexión** ni confirmaciones
- **Menor retardo** y cabecera de solo **8 bytes**
- Tolera **pérdidas**; el retraso es peor
- Para **voz, video**, DNS, juegos
> Narración: TCP usa números de secuencia y confirmaciones para garantizar orden y entrega, retransmite lo perdido y controla el flujo, con la ventana, y la congestión. Se usa para web, correo y archivos. U D P no tiene conexión ni confirmaciones, con menor retardo y una cabecera de solo ocho bytes. Tolera pérdidas, pero no el retraso. Se usa en voz, video, D N S y juegos.

### Quiz: La dirección MAC tiene un tamaño de:
- a) 32 bits
- b) 48 bits
- c) 64 bits
- d) 128 bits
**Correcta: b** — MAC = 48 bits (6 bytes).

### Quiz: ¿Cuál es el orden correcto del saludo de 3 vías de TCP?
- a) ACK, SYN, SYN-ACK
- b) SYN, ACK, SYN-ACK
- c) SYN-ACK, SYN, ACK
- d) SYN, SYN-ACK, ACK
**Correcta: d** — Cliente SYN → servidor SYN-ACK → cliente ACK.

### Quiz: Cuando el TTL de un paquete llega a 0, el router:
- a) Lo reenvía con más prioridad
- b) Lo descarta y puede enviar un ICMP
- c) Lo fragmenta
- d) Lo convierte en UDP
**Correcta: b** — El TTL evita bucles infinitos de enrutamiento.

### Caso práctico
**Enunciado:** Tabla de rutas de un router: 192.168.1.0/24 → LAN; 10.0.0.0/8 → R2; 0.0.0.0/0 → ISP. (1) ¿Por dónde sale un paquete a 10.5.4.3? (2) ¿Y uno a 8.8.8.8? (3) Un paquete con TTL 64 atraviesa 5 routers: ¿qué TTL tiene al final? (4) Un paquete IP de 4 000 bytes (20 de cabecera) y MTU 1 500: ¿cuántos fragmentos? ==Resuelva.==
**Solución:**
- (1) **10.0.0.0/8 → R2** (coincide con el prefijo)
- (2) **0.0.0.0/0 → ISP** (ruta por defecto)
- (3) **64 − 5 = 59**
- (4) Carga útil **3 980 B**; cada fragmento lleva **1 480 B** → **1 480 + 1 480 + 1 020 = 3 fragmentos**

### Resumen para el examen
- **NIC** y **MAC de 48 bits** (OUI = fabricante)
- **IP:** TTL baja 1 por salto; protocolo 6 = TCP, 17 = UDP; fragmenta según **MTU**
- **Router:** prefijo más largo, TTL−1, reenvía por la interfaz de salida
- **TCP:** SYN → SYN-ACK → ACK, retransmite y controla flujo · **UDP:** rápido, sin garantías
> Narración: Para llevar al examen. La N I C tiene una M A C de cuarenta y ocho bits, cuyo O U I identifica al fabricante. En I P, el T T L baja uno por salto, el protocolo seis es TCP y diecisiete U D P, y se fragmenta según el M T U. El router elige el prefijo más largo, resta uno al T T L y reenvía por la interfaz de salida. Y TCP hace S Y N, S Y N A C K y A C K, retransmite y controla el flujo; U D P es rápido, sin garantías.

## 03 - Direccionamiento IP y segmentación (subnetting)
*Spec:* `specs/Tecnología IP - 03 - Direccionamiento IP y segmentación (subnetting).json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Direccionamiento IP y ==segmentación==
*Máscara · CIDR · subnetting · VLSM · RFC 1918*
<sub>Repaso privados · Tecnología IP</sub>
> Narración: Repaso de tecnología I P. Tema tres: direccionamiento I P y segmentación, o subnetting. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Dirección IPv4 y máscara
- Una IPv4 tiene **32 bits**: 4 octetos en decimal (ej. **192.168.10.37**)
- Tiene una parte de **red** y otra de **host**
- La **máscara** marca cuántos bits son de red: **/24 = 255.255.255.0**
- Notación **CIDR**: **dirección/prefijo** (ej. 192.168.10.0/24)
> Narración: Una dirección I P versión cuatro tiene treinta y dos bits, escritos como cuatro octetos en decimal; por ejemplo, ciento noventa y dos punto ciento sesenta y ocho punto diez punto treinta y siete. Tiene una parte de red y otra de host. La máscara marca cuántos bits son de red: barra veinticuatro es doscientos cincuenta y cinco punto doscientos cincuenta y cinco punto doscientos cincuenta y cinco punto cero. Y la notación C I D R es dirección barra prefijo.

### Cálculo de subredes
- Hosts por subred: `2^h − 2` — h = bits de host · se restan la dirección de red y la de broadcast
- Subredes obtenidas: `2^n` — n = bits prestados a la parte de host
- Tamaño del bloque: `256 − valor del octeto de la máscara` — Ej.: máscara …192 → bloques de 64
> Narración: Los hosts por subred son dos elevado a h menos dos, donde h son los bits de host; se restan la dirección de red y la de broadcast. Las subredes obtenidas son dos elevado a n, donde n son los bits prestados a la parte de host. Y el tamaño del bloque es doscientos cincuenta y seis menos el valor del octeto de la máscara; por ejemplo, con máscara terminada en ciento noventa y dos, los bloques son de sesenta y cuatro.

### Prefijos más usados
| Prefijo | Máscara | Direcciones | Hosts útiles |
|---|---|---|---|
| **/24** | 255.255.255.0 | 256 | **254** |
| **/25** | 255.255.255.128 | 128 | **126** |
| **/26** | 255.255.255.192 | 64 | **62** |
| **/27** | 255.255.255.224 | 32 | **30** |
| **/28** | 255.255.255.240 | 16 | **14** |
| **/30** | 255.255.255.252 | 4 | **2** (enlace punto a punto) |

*Nota:* Cada bit más de prefijo reduce a la mitad el número de direcciones
> Narración: Los prefijos más usados. Barra veinticuatro: doscientas cincuenta y seis direcciones y doscientos cincuenta y cuatro hosts. Barra veinticinco: ciento veintiocho y ciento veintiséis. Barra veintiséis: sesenta y cuatro y sesenta y dos. Barra veintisiete: treinta y dos y treinta. Barra veintiocho: dieciséis y catorce. Y barra treinta: cuatro direcciones y dos hosts, para enlaces punto a punto. Cada bit más de prefijo reduce a la mitad las direcciones.

### Direcciones privadas (RFC 1918)
| Bloque | Rango | Clase histórica |
|---|---|---|
| **10.0.0.0/8** | 10.0.0.0 – 10.255.255.255 | A |
| **172.16.0.0/12** | 172.16.0.0 – 172.31.255.255 | B |
| **192.168.0.0/16** | 192.168.0.0 – 192.168.255.255 | C |

*Nota:* No se enrutan en Internet: se usa NAT para salir. Especiales: 127.0.0.0/8 (loopback) y 169.254.0.0/16 (APIPA)
> Narración: Las direcciones privadas de la R F C mil novecientos dieciocho son tres: diez punto cero punto cero punto cero barra ocho; ciento setenta y dos punto dieciséis barra doce, que va de dieciséis a treinta y uno; y ciento noventa y dos punto ciento sesenta y ocho barra dieciséis. No se enrutan en Internet, así que se usa N A T para salir. Especiales: ciento veintisiete barra ocho es loopback, y ciento sesenta y nueve punto doscientos cincuenta y cuatro barra dieciséis es A P I P A.

### Cómo segmentar con VLSM
1. **1. Ordenar las subredes de mayor a menor** — Según el número de hosts requeridos
2. **2. Elegir el prefijo mínimo** — Menor 2^h − 2 que cubra los hosts
3. **3. Asignar bloques consecutivos** — Sin solaparse, empezando por la más grande
4. **4. Calcular red, rango útil y broadcast** — Por cada subred
> Narración: Cómo segmentar con V L S M. Uno: ordenar las subredes de mayor a menor, según los hosts requeridos. Dos: elegir el prefijo mínimo cuyo dos elevado a h menos dos cubra los hosts. Tres: asignar bloques consecutivos, sin solaparse, empezando por la más grande. Y cuatro: calcular la red, el rango útil y el broadcast de cada subred.

### Quiz: ¿Cuántos hosts útiles tiene una subred /27?
- a) 14
- b) 62
- c) 30
- d) 32
**Correcta: c** — 2^5 − 2 = 30 hosts útiles.

### Quiz: ¿Cuál de estas direcciones es privada según la RFC 1918?
- a) 172.20.5.5
- b) 172.32.1.1
- c) 192.169.1.1
- d) 11.0.0.1
**Correcta: a** — 172.16.0.0/12 abarca de 172.16 a 172.31.

### Quiz: La máscara 255.255.255.192 equivale al prefijo:
- a) /24
- b) /25
- c) /27
- d) /26
**Correcta: d** — 192 = 11000000 → 2 bits más sobre /24 → /26.

### Caso práctico
**Enunciado:** Con la red 192.168.10.0/24 se necesitan subredes para 100, 50, 20 y 2 hosts (enlace entre routers). (1) ¿Qué prefijo para cada una? (2) Asigne los bloques con VLSM. (3) Dé el rango útil y el broadcast de la de 100 hosts. (4) ¿Cuál es la red de 192.168.10.130/26? ==Resuelva.==
**Solución:**
- (1) 100 → **/25** (126) · 50 → **/26** (62) · 20 → **/27** (30) · 2 → **/30** (2)
- (2) **.0/25** · **.128/26** · **.192/27** · **.224/30** (todas en 192.168.10.x)
- (3) **192.168.10.1 – .126**; broadcast **192.168.10.127**
- (4) Bloques de 64 → **192.168.10.128/26**

### Resumen para el examen
- **IPv4:** 32 bits · **máscara/CIDR** (/24 = 255.255.255.0)
- **Hosts = 2^h − 2** · **subredes = 2^n** · bloque = 256 − octeto de máscara
- **Privadas (RFC 1918):** 10/8, 172.16/12, 192.168/16
- **VLSM:** de mayor a menor, bloques consecutivos sin solaparse
> Narración: Para llevar al examen. I P v cuatro tiene treinta y dos bits, con máscara y notación C I D R. Los hosts son dos elevado a h menos dos, las subredes dos elevado a n, y el bloque es doscientos cincuenta y seis menos el octeto de la máscara. Las privadas son diez barra ocho, ciento setenta y dos punto dieciséis barra doce y ciento noventa y dos punto ciento sesenta y ocho barra dieciséis. Y en V L S M se asigna de mayor a menor, con bloques consecutivos sin solaparse.

## 04 - Seguridad en redes IP: ACL, VLAN y VPN
*Spec:* `specs/Tecnología IP - 04 - Seguridad en redes IP: ACL, VLAN y VPN.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Seguridad en redes IP: ==ACL, VLAN y VPN==
*Filtrado de tráfico · segmentación lógica · túneles*
<sub>Repaso privados · Tecnología IP</sub>
> Narración: Repaso de tecnología I P. Tema cuatro: seguridad en redes I P con A C L, V LAN y V P N. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Listas de control de acceso (ACL)
**ACL estándar**
- Filtra solo por **IP de origen**
- Numeración **1–99** (y 1300–1999)
- Se coloca **cerca del destino**
- Simple, pero poco granular
**ACL extendida**
- Filtra por **origen, destino, protocolo y puerto**
- Numeración **100–199** (y 2000–2699)
- Se coloca **cerca del origen**
- Control **granular** del tráfico
> Narración: La A C L estándar filtra solo por I P de origen, con numeración de uno a noventa y nueve, y se coloca cerca del destino. Es simple, pero poco granular. La A C L extendida filtra por origen, destino, protocolo y puerto, con numeración de cien a ciento noventa y nueve, y se coloca cerca del origen. Da un control granular del tráfico.

### Reglas de funcionamiento de una ACL
- Se evalúa **de arriba hacia abajo**; se aplica la **primera coincidencia**
- Al final hay un **deny implícito** (deny any): lo no permitido se **bloquea**
- Se aplica por **interfaz y sentido** (**in** o **out**)
- Usa **máscara wildcard** (inversa): **/24 → 0.0.0.255**; un equipo: **host**
> Narración: Una A C L se evalúa de arriba hacia abajo y se aplica la primera coincidencia. Al final hay un deny implícito: lo no permitido se bloquea. Se aplica por interfaz y en un sentido, entrada o salida. Y usa máscara wildcard, la inversa: una barra veinticuatro es cero punto cero punto cero punto doscientos cincuenta y cinco, y un solo equipo se indica con la palabra host.

### Ejemplo de ACL extendida (estilo Cisco)
| Línea | Efecto |
|---|---|
| access-list 101 **permit tcp** 192.168.10.0 0.0.0.255 any **eq 80** | Permite **HTTP** desde la red 192.168.10.0/24 |
| access-list 101 **permit tcp** 192.168.10.0 0.0.0.255 any **eq 443** | Permite **HTTPS** desde esa red |
| *(deny ip any any implícito)* | Todo lo demás se **bloquea** |
| interface g0/0 → **ip access-group 101 in** | Se **aplica** en la interfaz, sentido de entrada |

*Nota:* Orden importante: las reglas más específicas primero
> Narración: Ejemplo de A C L extendida. La primera línea permite H T T P, puerto ochenta, desde la red ciento noventa y dos punto ciento sesenta y ocho punto diez punto cero barra veinticuatro. La segunda permite H T T P S, puerto cuatrocientos cuarenta y tres. Todo lo demás se bloquea por el deny implícito. Y se aplica en la interfaz con ip access group ciento uno in. El orden importa: las reglas más específicas van primero.

### VLAN: segmentación lógica
**¿Qué es una VLAN?**
- Divide **un switch físico** en **varias redes lógicas**
- Cada VLAN es un **dominio de broadcast** propio
- Mejora **seguridad** y **rendimiento**
- Entre VLAN se necesita **enrutamiento** (router o switch capa 3)
**802.1Q y trunking**
- **Puerto de acceso:** una VLAN, sin etiqueta
- **Puerto troncal (trunk):** varias VLAN en un enlace
- **802.1Q** inserta una **etiqueta de 4 bytes**
- **VID de 12 bits** → **4 094** VLAN utilizables
> Narración: Una V LAN divide un switch físico en varias redes lógicas. Cada V LAN es un dominio de broadcast propio, mejora la seguridad y el rendimiento, y entre V LAN se necesita enrutamiento, con un router o un switch de capa tres. Con 802 punto 1 Q: un puerto de acceso pertenece a una V LAN, sin etiqueta; un puerto troncal lleva varias V LAN en un enlace. 802 punto 1 Q inserta una etiqueta de cuatro bytes, con un V I D de doce bits: cuatro mil noventa y cuatro V LAN utilizables.

### VPN: red privada virtual
| Tipo | Une | Características |
|---|---|---|
| **Site-to-site** | **Dos redes** (sede a sede), entre routers o firewalls | Túnel **permanente**; los usuarios **no instalan** nada |
| **Acceso remoto** | **Un usuario** con su equipo a la red de la empresa | Túnel **bajo demanda** con **cliente VPN** o navegador |

*Nota:* El túnel encapsula el tráfico y lo protege (confidencialidad e integridad) sobre una red pública
> Narración: La V P N, red privada virtual, puede ser site to site, que une dos redes de sede a sede, entre routers o firewalls, con un túnel permanente y sin que los usuarios instalen nada. O de acceso remoto, que une a un usuario con la red de la empresa, con un túnel bajo demanda, con un cliente V P N o un navegador. El túnel encapsula el tráfico y lo protege, con confidencialidad e integridad, sobre una red pública.

### Quiz: Una ACL estándar filtra el tráfico según:
- a) IP de destino
- b) IP de origen
- c) Puerto TCP
- d) Protocolo de aplicación
**Correcta: b** — La estándar solo considera la IP de origen.

### Quiz: Si ninguna regla de una ACL coincide con un paquete, este es:
- a) Permitido
- b) Reenviado por otra ruta
- c) Bloqueado por el deny implícito
- d) Fragmentado
**Correcta: c** — Toda ACL termina con un deny implícito.

### Quiz: ¿Qué estándar etiqueta tramas para transportar varias VLAN por un enlace troncal?
- a) 802.3
- b) 802.11
- c) 802.1Q
- d) 802.1X
**Correcta: c** — 802.1Q agrega la etiqueta de VLAN.

### Caso práctico
**Enunciado:** Hay dos VLAN: Ventas (192.168.10.0/24) y Sistemas (192.168.20.0/24). Se debe bloquear Telnet (TCP 23) de Ventas al servidor 10.0.0.5 y permitir el resto. (1) ¿Qué wildcard usa 192.168.10.0/24? (2) Escriba la ACL. (3) ¿Dónde se coloca? (4) ¿Cuántas VLAN admite el VID de 12 bits? ==Resuelva.==
**Solución:**
- (1) **0.0.0.255**
- (2) **deny tcp 192.168.10.0 0.0.0.255 host 10.0.0.5 eq 23** → **permit ip any any**
- (3) **Extendida, cerca del origen** (interfaz de la VLAN Ventas, sentido in)
- (4) **2¹² = 4 096** valores → **4 094** utilizables

### Resumen para el examen
- **ACL:** estándar (origen) vs extendida (origen, destino, puerto) · **deny implícito**
- **Wildcard** = máscara inversa (/24 → 0.0.0.255)
- **VLAN:** dominio de broadcast lógico · **802.1Q** trunk · VID 12 bits
- **VPN:** site-to-site vs acceso remoto, con túneles
> Narración: Para llevar al examen. Las A C L pueden ser estándar, por origen, o extendidas, por origen, destino y puerto, y terminan con un deny implícito. La wildcard es la máscara inversa. Una V LAN es un dominio de broadcast lógico, con trunk 802 punto 1 Q y V I D de doce bits. Y la V P N puede ser site to site o de acceso remoto, con túneles.

## 05 - Criptografía en redes, protocolos seguros y cortafuegos
*Spec:* `specs/Tecnología IP - 05 - Criptografía en redes, protocolos seguros y cortafuegos.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### ==Criptografía== en redes, protocolos seguros y cortafuegos
*AES · RSA · hash · TLS · SSH · IPsec · firewall · DMZ*
<sub>Repaso privados · Tecnología IP</sub>
> Narración: Repaso de tecnología I P. Tema cinco: criptografía en redes, protocolos seguros y cortafuegos. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Servicios de seguridad
| Servicio | Qué garantiza | Mecanismo típico |
|---|---|---|
| **Confidencialidad** | Solo el destinatario **lee** el mensaje | **Cifrado** |
| **Integridad** | El mensaje **no fue alterado** | **Hash**, HMAC |
| **Autenticación** | Se verifica **quién es** el emisor | **Certificados**, firma, contraseñas |
| **No repudio** | El emisor **no puede negar** haber enviado | **Firma digital** |

*Nota:* Se complementan con disponibilidad (el servicio sigue accesible)
> Narración: La confidencialidad garantiza que solo el destinatario lee el mensaje, con cifrado. La integridad, que el mensaje no fue alterado, con hash o H M A C. La autenticación verifica quién es el emisor, con certificados, firmas o contraseñas. Y el no repudio impide que el emisor niegue haber enviado, con firma digital. Se complementan con la disponibilidad.

### Cifrado simétrico vs asimétrico
**Simétrico (AES)**
- **Una sola clave compartida** para cifrar y descifrar
- **Muy rápido**: sirve para grandes volúmenes
- **AES:** bloques de **128 bits**, claves de **128, 192 o 256 bits**
- Problema: **distribuir la clave** de forma segura
**Asimétrico (RSA)**
- **Par de claves:** **pública** y **privada**
- **Más lento**: se usa para **claves y firmas**
- Cifrar con la **pública del destinatario** → solo él descifra con su **privada**
- **Firma:** se firma con la **privada**, se verifica con la **pública**
> Narración: El cifrado simétrico, como A E S, usa una sola clave compartida para cifrar y descifrar. Es muy rápido y sirve para grandes volúmenes. A E S trabaja con bloques de ciento veintiocho bits y claves de ciento veintiocho, ciento noventa y dos o doscientos cincuenta y seis bits. Su problema es distribuir la clave de forma segura. El asimétrico, como R S A, usa un par de claves, pública y privada. Es más lento, y se usa para claves y firmas. Se cifra con la pública del destinatario y solo él descifra con su privada. Y para firmar, se firma con la privada y se verifica con la pública.

### Hash e integridad
- Una función **hash** convierte cualquier mensaje en un **resumen de tamaño fijo**
- Es **unidireccional**: no se puede revertir
- Un cambio mínimo del mensaje produce un **hash totalmente distinto**
- **SHA-256** → resumen de **256 bits**; **MD5** y **SHA-1** ya no son seguros
> Narración: Una función hash convierte cualquier mensaje en un resumen de tamaño fijo. Es unidireccional: no se puede revertir. Un cambio mínimo del mensaje produce un hash totalmente distinto. S H A doscientos cincuenta y seis da un resumen de doscientos cincuenta y seis bits; M D cinco y S H A uno ya no son seguros.

### Protocolos seguros
| Protocolo | Capa / puerto | Función |
|---|---|---|
| **TLS / HTTPS** | Transporte-aplicación · **443** | Cifra la web: **autentica al servidor** con **certificado** y negocia una **clave de sesión** |
| **SSH** | Aplicación · **22** | **Acceso remoto seguro** (reemplaza a Telnet) |
| **IPsec** | Capa de **red** | **AH:** integridad y autenticación · **ESP:** cifrado + integridad |

*Nota:* IPsec – modo transporte: protege solo la carga útil · modo túnel: encapsula todo el paquete (VPN)
> Narración: T L S, en H T T P S, usa el puerto cuatrocientos cuarenta y tres: cifra la web, autentica al servidor con un certificado y negocia una clave de sesión. S S H, puerto veintidós, es acceso remoto seguro y reemplaza a Telnet. I P sec trabaja en la capa de red: A H da integridad y autenticación; E S P da cifrado más integridad. En modo transporte protege solo la carga útil; en modo túnel encapsula todo el paquete, y es el que usan las V P N.

### Cortafuegos (firewall) y DMZ
| Tipo | Cómo filtra | Característica |
|---|---|---|
| **Filtrado de paquetes** | Por **IP, puerto y protocolo** (sin estado) | Rápido, pero **limitado** |
| **Stateful (con estado)** | Sigue el **estado de cada conexión** | Permite respuestas legítimas automáticamente |
| **Proxy / de aplicación** | Inspecciona el **contenido (capa 7)** | Más seguro, **más lento** |
| **DMZ** | Zona **intermedia** para servidores públicos (web, correo) | Si cae un servidor, la **red interna sigue protegida** |

*Nota:* Típicamente: Internet → firewall → DMZ → firewall → red interna
> Narración: El filtrado de paquetes decide por I P, puerto y protocolo, sin estado: es rápido, pero limitado. El stateful sigue el estado de cada conexión y permite las respuestas legítimas automáticamente. El proxy, o de aplicación, inspecciona el contenido en capa siete: es más seguro, pero más lento. Y la D M Z es una zona intermedia para servidores públicos, como web y correo: si cae un servidor, la red interna sigue protegida. Lo típico: Internet, firewall, D M Z, firewall y red interna.

### Quiz: ¿Qué algoritmo es simétrico?
- a) RSA
- b) SHA-256
- c) Diffie-Hellman
- d) AES
**Correcta: d** — AES usa una sola clave compartida.

### Quiz: Para firmar digitalmente un mensaje, el emisor usa:
- a) Su clave privada
- b) Su clave pública
- c) La clave pública del receptor
- d) Una clave simétrica
**Correcta: a** — Se firma con la privada y se verifica con la pública.

### Quiz: ¿Qué modo de IPsec encapsula todo el paquete original (típico de VPN)?
- a) Modo túnel
- b) Modo transporte
- c) Modo AH
- d) Modo hash
**Correcta: a** — El modo túnel crea una nueva cabecera IP y protege el paquete completo.

### Caso práctico
**Enunciado:** Una empresa con 10 empleados quiere cifrado entre todos los pares. (1) ¿Cuántas claves simétricas se necesitan? (2) ¿Y cuántas claves asimétricas (pares)? (3) ¿Qué protocolo usar para administrar un servidor remoto, y cuál para una VPN sede a sede? (4) ¿Dónde ubicar el servidor web público? ==Resuelva.==
**Solución:**
- (1) **n(n − 1)/2 = 10 × 9 / 2 = 45 claves**
- (2) **n = 10 pares** (20 claves: una pública y una privada por persona)
- (3) **SSH** para administración · **IPsec en modo túnel** para la VPN sede a sede
- (4) En la **DMZ**, aislado de la red interna

### Resumen para el examen
- **Servicios:** confidencialidad, integridad, autenticación, no repudio
- **AES** (simétrico, rápido) · **RSA** (asimétrico, claves y firmas) · **SHA-256** (hash)
- **TLS/HTTPS 443 · SSH 22 · IPsec** (AH, ESP; transporte y túnel)
- **Firewall:** paquetes, stateful, proxy · **DMZ** para servidores públicos
> Narración: Para llevar al examen. Los servicios son confidencialidad, integridad, autenticación y no repudio. A E S es simétrico y rápido; R S A es asimétrico, para claves y firmas; S H A doscientos cincuenta y seis es hash. T L S, en H T T P S, usa el puerto cuatrocientos cuarenta y tres; S S H, el veintidós; e I P sec tiene A H y E S P, con modos transporte y túnel. Y el firewall puede ser de paquetes, stateful o proxy, con la D M Z para servidores públicos.

## 06 - Ataques comunes en redes IP
*Spec:* `specs/Tecnología IP - 06 - Ataques comunes en redes IP.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### ==Ataques== comunes en redes IP
*Sniffers · spoofing · MITM · DoS/DDoS · contramedidas*
<sub>Repaso privados · Tecnología IP</sub>
> Narración: Repaso de tecnología I P. Tema seis: ataques comunes en redes I P y cómo defenderse. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Rastreadores (sniffers) y suplantación de IP
**Sniffer (captura de tráfico)**
- **Captura paquetes** que pasan por la red (NIC en **modo promiscuo**)
- Expone datos **en claro**: **HTTP, FTP, Telnet, SMTP**
- Herramientas legítimas de diagnóstico: **Wireshark, tcpdump**
- Ataque **pasivo**: difícil de detectar
**Suplantación de IP (IP spoofing)**
- Se **falsifica la IP de origen** del paquete
- Oculta al atacante o **se hace pasar por otro equipo**
- Base de **ataques DoS por reflexión**
- Funciona mejor sobre **UDP** que sobre TCP (que exige el saludo)
> Narración: Un sniffer captura los paquetes que pasan por la red, con la tarjeta en modo promiscuo. Expone datos en claro, como H T T P, F T P, Telnet y S M T P. Sus herramientas son legítimas para diagnóstico, como Wireshark y tcpdump. Es un ataque pasivo, difícil de detectar. En la suplantación de I P se falsifica la I P de origen del paquete. Oculta al atacante o lo hace pasar por otro equipo. Es la base de los ataques D o S por reflexión, y funciona mejor sobre U D P que sobre TCP, que exige el saludo.

### ARP spoofing y ataque del hombre en el medio (MITM)
1. **1. ARP no autentica las respuestas** — Cualquier equipo puede anunciar «esta IP es mi MAC»
2. **2. El atacante envía respuestas ARP falsas** — Asocia su MAC con la IP del gateway
3. **3. Las víctimas envían su tráfico al atacante** — Este se coloca en medio de la comunicación
4. **4. El atacante lee o modifica y reenvía** — La víctima casi no nota el cambio
> Narración: ARP spoofing y ataque del hombre en el medio. Uno: ARP no autentica las respuestas; cualquier equipo puede anunciar que una I P es su M A C. Dos: el atacante envía respuestas ARP falsas y asocia su M A C con la I P del gateway. Tres: las víctimas envían su tráfico al atacante, que se coloca en medio. Y cuatro: el atacante lee o modifica el tráfico y lo reenvía, y la víctima casi no nota el cambio.

### Ataques de denegación de servicio (DoS / DDoS)
| Ataque | Cómo funciona | Efecto |
|---|---|---|
| **DoS** | Un solo origen **agota recursos** o ancho de banda | El servicio deja de responder |
| **DDoS** | **Muchos orígenes** coordinados (**botnet**) | Mucho más difícil de bloquear |
| **SYN flood** | Envía **muchos SYN sin completar** el saludo de 3 vías | Se llena la tabla de **conexiones semiabiertas** |
| **Amplificación / reflexión** | Pequeña consulta con **IP origen falsa (la víctima)** a servidores **DNS o NTP** | La **respuesta grande** inunda a la víctima |

*Nota:* Factor de amplificación = tamaño de la respuesta ÷ tamaño de la consulta
> Narración: En un D o S, un solo origen agota recursos o ancho de banda y el servicio deja de responder. En un D D o S hay muchos orígenes coordinados, una botnet, y es mucho más difícil de bloquear. En un S Y N flood se envían muchos S Y N sin completar el saludo de tres vías y se llena la tabla de conexiones semiabiertas. Y en la amplificación o reflexión, una consulta pequeña con I P de origen falsa, la de la víctima, se envía a servidores D N S o N T P, y la respuesta grande inunda a la víctima. El factor de amplificación es el tamaño de la respuesta entre el de la consulta.

### Contramedidas
| Amenaza | Contramedida |
|---|---|
| **Sniffers** | **Cifrar** (TLS, SSH, IPsec); switches en lugar de hubs; **802.1X** |
| **IP spoofing** | **Filtrado de ingreso y egreso** (BCP 38), **uRPF**, ACL anti-spoofing |
| **ARP spoofing / MITM** | **Dynamic ARP Inspection**, **DHCP snooping**, VLAN, cifrado |
| **DoS / SYN flood** | **SYN cookies**, **límites de tasa**, servicios anti-DDoS |
| **Detección** | **IDS** (detecta y alerta) · **IPS** (en línea, **bloquea**) |

*Nota:* Además: segmentación (VLAN, DMZ), parches y mínimo privilegio
> Narración: Contramedidas. Para sniffers: cifrar, con T L S, S S H e I P sec, usar switches en lugar de hubs y 802 punto 1 X. Para I P spoofing: filtrado de ingreso y egreso, B C P treinta y ocho, u R P F y A C L anti spoofing. Para ARP spoofing: Dynamic ARP Inspection, D H C P snooping, V LAN y cifrado. Para D o S y S Y N flood: S Y N cookies, límites de tasa y servicios anti D D o S. Y para detección: el I D S detecta y alerta; el I P S está en línea y bloquea. Además: segmentación, parches y mínimo privilegio.

### Quiz: Un ataque SYN flood busca:
- a) Robar contraseñas
- b) Cifrar el tráfico
- c) Agotar recursos con conexiones semiabiertas
- d) Suplantar la MAC
**Correcta: c** — Llena la tabla de conexiones sin completar el saludo.

### Quiz: La mejor defensa contra un sniffer en una red que usa HTTP, FTP y Telnet es:
- a) Cifrar el tráfico (HTTPS, SFTP, SSH)
- b) Aumentar el ancho de banda
- c) Cambiar de color los cables
- d) Usar más hubs
**Correcta: a** — Si el contenido está cifrado, la captura no revela datos.

### Quiz: El ARP spoofing permite al atacante:
- a) Aumentar el TTL
- b) Eliminar el firewall
- c) Cambiar la máscara de subred
- d) Ponerse en medio de la comunicación (MITM)
**Correcta: d** — Asocia su MAC con la IP de otro equipo.

### Caso práctico
**Enunciado:** Un atacante envía consultas DNS de 60 bytes con IP origen falsa (la de la víctima); cada respuesta mide 3 000 bytes. Genera 10 Mbps de consultas. (1) ¿Factor de amplificación? (2) ¿Tráfico que recibe la víctima? (3) ¿Por qué necesita falsificar la IP? (4) Dos contramedidas. ==Resuelva.==
**Solución:**
- (1) **3 000 ÷ 60 = 50×**
- (2) **10 Mbps × 50 = 500 Mbps**
- (3) Para que el servidor **responda a la víctima**, no al atacante
- (4) **Filtrado anti-spoofing (BCP 38)** y **limitar la tasa / cerrar resolvers abiertos**

### Resumen para el examen
- **Sniffer:** captura tráfico en claro → **cifrar**
- **IP spoofing:** falsifica el origen → **filtrado de ingreso/egreso**
- **ARP spoofing/MITM:** MAC falsa → **DAI, DHCP snooping**
- **DoS/DDoS/SYN flood/amplificación** → **SYN cookies, límites de tasa** · **IDS** detecta, **IPS** bloquea
> Narración: Para llevar al examen. El sniffer captura tráfico en claro: se combate cifrando. El I P spoofing falsifica el origen: se combate con filtrado de ingreso y egreso. El ARP spoofing y el M I T M usan una M A C falsa: se combaten con D A I y D H C P snooping. Los ataques D o S, D D o S, S Y N flood y amplificación se combaten con S Y N cookies y límites de tasa. Y el I D S detecta; el I P S bloquea.

## 07 - Almacenamiento en red: SAN, iSCSI, NAS y RAID
*Spec:* `specs/Tecnología IP - 07 - Almacenamiento en red: SAN, iSCSI, NAS y RAID.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Almacenamiento en red: ==SAN, iSCSI, NAS y RAID==
*Bloques vs archivos · niveles RAID · continuidad del servicio*
<sub>Repaso privados · Tecnología IP</sub>
> Narración: Repaso de tecnología I P. Tema siete: almacenamiento en red, con S A N, i S C S I, N A S y R A I D. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### NAS vs SAN
**NAS (Network Attached Storage)**
- Entrega **archivos** sobre la **LAN** (Ethernet/IP)
- Protocolos: **NFS** (Linux/Unix) y **SMB/CIFS** (Windows)
- El **dispositivo gestiona** el sistema de archivos
- **Fácil y económico**; ideal para compartir documentos
**SAN (Storage Area Network)**
- Entrega **bloques** (discos en bruto) por una **red dedicada**
- Tecnologías: **Fibre Channel** o **iSCSI**
- El **servidor** crea su propio sistema de archivos
- **Alto rendimiento**; bases de datos y virtualización
> Narración: La N A S entrega archivos sobre la L A N. Usa los protocolos N F S, para Linux y Unix, y S M B o C I F S, para Windows. El dispositivo gestiona el sistema de archivos. Es fácil y económica, ideal para compartir documentos. La S A N entrega bloques, es decir discos en bruto, por una red dedicada, con Fibre Channel o i S C S I. El servidor crea su propio sistema de archivos. Ofrece alto rendimiento: bases de datos y virtualización.

### iSCSI: SCSI sobre TCP/IP
**Initiator → Red IP → Target → LUN**
- **Initiator**: Servidor que pide el disco
- **Red IP**: Ethernet, TCP puerto 3260
- **Target**: Almacenamiento que ofrece LUN
- **LUN**: Se ve como disco local
*Ventaja: usa la infraestructura Ethernet/IP existente, más económica que Fibre Channel*
> Narración: i S C S I transporta comandos S C S I sobre TCP I P. El initiator es el servidor que pide el disco. La red I P usa Ethernet y el puerto tres mil doscientos sesenta de TCP. El target es el almacenamiento, que ofrece unidades lógicas, L U N. Y la L U N se ve como un disco local. Su ventaja: usa la infraestructura Ethernet e I P existente, más económica que Fibre Channel.

### Niveles RAID
| Nivel | Técnica | Capacidad útil (n discos de S) | Tolera |
|---|---|---|---|
| **RAID 0** | **Striping** (reparte datos) | **n × S** | **Ningún** fallo |
| **RAID 1** | **Espejo** (copia) | **S** (con 2 discos) | **1** disco |
| **RAID 5** | **Paridad distribuida** | **(n − 1) × S** (mín. 3) | **1** disco |
| **RAID 6** | **Doble paridad** | **(n − 2) × S** (mín. 4) | **2** discos |
| **RAID 10** | **Espejos + striping** | **n × S / 2** (mín. 4) | **1** por cada espejo |

*Nota:* RAID 0 = rendimiento · RAID 1 = redundancia · RAID 5 = equilibrio
> Narración: RAID cero usa striping, reparte los datos: capacidad n por S, y no tolera ningún fallo. RAID uno es un espejo: capacidad S con dos discos, y tolera un disco. RAID cinco usa paridad distribuida: capacidad n menos uno por S, con mínimo tres discos, y tolera un disco. RAID seis usa doble paridad: n menos dos por S, y tolera dos discos. Y RAID diez combina espejos con striping: n por S entre dos, con mínimo cuatro discos, y tolera uno por cada espejo. RAID cero es rendimiento, RAID uno redundancia y RAID cinco equilibrio.

### RAID por software en GNU/Linux (mdadm)
| Tarea | Comando de ejemplo |
|---|---|
| **Crear** un RAID 5 con 3 discos | `mdadm --create /dev/md0 --level=5 --raid-devices=3 /dev/sdb /dev/sdc /dev/sdd` |
| **Ver el estado** | `cat /proc/mdstat` · `mdadm --detail /dev/md0` |
| **Dar formato y montar** | `mkfs.ext4 /dev/md0` → `mount /dev/md0 /datos` |
| **Simular un fallo** y reemplazar | `mdadm /dev/md0 --fail /dev/sdc` → `--remove` → `--add /dev/sde` |

*Nota:* Tarea 4 del curso: almacenamiento RAID con GNU/Linux
> Narración: RAID por software en GNU Linux, con m d a d m. Para crear un RAID cinco con tres discos, se usa mdadm create, con level igual a cinco y los dispositivos. Para ver el estado, cat barra proc barra m d stat o mdadm detail. Luego se da formato con mkfs y se monta. Y para simular un fallo se usa fail, luego remove y add con el disco de reemplazo. Es la tarea cuatro del curso.

### Seguridad, integridad y continuidad del servicio
**Protección de datos**
- **RAID no es un respaldo**: protege de fallo de disco, no de borrados ni ransomware
- **Regla 3-2-1:** **3** copias, en **2** medios distintos, **1** fuera del sitio
- **Cifrado** de datos y de respaldos
- Control de acceso y **verificación de integridad** (hash)
**Continuidad del servicio**
- **Alta disponibilidad (HA):** componentes **redundantes** (fuentes, rutas, nodos)
- **RPO:** pérdida de datos aceptable (tiempo)
- **RTO:** tiempo máximo para **recuperar el servicio**
- **Plan de recuperación ante desastres** y pruebas periódicas
> Narración: RAID no es un respaldo: protege de un fallo de disco, no de borrados ni de ransomware. La regla tres dos uno: tres copias, en dos medios distintos, una fuera del sitio. Además, cifrado de datos y respaldos, control de acceso y verificación de integridad con hash. Para la continuidad: alta disponibilidad con componentes redundantes, como fuentes, rutas y nodos. El R P O es la pérdida de datos aceptable, en tiempo. El R T O es el tiempo máximo para recuperar el servicio. Y un plan de recuperación ante desastres, con pruebas periódicas.

### Quiz: ¿Cuál es la diferencia principal entre NAS y SAN?
- a) NAS entrega archivos; SAN entrega bloques
- b) NAS usa solo Fibre Channel
- c) SAN no usa red
- d) NAS entrega bloques; SAN entrega archivos
**Correcta: a** — NAS = nivel de archivo; SAN = nivel de bloque.

### Quiz: Con 5 discos de 1 TB en RAID 5, la capacidad útil es:
- a) 5 TB
- b) 3 TB
- c) 2,5 TB
- d) 4 TB
**Correcta: d** — (n − 1) × S = 4 × 1 TB = 4 TB.

### Quiz: ¿Qué nivel RAID reparte datos sin ninguna redundancia?
- a) RAID 1
- b) RAID 0
- c) RAID 5
- d) RAID 10
**Correcta: b** — RAID 0 es striping puro: más velocidad, ninguna tolerancia a fallos.

### Caso práctico
**Enunciado:** Una empresa tiene 4 discos de 2 TB. (1) Capacidad útil con RAID 0, RAID 5 y RAID 10. (2) ¿Cuál tolera un disco fallado sin perder datos? (3) ¿Qué protocolo y componentes usaría para ofrecer el disco por la red IP existente? (4) ¿Basta el RAID para proteger ante un ransomware? ==Resuelva.==
**Solución:**
- (1) **RAID 0:** 4 × 2 = **8 TB** · **RAID 5:** 3 × 2 = **6 TB** · **RAID 10:** 4 × 2 / 2 = **4 TB**
- (2) **RAID 5** y **RAID 10** (RAID 0 no tolera ninguno)
- (3) **iSCSI**: servidor **initiator** y almacenamiento **target** con una **LUN**
- (4) **No**: se requiere **respaldo 3-2-1**, idealmente **fuera de línea**

### Resumen para el examen
- **NAS:** archivos (NFS/SMB) · **SAN:** bloques, red dedicada (FC/iSCSI)
- **iSCSI:** SCSI sobre TCP/IP · initiator ↔ target · LUN
- **RAID 0** n·S · **RAID 1** S · **RAID 5** (n−1)·S · **RAID 10** n·S/2
- **RAID ≠ respaldo** (3-2-1) · HA, RPO y RTO
> Narración: Para llevar al examen. N A S entrega archivos, con N F S y S M B; S A N entrega bloques, por una red dedicada, con Fibre Channel o i S C S I. i S C S I es S C S I sobre TCP I P, con initiator, target y L U N. RAID cero da n por S; RAID uno, S; RAID cinco, n menos uno por S; y RAID diez, n por S entre dos. Y RAID no es un respaldo: usa la regla tres dos uno, y piensa en alta disponibilidad, R P O y R T O.

## 08 - Internet de las Cosas (IoT)
*Spec:* `specs/Tecnología IP - 08 - Internet de las Cosas (IoT).json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Internet de las ==Cosas (IoT)==
*Arquitectura · tecnologías de acceso · MQTT y CoAP · retos*
<sub>Repaso privados · Tecnología IP</sub>
> Narración: Repaso de tecnología I P. Tema ocho: Internet de las Cosas, I o T. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Arquitectura básica de IoT
**Dispositivos → Gateway → Red → Nube → Aplicación**
- **Dispositivos**: Sensores y actuadores
- **Gateway**: Traduce protocolos y agrega
- **Red**: Wi-Fi, celular, LPWAN
- **Nube**: Almacena y analiza
- **Aplicación**: Paneles y decisiones
*Sensor: mide (temperatura, humedad) · Actuador: actúa (válvula, relé, motor)*
> Narración: La arquitectura básica de I o T: los dispositivos, con sensores y actuadores; el gateway, que traduce protocolos y agrega datos; la red, que puede ser Wi Fi, celular o L P W A N; la nube, que almacena y analiza; y la aplicación, con paneles y decisiones. El sensor mide, por ejemplo temperatura o humedad; el actuador actúa, por ejemplo una válvula, un relé o un motor.

### Tecnologías de comunicación comunes
| Tecnología | Alcance | Velocidad | Consumo |
|---|---|---|---|
| **Wi-Fi** | ~100 m | Alta (Mbps) | Alto |
| **BLE** | 10–100 m | 1–2 Mbps | **Muy bajo** |
| **Zigbee** | 10–100 m (**malla**) | 250 kbps | **Bajo** |
| **LoRaWAN** | **2–15 km** | 0,3–50 kbps | **Muy bajo** |
| **NB-IoT** | Cobertura **celular** | Decenas de kbps | **Bajo** |

*Nota:* LPWAN (LoRaWAN, NB-IoT): largo alcance, baja velocidad, baterías de años. Usos: Wi-Fi cámaras · BLE wearables · Zigbee domótica · LoRaWAN agricultura · NB-IoT medidores
> Narración: Wi Fi: alcance de unos cien metros, velocidad alta, consumo alto; sirve para cámaras y domótica con corriente. B L E, Bluetooth de bajo consumo: de diez a cien metros, uno a dos megabits, consumo muy bajo; para dispositivos vestibles y balizas. Zigbee, basado en ochocientos dos punto quince punto cuatro: topología de malla, doscientos cincuenta kilobits, consumo bajo; para iluminación y sensores en casa. LoRaWAN: alcance de kilómetros, de cero coma tres a cincuenta kilobits, consumo muy bajo; para agricultura y ciudades inteligentes. Y N B I o T: cobertura celular, espectro licenciado, consumo bajo; para medidores y rastreo. L P W A N significa largo alcance, baja velocidad y baterías de años.

### Protocolos de aplicación ligeros
**MQTT (publish/subscribe)**
- Usa un **broker** central; los clientes **publican** y se **suscriben** a **temas (topics)**
- Corre sobre **TCP**: puerto **1883** (**8883** con TLS)
- **QoS 0, 1 y 2** (a lo sumo una vez, al menos una, exactamente una)
- Cabecera mínima de **2 bytes**; ideal para redes inestables
**CoAP (Constrained Application Protocol)**
- Modelo **cliente/servidor** tipo **REST** (GET, POST, PUT, DELETE)
- Corre sobre **UDP**: puerto **5683**
- Pensado para **dispositivos muy limitados**
- Soporta **observación** de recursos y **multicast**
> Narración: MQTT usa un broker central: los clientes publican y se suscriben a temas. Corre sobre TCP, puerto mil ochocientos ochenta y tres, u ocho mil ochocientos ochenta y tres con T L S. Tiene tres niveles de calidad de servicio: cero, a lo sumo una vez; uno, al menos una vez; y dos, exactamente una vez. Su cabecera mínima es de dos bytes; es ideal para redes inestables. CoAP usa un modelo cliente servidor tipo REST, con GET, POST, PUT y DELETE. Corre sobre U D P, puerto cinco mil seiscientos ochenta y tres. Está pensado para dispositivos muy limitados, y soporta observación de recursos y multicast.

### Retos de IoT
| Reto | Problema | Mitigación |
|---|---|---|
| **Seguridad** | Contraseñas por defecto, firmware sin parches, tráfico sin cifrar | **TLS**, credenciales únicas, **actualizaciones OTA**, **segmentación** (VLAN) |
| **Energía** | Baterías limitadas | **Modo de reposo**, **ciclo de trabajo bajo**, LPWAN |
| **Escalabilidad** | Miles o millones de dispositivos | **Brokers** y plataformas en la **nube**, IPv6 |
| **Interoperabilidad** | Múltiples fabricantes y protocolos | **Estándares** abiertos y **gateways** |

*Nota:* Proyecto del curso: integración de IoT a un sistema de gestión de recursos
> Narración: Retos de I o T. Seguridad: contraseñas por defecto, firmware sin parches y tráfico sin cifrar; se mitiga con T L S, credenciales únicas, actualizaciones O T A y segmentación. Energía: baterías limitadas; se mitiga con modo de reposo, ciclo de trabajo bajo y L P W A N. Escalabilidad: miles o millones de dispositivos; con brokers y plataformas en la nube, e I P v seis. E interoperabilidad: múltiples fabricantes; con estándares abiertos y gateways. El proyecto del curso integra I o T a un sistema de gestión de recursos.

### Quiz: En MQTT, los mensajes se intercambian a través de:
- a) Un broker, mediante publicación y suscripción a temas
- b) Una conexión directa punto a punto
- c) Un servidor DNS
- d) Un router sin estado
**Correcta: a** — El broker recibe lo publicado y lo reparte a los suscriptores.

### Quiz: Para sensores agrícolas dispersos en 5 km, con batería y pocos datos, conviene:
- a) Wi-Fi
- b) Ethernet
- c) Bluetooth clásico
- d) LoRaWAN
**Correcta: d** — LoRaWAN: largo alcance, bajo consumo y baja velocidad.

### Quiz: CoAP se caracteriza por usar:
- a) TCP y publicación/suscripción
- b) UDP y un modelo tipo REST
- c) ICMP
- d) SMTP
**Correcta: b** — CoAP corre sobre UDP, puerto 5683, con GET/POST/PUT/DELETE.

### Caso práctico
**Enunciado:** Una finca instala sensores de humedad que envían 100 bytes cada 10 minutos; cada sensor tiene una batería de 2 000 mAh y consume en promedio 0,1 mA. (1) ¿Cuántos mensajes al día? (2) ¿Cuántos bytes al día? (3) ¿Cuánto dura la batería? (4) ¿Qué tecnología de red y qué protocolo sugiere? ==Resuelva.==
**Solución:**
- (1) **24 × 6 = 144 mensajes** al día
- (2) **144 × 100 = 14 400 bytes** (≈ 14 KB) al día
- (3) **2 000 mAh ÷ 0,1 mA = 20 000 h ≈ 833 días ≈ 2,3 años**
- (4) **LoRaWAN** (largo alcance, bajo consumo) y **MQTT** (ligero, pub/sub)

### Resumen para el examen
- **Arquitectura:** dispositivos → gateway → red → nube → aplicación
- **Tecnologías:** Wi-Fi, BLE, Zigbee, **LoRaWAN**, **NB-IoT** (LPWAN: largo alcance, bajo consumo)
- **MQTT** (TCP, pub/sub, broker, QoS 0/1/2) · **CoAP** (UDP, tipo REST)
- **Retos:** seguridad, energía, escalabilidad e interoperabilidad
> Narración: Para llevar al examen. La arquitectura es dispositivos, gateway, red, nube y aplicación. Las tecnologías son Wi Fi, B L E, Zigbee, LoRaWAN y N B I o T; las L P W A N dan largo alcance y bajo consumo. MQTT usa TCP con publicación y suscripción, broker y calidad de servicio cero, uno y dos; CoAP usa U D P con modelo tipo REST. Y los retos son seguridad, energía, escalabilidad e interoperabilidad.

## 09 - Virtualización, contenedores y computación en la nube
*Spec:* `specs/Tecnología IP - 09 - Virtualización, contenedores y computación en la nube.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### ==Virtualización==, contenedores y nube
*Hipervisores · Docker · IaaS/PaaS/SaaS · tipos de nube · alta disponibilidad*
<sub>Repaso privados · Tecnología IP</sub>
> Narración: Repaso de tecnología I P. Tema nueve: virtualización, contenedores y computación en la nube. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Hipervisores: tipo 1 vs tipo 2
**Tipo 1 (bare-metal)**
- Se instala **directamente sobre el hardware**
- **Mejor rendimiento y aislamiento**
- Ejemplos: **VMware ESXi, KVM, Xen, Hyper-V**
- Uso: **centros de datos** y producción
**Tipo 2 (hosted)**
- Corre **sobre un sistema operativo anfitrión**
- **Más capas** → menor rendimiento
- Ejemplos: **VirtualBox, VMware Workstation**
- Uso: **escritorio, laboratorio y pruebas**
> Narración: El hipervisor tipo uno, bare metal, se instala directamente sobre el hardware. Da mejor rendimiento y aislamiento. Ejemplos: VMware E S X i, K V M, Xen y Hyper V. Se usa en centros de datos y producción. El tipo dos, hosted, corre sobre un sistema operativo anfitrión. Tiene más capas, así que menor rendimiento. Ejemplos: VirtualBox y VMware Workstation. Se usa en escritorio, laboratorio y pruebas.

### Máquinas virtuales vs contenedores (Docker)
| Aspecto | Máquina virtual | Contenedor |
|---|---|---|
| **Sistema operativo** | **SO invitado completo** por VM | **Comparte el kernel** del host |
| **Tamaño** | **Gigabytes** | **Megabytes** |
| **Arranque** | **Minutos** | **Segundos** |
| **Aislamiento** | **Fuerte** (hardware virtual) | **Menor** (namespaces y cgroups) |
| **Densidad** | Decenas por servidor | **Cientos** por servidor |

*Nota:* Docker: Dockerfile → imagen → contenedor · Kubernetes orquesta contenedores
> Narración: En una máquina virtual, cada una tiene un sistema operativo invitado completo; el contenedor comparte el kernel del host. La máquina virtual pesa gigabytes y el contenedor, megabytes. La máquina virtual arranca en minutos y el contenedor, en segundos. El aislamiento es fuerte en la máquina virtual, por el hardware virtual, y menor en el contenedor, que usa namespaces y cgroups. Y la densidad: decenas de máquinas virtuales por servidor, contra cientos de contenedores. En Docker, un Dockerfile genera una imagen, y la imagen se ejecuta como contenedor. Kubernetes orquesta contenedores.

### Modelos de servicio en la nube
| Modelo | Qué ofrece | Ejemplos | El cliente gestiona |
|---|---|---|---|
| **IaaS** | **Infraestructura**: servidores virtuales, red, almacenamiento | AWS EC2, Azure VMs, Google Compute | **SO, runtime, aplicación y datos** |
| **PaaS** | **Plataforma** para desarrollar y desplegar | Heroku, Azure App Service, App Engine | **Aplicación y datos** |
| **SaaS** | **Software** listo para usar | Gmail, Microsoft 365, Salesforce | **Solo uso y configuración** |

*Nota:* De IaaS a SaaS el cliente gestiona cada vez menos
> Narración: I a a S ofrece infraestructura: servidores virtuales, red y almacenamiento; por ejemplo A W S E C dos, Azure V Ms. El cliente gestiona el sistema operativo, el runtime, la aplicación y los datos. P a a S ofrece una plataforma para desarrollar y desplegar, como Heroku o Azure App Service; el cliente gestiona la aplicación y los datos. Y S a a S ofrece software listo para usar, como Gmail, Microsoft trescientos sesenta y cinco o Salesforce; el cliente solo usa y configura. De I a a S a S a a S, el cliente gestiona cada vez menos.

### Tipos de nube y características
| Tipo | Descripción |
|---|---|
| **Pública** | De un proveedor, **compartida entre muchos clientes** (AWS, Azure, GCP) |
| **Privada** | **Exclusiva de una organización**, en sitio o alojada |
| **Híbrida** | **Pública + privada** conectadas; los datos y cargas se mueven entre ambas |
| **Comunitaria** | Compartida por **varias organizaciones** con intereses comunes |

*Nota:* Características (NIST): autoservicio bajo demanda, acceso por red, recursos agrupados, elasticidad rápida y servicio medido
> Narración: La nube pública es de un proveedor y se comparte entre muchos clientes, como A W S, Azure y G C P. La privada es exclusiva de una organización, en sitio o alojada. La híbrida combina pública y privada, conectadas, y las cargas se mueven entre ambas. Y la comunitaria la comparten varias organizaciones con intereses comunes. Según el N I S T, las características son autoservicio bajo demanda, acceso por red, recursos agrupados, elasticidad rápida y servicio medido.

### Alta disponibilidad en sistemas distribuidos
**Técnicas**
- **Redundancia** de servidores, fuentes y enlaces
- **Balanceador de carga** que reparte el tráfico
- **Clúster y failover** (conmutación automática)
- **Replicación** de datos entre sitios o zonas
**Disponibilidad y caída anual**
- **99 %** → 3,65 días al año
- **99,9 %** → **8,76 horas** al año
- **99,99 %** → **52,6 minutos** al año
- **99,999 %** → **5,26 minutos** al año
> Narración: Las técnicas de alta disponibilidad son: redundancia de servidores, fuentes y enlaces; un balanceador de carga que reparte el tráfico; un clúster con failover, es decir conmutación automática; y replicación de datos entre sitios o zonas. La disponibilidad y la caída anual: noventa y nueve por ciento son tres coma sesenta y cinco días al año; noventa y nueve coma nueve, ocho coma setenta y seis horas; noventa y nueve coma noventa y nueve, cincuenta y dos coma seis minutos; y noventa y nueve coma noventa y nueve noventa y nueve, cinco coma veintiséis minutos.

### Quiz: ¿Cuál de estos es un hipervisor tipo 1 (bare-metal)?
- a) VirtualBox
- b) VMware Workstation
- c) Docker
- d) KVM
**Correcta: d** — KVM (como ESXi, Xen y Hyper-V) corre directo sobre el hardware.

### Quiz: Los contenedores se diferencian de las VM porque:
- a) Incluyen un SO completo cada uno
- b) Comparten el kernel del sistema anfitrión
- c) Siempre son más seguros
- d) Solo funcionan en la nube
**Correcta: b** — Por eso son más livianos y arrancan en segundos.

### Quiz: Microsoft 365 o Gmail son ejemplos del modelo:
- a) IaaS
- b) PaaS
- c) SaaS
- d) DaaS
**Correcta: c** — SaaS: software listo para usar por el cliente.

### Caso práctico
**Enunciado:** Una empresa quiere desplegar 20 microservicios y solo subir su código sin administrar servidores ni SO. Su servicio debe tener 99,9 % de disponibilidad. (1) ¿Qué hipervisor usaría un proveedor en su centro de datos? (2) ¿Máquinas virtuales o contenedores para los microservicios? (3) ¿Qué modelo de servicio encaja? (4) ¿Cuántas horas de caída al año permite 99,9 %? ==Resuelva.==
**Solución:**
- (1) **Tipo 1 (bare-metal)**: KVM, ESXi o Xen
- (2) **Contenedores** (Docker), orquestados con **Kubernetes**: livianos y rápidos
- (3) **PaaS**: solo se gestiona la **aplicación y los datos**
- (4) **0,1 % × 8 760 h = 8,76 horas** al año

### Resumen para el examen
- **Hipervisor tipo 1** (sobre hardware) · **tipo 2** (sobre un SO)
- **Contenedor:** comparte kernel, MB, segundos · **VM:** SO completo, GB, minutos
- **IaaS** (infraestructura) · **PaaS** (plataforma) · **SaaS** (software)
- **Nube:** pública, privada, híbrida, comunitaria · **HA:** redundancia, balanceo, failover
> Narración: Para llevar al examen. El hipervisor tipo uno corre sobre el hardware y el tipo dos, sobre un sistema operativo. El contenedor comparte el kernel, pesa megabytes y arranca en segundos; la máquina virtual tiene un sistema operativo completo, pesa gigabytes y arranca en minutos. I a a S es infraestructura, P a a S plataforma y S a a S software. La nube puede ser pública, privada, híbrida o comunitaria. Y la alta disponibilidad usa redundancia, balanceo y failover.

## 10 - Voz sobre IP (VoIP)
*Spec:* `specs/Tecnología IP - 10 - Voz sobre IP (VoIP).json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Voz sobre IP (==VoIP==)
*RTP/UDP · SIP · códecs · QoS · PBX IP*
<sub>Repaso privados · Tecnología IP</sub>
> Narración: Repaso de tecnología I P. Tema diez, el último: voz sobre I P, o VoIP. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Principio de VoIP
**Voz → Códec → Paquetización → Red IP → Receptor**
- **Voz**: Señal analógica del micrófono
- **Códec**: Digitaliza y comprime
- **Paquetización**: RTP / UDP / IP
- **Red IP**: Transporte de paquetes
- **Receptor**: Buffer, decodifica y reproduce
*La voz viaja en paquetes RTP sobre UDP; la señalización (SIP) establece la llamada*
> Narración: El principio de VoIP. La voz es la señal analógica del micrófono. El códec la digitaliza y la comprime. Luego se paquetiza con R T P, U D P e I P. La red I P transporta los paquetes. Y el receptor usa un buffer, decodifica y reproduce. La voz viaja en paquetes R T P sobre U D P; la señalización, con S I P, establece la llamada.

### Señalización y transporte de medios
**Señalización: SIP y H.323**
- **SIP** (Session Initiation Protocol): **texto**, tipo HTTP; puerto **5060** (UDP/TCP), **5061** con TLS
- Mensajes: **REGISTER**, **INVITE**, **ACK**, **BYE**
- Respuestas: **100 Trying**, **180 Ringing**, **200 OK**
- **H.323**: suite de la **ITU-T**, más antigua y compleja
**Medios: RTP / RTCP**
- **RTP** (Real-time Transport Protocol) lleva la **voz** sobre **UDP**
- Añade **número de secuencia** y **marca de tiempo**
- **RTCP** informa **calidad** (pérdida, jitter)
- Puertos **dinámicos** (p. ej. 10000–20000)
> Narración: S I P, Protocolo de Inicio de Sesión, es un protocolo de texto, parecido a H T T P, con puerto cinco mil sesenta, y cinco mil sesenta y uno con T L S. Sus mensajes son REGISTER, INVITE, ACK y BYE. Las respuestas: cien Trying, ciento ochenta Ringing y doscientos O K. H trescientos veintitrés es una suite de la I T U T, más antigua y compleja. R T P lleva la voz sobre U D P. Añade número de secuencia y marca de tiempo. R T C P informa la calidad, con pérdida y jitter. Y usa puertos dinámicos, por ejemplo de diez mil a veinte mil.

### Llamada SIP básica
1. **1. REGISTER** — El teléfono se registra en el servidor/PBX
2. **2. INVITE → 180 Ringing → 200 OK** — Llamante invita; el destino suena y contesta
3. **3. ACK** — Confirma; se abre el flujo RTP en ambos sentidos
4. **4. Conversación (RTP)** — Paquetes de voz cada 20 ms
5. **5. BYE → 200 OK** — Cualquiera termina la llamada
> Narración: Una llamada S I P básica. Uno: R E G I S T E R; el teléfono se registra en el servidor o P B X. Dos: I N V I T E; el llamante invita, el destino suena, con ciento ochenta Ringing, y contesta, con doscientos O K. Tres: A C K, que confirma, y se abre el flujo R T P en ambos sentidos. Cuatro: la conversación, con paquetes de voz cada veinte milisegundos. Y cinco: B Y E, con doscientos O K, y cualquiera termina la llamada.

### Códecs de voz
| Códec | Velocidad | Calidad | Payload cada 20 ms |
|---|---|---|---|
| **G.711** (PCM, µ-law/A-law) | **64 kbps** | Alta (calidad telefónica) | **160 bytes** |
| **G.729** | **8 kbps** | Buena, con compresión | **20 bytes** |
| **G.722** | 64 kbps | Banda ancha (HD voice) | 160 bytes |
| **Opus** | 6–510 kbps (variable) | Muy alta, adaptable | Variable |

*Nota:* G.711 = 8 000 muestras/s × 8 bits = 64 kbps (PCM)
> Narración: G punto setecientos once, P C M con ley mu o ley A: sesenta y cuatro kilobits, calidad alta, calidad telefónica, con ciento sesenta bytes cada veinte milisegundos. G punto setecientos veintinueve: ocho kilobits, buena calidad con compresión, con veinte bytes. G punto setecientos veintidós: sesenta y cuatro kilobits, banda ancha, voz H D. Y Opus: de seis a quinientos diez kilobits, variable, muy alta calidad y adaptable. G setecientos once es ocho mil muestras por segundo por ocho bits: sesenta y cuatro kilobits.

### Ancho de banda por llamada
- Paquetes por segundo: `pps = 1 000 ms ÷ intervalo de paquetización` — 20 ms → 50 paquetes por segundo
- Tamaño por paquete: `payload + 12 (RTP) + 8 (UDP) + 20 (IP) = payload + 40 bytes` — Ethernet suma 18 bytes más
- Ancho de banda (capa IP): `G.711: 200 B × 8 × 50 = 80 kbps · G.729: 60 B × 8 × 50 = 24 kbps`
> Narración: Los paquetes por segundo son mil milisegundos entre el intervalo de paquetización: con veinte milisegundos, cincuenta paquetes por segundo. El tamaño por paquete es el payload más doce de R T P, ocho de U D P y veinte de I P: payload más cuarenta bytes; Ethernet suma dieciocho más. Y el ancho de banda en la capa I P: con G setecientos once, doscientos bytes por ocho por cincuenta, ochenta kilobits; con G setecientos veintinueve, sesenta bytes por ocho por cincuenta, veinticuatro kilobits.

### QoS para voz y PBX IP
| Parámetro | Objetivo recomendado |
|---|---|
| **Latencia (un sentido)** | **< 150 ms** (ITU-T G.114) |
| **Jitter** | **< 30 ms** (se compensa con un *jitter buffer*) |
| **Pérdida de paquetes** | **< 1 %** |
| **Calidad percibida (MOS)** | **4,0 – 4,5** buena (escala de 1 a 5) |
| **PBX IP** | **Asterisk / FreePBX**: centralita por software; extensiones, troncales SIP, IVR, colas |

*Nota:* Se marca la voz con DSCP EF (46) y se prioriza en la red (QoS)
> Narración: Para la calidad de servicio de voz: latencia en un sentido menor de ciento cincuenta milisegundos, según la I T U T G punto ciento catorce. Jitter menor de treinta milisegundos, que se compensa con un jitter buffer. Pérdida de paquetes menor del uno por ciento. Calidad percibida, M O S, de cuatro a cuatro coma cinco, en una escala de uno a cinco. Y la P B X I P, como Asterisk o FreePBX, es una centralita por software, con extensiones, troncales S I P, I V R y colas. Se marca la voz con D S C P E F, cuarenta y seis, y se prioriza en la red.

### Quiz: ¿Qué protocolo se usa para señalización (establecer y terminar llamadas) en VoIP?
- a) SIP
- b) RTP
- c) DNS
- d) ICMP
**Correcta: a** — SIP (INVITE, BYE…) establece y termina las sesiones; RTP lleva la voz.

### Quiz: El códec G.711 genera una velocidad de:
- a) 8 kbps
- b) 16 kbps
- c) 32 kbps
- d) 64 kbps
**Correcta: d** — 8 000 muestras/s × 8 bits = 64 kbps.

### Quiz: La latencia máxima recomendada en un sentido para voz es:
- a) 50 ms
- b) 150 ms
- c) 500 ms
- d) 1 s
**Correcta: b** — ITU-T G.114: menos de 150 ms en un sentido.

### Caso práctico
**Enunciado:** Una oficina tendrá 10 llamadas simultáneas con paquetización de 20 ms. (1) ¿Cuántos bytes mide un paquete G.711 en la capa IP? (2) ¿Ancho de banda por llamada? (3) ¿Total de 10 llamadas con G.711 y con G.729 (60 B por paquete)? (4) ¿Qué protocolos establecen la llamada y transportan la voz? ==Resuelva.==
**Solución:**
- (1) **160 + 40 = 200 bytes** por paquete (RTP 12 + UDP 8 + IP 20)
- (2) **200 × 8 × 50 pps = 80 kbps** por llamada
- (3) **G.711: 10 × 80 = 800 kbps** · **G.729: 10 × (60 × 8 × 50 = 24 kbps) = 240 kbps**
- (4) **SIP** (INVITE, 200 OK, ACK, BYE) establece; **RTP sobre UDP** transporta la voz

### Resumen para el examen
- **VoIP:** voz digitalizada → paquetes **RTP/UDP/IP**; señalización **SIP** (5060) o H.323
- **G.711 = 64 kbps** (160 B/20 ms) · **G.729 = 8 kbps** (20 B/20 ms)
- **Paquete** = payload + **40 B** (RTP+UDP+IP) · G.711 ≈ **80 kbps** por llamada
- **QoS:** latencia **< 150 ms**, jitter **< 30 ms**, pérdida **< 1 %** · **PBX IP:** Asterisk/FreePBX
> Narración: Para llevar al examen. VoIP digitaliza la voz y la envía en paquetes R T P, U D P e I P, con señalización S I P, puerto cinco mil sesenta, o H trescientos veintitrés. G setecientos once son sesenta y cuatro kilobits, y G setecientos veintinueve, ocho. Un paquete es el payload más cuarenta bytes; G setecientos once usa unos ochenta kilobits por llamada. Y la calidad de servicio pide latencia menor de ciento cincuenta milisegundos, jitter menor de treinta y pérdida menor del uno por ciento. La P B X I P puede ser Asterisk o FreePBX.


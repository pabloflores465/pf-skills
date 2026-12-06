<!-- hash: f0c512979613 -->
# Redes de Telecomunicaciones — resumen para MVP

## 01 - Fundamentos: telecomunicaciones, organismos y modelos OSI - TCP-IP

**Conceptos clave**
- Telecomunicaciones: transmisión de voz, imagen y datos; red = hardware + software; datos en binario o ASCII.
- Organismos: ITU, ISO (modelo OSI), IEEE (Ethernet, WLAN), IETF (protocolos de Internet, RFC), ICANN/IANA (nombres y números), ANSI y EIA/TIA (cableado), ARIN (registro de direcciones), ISOC.
- OSI: 1 Física (bits; RJ45, V.35, RS232), 2 Enlace (tramas, MAC, detección de errores), 3 Red (paquetes, IP, rutas, congestión), 4 Transporte (segmentos, retransmisión, orden), 5 Sesión (establece/controla/termina conexiones), 6 Presentación (codificación, compresión, cifrado), 7 Aplicación (correo, transferencia de archivos, terminal virtual).
- TCP/IP, 4 capas: Aplicación (OSI 5–7), Transporte (OSI 4: TCP y UDP), Internet (OSI 3: IP), Acceso a red (OSI 1–2).

**Reglas aplicables a un producto de software**
- Cifra los mensajes antes de enviarlos (función de la capa de presentación).
- Gestiona explícitamente el ciclo de vida de las conexiones: establecer, controlar y terminar.
- Usa un transporte con entrega garantizada y orden (TCP) cuando el dato no puede perderse; documenta dónde se usa UDP.
- Basa los protocolos de integración en estándares publicados (RFC de la IETF, IEEE).

**Artefactos sugeridos**
- Tabla de mapeo OSI ↔ TCP/IP con la tecnología del producto en cada capa.
- Diagrama del recorrido de una petición (p. ej. un correo) capa por capa.

## 02 - Diseño jerárquico de redes y tipos de equipos

**Conceptos clave**
- Topologías: bus, estrella, anillo, malla. Factores: interferencia, colisiones, ancho de banda, rutas, redundancia, sobrecarga, escalabilidad.
- Tres capas: Acceso (entrada, control de acceso, AAA = autenticación, autorización y contabilización, filtrado, WLAN); Distribución (políticas, dominios de broadcast); Núcleo (backbone, muy disponible y redundante, no manipula tráfico).
- Equipos: standalone (redes pequeñas, uplink), stackable (una sola IP de gestión, alta densidad), chasis (modular, backplane, core).
- Sobresuscripción = capacidad total de puertos de acceso ÷ capacidad del uplink; 24 × 1 Gbps / 10 Gbps = 2,4 : 1; 48 × 1 / 10 = 4,8 : 1; mayor relación → más congestión en pico.
- Pasos: requisitos → tipo de red (LAN/WAN/PAN) → topología → equipos → configurar y probar → monitorear.

**Reglas aplicables a un producto de software**
- Aplica AAA (autenticación, autorización y contabilización/registro) en el punto de entrada del sistema.
- Aplica las políticas en una capa intermedia y mantén el núcleo sin lógica de manipulación, redundante y altamente disponible.
- Calcula la relación de sobresuscripción entre capacidad de entrada y capacidad del enlace de salida y documenta el umbral aceptado.
- Incluye "monitorear y administrar" como paso obligatorio después de desplegar.

**Artefactos sugeridos**
- Diagrama de arquitectura en tres capas (acceso, distribución, núcleo).
- Cálculo de sobresuscripción.

## 03 - Dimensionamiento, intensidad de tráfico y grado de servicio (QoS)

**Conceptos clave**
- Intensidad de tráfico en bps, Bps, pps; se mide con analizadores, software de monitoreo o estadísticas de equipos; usos: dimensionar, optimizar, facturar por uso, controlar congestión.
- `tráfico = usuarios × ancho de banda por usuario`; `1 Byte = 8 bits` → 100 Mbps = 12,5 MBps; Erlang `A = λ × h`.
- Ejemplo: 100 PCs × 100 Mbps = 10 Gbps peor caso; LAN en estrella, switch capa 3 de 1 Gbps, router y firewall.
- Subred por área: 168.90.5.0/24, .6.0/24, .7.0/24; cada /24 admite 254 hosts.
- QoS: ancho de banda, tiempo de respuesta, disponibilidad, fiabilidad, seguridad; prioridad a voz y tiempo real. VoIP: latencia baja, poco jitter, mínima pérdida de paquetes, ancho de banda suficiente, control de congestión.
- Diseño RF: requisitos (capacidad, cobertura, calidad) → sistema → topología → interferencia → frecuencias y equipos → simular antes de implementar.

**Reglas aplicables a un producto de software**
- Dimensiona la capacidad con `usuarios × ancho de banda por usuario` en el peor caso y documenta el cálculo.
- Mide la intensidad de tráfico (peticiones o paquetes por segundo) con monitoreo continuo; úsala para dimensionar y, si aplica, para facturar por uso.
- Define QoS con métricas medibles y objetivo: latencia, jitter, pérdida, disponibilidad.
- Prioriza el tráfico de tiempo real (voz, videollamada) sobre el tráfico diferible.
- Segmenta por área/grupo con espacio para crecer (p. ej. /24 = 254 hosts).
- Simula o prueba la carga antes de implementar.
- Convierte unidades explícitamente (bits vs bytes, factor 8) en cálculos y en la UI.

**Artefactos sugeridos**
- Cálculo de tráfico agregado y tabla de subredes por área.
- Tabla de métricas QoS con objetivos.

## 04 - PCM: muestreo, cuantización y codificación

**Conceptos clave**
- Etapas: muestreo → cuantización → codificación → transmisión/almacenamiento → reconstrucción.
- Nyquist-Shannon `fs ≥ 2·fmax`; niveles `2^n`; tasa `R = fs × n`; voz: 8 000 × 8 = 64 kbps; 12 bits → 4 096 niveles, 96 kbps.
- Variantes: PCM (valor completo), DPCM (diferencias), Delta (1 bit, error de gran salto), Sigma-Delta (1 bit a alta frecuencia y filtrado).
- Aplicaciones: telefonía, radiodifusión, TV digital (audio PCM + video MPEG), CD/DVD, medicina.

**Reglas aplicables a un producto de software**
- Si el producto captura audio o señales, muestrea a `fs ≥ 2·fmax`.
- Calcula y documenta la tasa de bits `R = fs × n` para estimar almacenamiento y ancho de banda.
- Elige la resolución (bits por muestra) equilibrando resolución contra volumen de datos.

**Artefactos sugeridos**
- Cálculo de fs mínima, niveles y tasa de bits.

## 05 - ATM: conmutación de celdas

**Conceptos clave**
- Celdas de longitud fija enviadas de forma asíncrona; datos, voz y video con QoS predecible.
- Celda 53 bytes = 5 cabecera + 48 carga útil; sobrecarga 5/53 ≈ 9,4 %; cabecera con VPI + VCI + control.
- 53 bytes: compromiso entre 64 (EE. UU.) y 32 (Europa); retardo aceptable en telefonía 24 ms.
- VPI = camino virtual, VCI = circuito virtual; switches con tablas de conmutación.
- 155–622 Mbps; switch típico 16–32 nodos; componentes: switch, NIC, controlador ANIC, servidor de gestión; hoy reemplazado por Ethernet y MPLS.

**Reglas aplicables a un producto de software**
- Usa unidades de tamaño fijo y pequeño para el tráfico sensible a latencia para que no espere detrás de cargas grandes.
- Calcula la sobrecarga de cabecera (cabecera / tamaño total) de los mensajes del protocolo.

**Artefactos sugeridos**
- Cálculo de carga útil, cabecera y total para N celdas (ej. 1 000 → 48 000 / 5 000 / 53 000 bytes).

## 06 - Frame Relay: circuitos virtuales y DLCI

**Conceptos clave**
- Conmutación de paquetes con tramas de longitud variable; une LAN por WAN de forma rentable sin circuito físico exclusivo.
- Circuito virtual: conexión lógica entre dos DTE, ancho de banda compartido; DLCI identifica el VC en cada salto, en el campo de dirección, con significado local.
- PVC: preconfigurado, estados IDLE y DATA TRANSFER. SVC: dinámico, CALL SETUP, DATA TRANSFER, IDLE, CALL TERMINATION.
- Trama: flag 7E (01111110) + dirección (DLCI) + datos + FCS (checksum) + flag 7E.
- vs ATM: trama variable vs celda fija; DLCI vs VPI/VCI; retardo variable vs predecible.

**Reglas aplicables a un producto de software**
- Modela las conexiones/sesiones como máquina de estados explícita (setup, transferencia, inactivo, terminación).
- Incluye un checksum en cada mensaje y delimítalo inequívocamente.
- Usa conexiones preconfiguradas (permanentes) para enlaces fijos y dinámicas para enlaces bajo demanda.

**Artefactos sugeridos**
- Diagrama de estados PVC/SVC; diagrama de estructura de trama.

## 07 - PDH y las portadoras T1-E1

**Conceptos clave**
- PDH plesiócrona ("casi síncrona"), TDM, tramas de 125 µs (8 000 tramas/s); años 60, reemplazada por SDH desde los 90.
- DS0 = 64 kbps = 8 000 × 8. T1 = 24 × 64 + 8 = 1 544 kbps (trama 193 bits). E1 = 32 × 64 = 2 048 kbps (30 voz + 2 señalización/sincronía; trama 256 bits).
- Jerarquía americana: 1,544 → 6,312 → 44,736 → 274,176 Mbps; europea: 2,048 → 8 → 34 → 139 Mbps.
- Problemas: jitter, atenuación (repetidores), relojes casi iguales, menos capacidad. Ventajas: reutiliza infraestructura, robusta.
- Ej.: 120 canales ÷ 30 = 4 E1.

**Reglas aplicables a un producto de software**
- Calcula la cantidad de unidades de capacidad necesarias con `demanda ÷ capacidad por unidad`, redondeando hacia arriba.
- Evalúa reutilizar infraestructura existente frente al costo de migrar.

**Artefactos sugeridos**
- Tabla de jerarquías y cálculo de portadoras necesarias.

## 08 - SDH: jerarquía digital síncrona

**Conceptos clave**
- Transmisión óptica síncrona con una única fuente de reloj; TDM sincronizado; compatible con PDH.
- STM-1 155 Mbps (155,52), STM-4 622 Mbps, STM-16 2,5 Gbps, STM-64 10 Gbps.
- Frente a PDH: más capacidad, menor tasa de error, configuración dinámica (altas y bajas de nodos sin interrumpir), respaldo, gestión de fallas y supervisión en tiempo real.
- Capas: física → transporte → servicios; contenedores → contenedores virtuales → multiplexación → línea.
- Usos: voz, datos, nube, backhaul 3G/4G, acceso. Ej.: 4 × 100 = 400 Mbps → STM-4; 20 × 100 = 2 000 Mbps → STM-16.

**Reglas aplicables a un producto de software**
- Sincroniza todos los nodos con una única fuente de reloj.
- Permite agregar o quitar nodos sin interrumpir el servicio.
- Incluye mecanismos de respaldo, gestión de fallas y supervisión en tiempo real.
- Elige el nivel de capacidad mínimo que supere la demanda agregada calculada.

**Artefactos sugeridos**
- Cálculo de demanda agregada y selección del nivel STM.

## 09 - DWDM: multiplexación densa por longitud de onda

**Conceptos clave**
- Sobre 10 Gbps (STM-64) la fibra distorsiona los pulsos; en lugar de acelerar un canal, se envían varias lambdas por la misma fibra.
- 1530–1625 nm; 80–96 canales; espaciado 0,8–0,4 nm; hasta 100 Gbps por canal; `capacidad = canales × velocidad por canal` (40 × 100 Gbps = 4 Tbps; 8 Tbps → 80 canales ≤ 96).
- Enlace: láseres → multiplexor → amplificador → demultiplexor → receptor; amplificación óptica EDFA, SOA, Raman.
- Gestión de red: mide calidad y potencia por canal y ajusta.
- Usos: troncales, interconexión de data centers, video HD/UHD, LIGO.

**Reglas aplicables a un producto de software**
- Escala horizontalmente con canales paralelos independientes en lugar de acelerar uno solo.
- Calcula `capacidad = canales × capacidad por canal` y verifica que la demanda quepa en el máximo de canales.
- Monitorea calidad por canal y ajusta individualmente.

**Artefactos sugeridos**
- Diagrama del enlace DWDM; cálculo de canales requeridos.

## 10 - 1G y 2G: GSM, GPRS y EDGE

**Conceptos clave**
- 1G analógica, solo voz, sin seguridad. 2G GSM digital (desde 1990): voz, SMS, datos 14,4 kbps, cifrado, roaming.
- GSM: TDMA (+ FDMA), 200 kHz por portadora, 8 usuarios por portadora, 900/1800 MHz (850/1900 en América), SIM, GMSK.
- Registros: HLR (abonados), VLR (temporal por MSC), EIR (terminales; bloquea robados), AuC (seguridad; solo en AuC y SIM).
- GPRS (2.5G) paquetes 56–114 kbps, ~30 SMS/min vs 6–10 GSM; EDGE (2.75G) puente a 3G.
- Handoff (celda a celda, misma red) vs handover (entre tecnologías u operadores, decide por señal, carga y QoS).
- Ej.: 10 portadoras → 80 usuarios, 2 MHz.

**Reglas aplicables a un producto de software**
- Mantén un registro de dispositivos y bloquea el acceso de dispositivos reportados como robados (como el EIR).
- Guarda los parámetros de seguridad solo en el servidor de autenticación y en el dispositivo del usuario.
- Separa el registro maestro de usuarios (permanente) del registro temporal de sesión/ubicación.
- Transfiere sesiones entre nodos sin interrupción notable para el usuario.

**Artefactos sugeridos**
- Tabla de registros HLR/VLR/EIR/AuC; cálculo de usuarios simultáneos y ancho de banda.

## 11 - 3G UMTS: arquitectura y HSPA

**Conceptos clave**
- UMTS (3GPP), WCDMA, hasta 2 Mbps; HSDPA hasta 14 Mbps; HSPA+ hasta 21 Mbps; autenticación y cifrado.
- Arquitectura: UE → Node B → RNC → núcleo (MSC; SGSN; GGSN). UTRAN = Node B + RNC; dominios CS y PS.
- GGSN: pasarela a Internet y asignación de IP; SGSN: paquetes, movilidad, autenticación; RNC: acceso, handover, recursos.
- Interfaces: Uu (WCDMA), Iub (NBAP, ALCAP), Iur (RNSAP, soft handover; sin ella solo hard handover), Iu (RANAP); transporte de acceso en ATM.
- Ej.: 28 MB × 8 = 224 Mbit ÷ 2 Mbps = 112 s.

**Reglas aplicables a un producto de software**
- Define cada interfaz entre componentes con nombre y protocolo explícito.
- Permite la comunicación directa entre controladores pares para transferir sesiones sin corte (soft handover).
- Calcula los tiempos de transferencia con `tamaño (MB) × 8 ÷ velocidad (Mbps)` para fijar expectativas de UX.

**Artefactos sugeridos**
- Diagrama de arquitectura UE → Node B → RNC → núcleo con interfaces.
- Cálculo de tiempo de descarga.

## 12 - 4G LTE: OFDMA, MIMO y núcleo EPC

**Conceptos clave**
- 4G según UIT: 100 Mbps en movimiento, 1 Gbps en reposo; LTE basada en IP; 5–100 Mbps bajada, 2–50 Mbps subida.
- OFDMA (subportadoras ortogonales), MIMO (múltiples antenas), QAM avanzada → eficiencia espectral, menor latencia.
- EPC: MME (plano de control, movilidad, autenticación; selecciona SGW y PGW), SGW (enruta paquetes de usuario), PGW (salida a redes externas, asigna IP), HSS (HLR + AuC centralizados), PCRF (políticas, tarificación, QoS).
- IMS basado en SIP; VoLTE; P-CSCF, I-CSCF, S-CSCF; SBC controla señalización con redes externas.
- Usos: streaming, IoT/M2M, monitoreo remoto, mantenimiento predictivo; sucesor 5G.

**Reglas aplicables a un producto de software**
- Separa el plano de control (señalización, autenticación) del plano de datos (enrutamiento de contenido).
- Centraliza identidad y autenticación en un único servicio de suscriptores.
- Implementa políticas, tarificación y QoS en un componente dedicado.
- Controla la señalización con sistemas externos en un componente de borde (como el SBC).

**Artefactos sugeridos**
- Diagrama de arquitectura UE → eNodeB → EPC → redes externas.
- Tabla de responsabilidades por componente.

## Aplicación al MVP
El curso es de infraestructura de telecomunicaciones; aplica al MVP en dimensionamiento, QoS y principios de arquitectura, no en implementación de protocolos de operador.
1. Define QoS/SLA con métricas medibles y objetivo: latencia, jitter, pérdida, disponibilidad (video 03).
2. Aplica AAA (autenticación, autorización, contabilización) en el punto de entrada (video 02).
3. Cifra los datos en tránsito (capa de presentación, video 01).
4. Dimensiona con `usuarios × ancho de banda por usuario` en peor caso y calcula la sobresuscripción (videos 02–03).
5. Monitorea continuamente la intensidad de tráfico (req/s, bps) y úsala para dimensionar y facturar por uso (video 03).
6. Separa plano de control y plano de datos; centraliza identidad en un servicio único (video 12).
7. Diseña el núcleo redundante, sin lógica de negocio, y con gestión de fallas y supervisión en tiempo real (videos 02, 08).
8. Modela sesiones como máquina de estados explícita y añade checksum a los mensajes (video 06).
9. Mantén un registro de dispositivos con bloqueo de dispositivos robados (video 10).
10. Prueba o simula la carga antes de desplegar (video 03).

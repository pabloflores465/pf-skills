# Redes de Telecomunicaciones

Videos: 12. Nombre en las specs: Redes de Telecomunicaciones.

## 01 - Fundamentos: telecomunicaciones, organismos y modelos OSI - TCP-IP
*Spec:* `specs/Redes de Telecomunicaciones - 01 - Fundamentos: telecomunicaciones, organismos y modelos OSI - TCP-IP.json` · Fuente: diapositivas de clase

### Fundamentos: ==OSI== y TCP/IP
*Telecomunicaciones · organismos · capas*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema uno: fundamentos, organismos y los modelos O S I y TCP I P. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué son las telecomunicaciones?
- Rama de la tecnología que estudia la **transmisión de información**: voz, imagen, datos
- Usa **cables**, **ondas electromagnéticas**, **infrarrojos**, satélites
- Una **red** = **hardware** (parte física) + **software** (parte lógica)
- El equipo almacena información con **código binario** o **ASCII**
> Narración: Las telecomunicaciones son la rama de la tecnología que estudia la transmisión de información: voz, imagen y datos. Usan cables, ondas electromagnéticas, infrarrojos y satélites. Una red es hardware, la parte física, más software, la parte lógica. Y los equipos almacenan la información con código binario o A S C I I.

### Organismos que regulan y estandarizan
| Organismo | Qué hace |
|---|---|
| **ITU** | Unión Internacional de Telecomunicaciones |
| **ISO** | Normalización internacional (modelo **OSI**) |
| **IEEE** | Estándares como Ethernet y WLAN |
| **IETF** | Protocolos de Internet (RFC) |
| **ICANN / IANA** | Nombres y números asignados de Internet |
| **ANSI · EIA/TIA** | Normas de EE. UU. y de cableado |
| **ARIN · ISOC** | Registro de direcciones · Sociedad de Internet |

*Nota:* Se piden en examen por sigla y función
> Narración: Los organismos principales. La I T U, Unión Internacional de Telecomunicaciones. La I S O, normalización internacional, creadora del modelo O S I. El I triple E, que define Ethernet y las redes inalámbricas. La I E T F, protocolos de Internet. ICANN e IANA, nombres y números asignados. ANSI, EIA y TIA, normas de Estados Unidos y de cableado. Y ARIN e ISOC: el registro de direcciones y la Sociedad de Internet.

### Modelo OSI: capas 1 a 4
| Capa | Unidad | Función clave |
|---|---|---|
| **1 Física** | **Bits** | Medio, voltajes, conectores **RJ45, V.35, RS232** |
| **2 Enlace** | **Tramas** | Acceso al medio, direcciones **MAC**, detecta errores |
| **3 Red** | **Paquetes** | **Rutas** y direcciones lógicas (**IP**), congestión |
| **4 Transporte** | **Segmentos** | Entrega extremo a extremo, **retransmisión**, orden |

*Nota:* Aspecto crítico de la capa física: la calidad de la señal
> Narración: La capa uno, física, transmite bits por el medio: voltajes, codificación y conectores como R J cuarenta y cinco, V treinta y cinco y R S doscientos treinta y dos. La capa dos, enlace, maneja tramas, el acceso al medio y las direcciones M A C, y detecta errores. La capa tres, red, establece rutas con direcciones lógicas, como I P, y controla la congestión. Y la capa cuatro, transporte, divide en segmentos, asegura la entrega, retransmite lo perdido y ordena.

### Modelo OSI: capas 5 a 7
| Capa | Función clave | Ejemplos |
|---|---|---|
| **5 Sesión** | **Establece, controla y termina** conexiones | Orientada o no orientada a la conexión |
| **6 Presentación** | **Codificación, compresión y cifrado** | Formatos de representación |
| **7 Aplicación** | **Servicios** que usa el usuario | Correo, transferencia de archivos, terminal virtual |

*Nota:* Mnemotecnia de abajo hacia arriba: Física, Enlace, Red, Transporte, Sesión, Presentación, Aplicación
> Narración: La capa cinco, sesión, establece, controla y termina conexiones, orientadas o no a la conexión. La capa seis, presentación, hace codificación, compresión y cifrado. Y la capa siete, aplicación, ofrece los servicios que usa el usuario, como correo, transferencia de archivos y terminal virtual.

### TCP/IP vs OSI
**Aplicación → Transporte → Internet → Acceso a red**
- **Aplicación**: OSI 5, 6 y 7
- **Transporte**: OSI 4: TCP y UDP
- **Internet**: OSI 3: IP
- **Acceso a red**: OSI 1 y 2
*TCP/IP tiene 4 capas; OSI tiene 7. Ambos usan capas y encapsulan datos*
> Narración: TCP I P tiene cuatro capas y O S I tiene siete. La capa de aplicación de TCP I P agrupa las capas cinco, seis y siete de O S I. Transporte corresponde a la cuatro, con TCP y UDP. Internet corresponde a la tres, con I P. Y acceso a red agrupa las capas uno y dos. Ambos usan capas y encapsulan datos.

### Quiz: ¿Qué capa OSI usa direcciones MAC y maneja tramas?
- a) Física
- b) Enlace de datos
- c) Red
- d) Transporte
**Correcta: b** — Enlace: tramas, MAC y control de acceso al medio.

### Quiz: La unidad de datos de la capa de transporte es el:
- a) Bit
- b) Paquete
- c) Trama
- d) Segmento
**Correcta: d** — Transporte trabaja con segmentos.

### Quiz: ¿Qué organismo creó el modelo de referencia OSI?
- a) ISO
- b) IEEE
- c) IETF
- d) ARIN
**Correcta: a** — OSI proviene de la ISO.

### Caso práctico
**Enunciado:** Un usuario envía un correo desde su laptop (Wi‑Fi) a un servidor remoto. Describa qué hace cada capa OSI. (1) Capa 7 y 6. (2) Capa 5 y 4. (3) Capa 3 y 2. (4) Capa 1. ==Resuelva.==
**Solución:**
- (1) **Aplicación:** el programa de correo; **Presentación:** codifica, comprime y **cifra** el mensaje
- (2) **Sesión:** abre la conexión; **Transporte:** lo divide en **segmentos** y asegura la entrega
- (3) **Red:** pone **IP** de origen y destino y elige la ruta; **Enlace:** arma **tramas** con **MAC**
- (4) **Física:** convierte las tramas en **bits/señal** de radio (Wi‑Fi)

### Resumen para el examen
- **Telecomunicaciones:** transmisión de voz, imagen y datos; red = hardware + software
- **Organismos:** ITU, ISO, IEEE, IETF, ICANN, IANA, ANSI, EIA/TIA, ARIN, ISOC
- **OSI:** Física (bits), Enlace (tramas/MAC), Red (paquetes/IP), Transporte (segmentos), Sesión, Presentación, Aplicación
- **TCP/IP:** 4 capas ↔ OSI 7 capas
> Narración: Para llevar al examen. Telecomunicaciones es la transmisión de voz, imagen y datos; la red es hardware más software. Conoce los organismos: I T U, I S O, I triple E, I E T F, ICANN, IANA, ANSI, EIA y TIA, ARIN e ISOC. O S I tiene física con bits, enlace con tramas y M A C, red con paquetes e I P, transporte con segmentos, sesión, presentación y aplicación. Y TCP I P tiene cuatro capas que corresponden a las siete de O S I.

## 02 - Diseño jerárquico de redes y tipos de equipos
*Spec:* `specs/Redes de Telecomunicaciones - 02 - Diseño jerárquico de redes y tipos de equipos.json` · Fuente: diapositivas de clase

### Diseño ==jerárquico== de redes y tipos de equipos
*Acceso · distribución · núcleo · stackable · chasis · sobresuscripción*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema dos: diseño jerárquico de redes y tipos de equipos. Después, tres preguntas tipo examen y un caso aplicado.

### Topologías y factores de diseño
- Topologías: **bus, estrella, anillo, malla**
- Factores: **interferencia**, **colisiones**, **ancho de banda**
- También: **cantidad de rutas**, **redundancia**, **sobrecarga**, **escalabilidad**
- La duda clave: **¿qué capacidad se necesita en cada nivel de red?**
> Narración: Las topologías son bus, estrella, anillo y malla. Los factores de diseño son la interferencia, las colisiones, el ancho de banda, la cantidad de rutas, la redundancia, la sobrecarga y la escalabilidad. La duda clave es qué capacidad se necesita en cada nivel de red.

### Modelo jerárquico de tres capas
| Capa | Propósito | Funciones |
|---|---|---|
| **Acceso** | **Entrada** de estaciones y servidores a la red | Control de acceso, **AAA**, filtrado, **WLAN** |
| **Distribución** | **Frontera** entre acceso y núcleo | **Políticas**, dominios de **broadcast**, manipulación de paquetes |
| **Núcleo (core)** | **Backbone** de alta velocidad | **Muy disponible y redundante**; **no manipula tráfico** |

*Nota:* AAA = autenticación, autorización y contabilización
> Narración: El modelo jerárquico tiene tres capas. La capa de acceso es la entrada de estaciones y servidores a la red; controla el acceso, hace autenticación, autorización y contabilización, filtra tráfico y contempla las redes inalámbricas. La capa de distribución es la frontera entre acceso y núcleo; aplica políticas, segmenta dominios de broadcast y manipula paquetes. Y el núcleo, o core, es el backbone de alta velocidad; debe ser muy disponible y redundante, y no manipula tráfico.

### Tipos de equipos
| Tipo | Cómo es | Uso ideal |
|---|---|---|
| **Standalone** | Gestión **independiente**; se conecta por **puertos uplink** | Redes **pequeñas** |
| **Stackable (apilable)** | Se **apila** con cable especial; **una sola IP** de gestión | Acceso de **alta densidad** de puertos |
| **Chasis** | **Modular**: tarjetas en un **backplane** | **Core** y distribución de redes grandes |

*Nota:* Stackable: más equipos = más capacidad · Chasis: se escala cambiando módulos
> Narración: Un equipo standalone tiene gestión independiente y se conecta por puertos uplink; sirve en redes pequeñas. Un stackable o apilable se une con un cable de apilamiento y se administra con una sola I P; es ideal para acceso de alta densidad de puertos. Y un equipo de chasis es modular: tarjetas en un backplane; se asocia al core y a la distribución de redes grandes. En el stackable se escala agregando equipos; en el chasis, cambiando módulos.

### Sobresuscripción
- Concepto: `capacidad total posible de los puertos de acceso ÷ capacidad del uplink` — Relaciona lo disponible con lo que podría necesitarse en el peor caso
- Ejemplo: `24 puertos × 1 Gbps = 24 Gbps sobre un uplink de 10 Gbps → 2,4 : 1`
- Interpretación: `mayor relación → más riesgo de congestión en horas pico`
> Narración: La sobresuscripción relaciona la capacidad total posible de los puertos de acceso con la capacidad del uplink. Por ejemplo, veinticuatro puertos de un gigabit suman veinticuatro gigabits sobre un uplink de diez: una relación de dos coma cuatro a uno. Cuanto mayor es la relación, más riesgo de congestión en horas pico.

### Pasos para dimensionar una red
1. **1. Requisitos de capacidad** — Usuarios, dispositivos, ancho de banda y QoS
2. **2. Tipo de red** — LAN, WAN o PAN
3. **3. Topología** — Cómo se conectan los equipos
4. **4. Equipos** — Switches, routers, firewall según capacidad
5. **5. Configurar y probar**
6. **6. Monitorear y administrar**
> Narración: Pasos para dimensionar una red. Uno: identificar requisitos de capacidad, con usuarios, dispositivos, ancho de banda y calidad de servicio. Dos: elegir el tipo de red, L A N, W A N o P A N. Tres: diseñar la topología. Cuatro: seleccionar los equipos, como switches, routers y firewall. Cinco: configurar y probar. Y seis: monitorear y administrar.

### Quiz: ¿Qué capa del modelo jerárquico es el backbone de alta velocidad y no manipula tráfico?
- a) Acceso
- b) Distribución
- c) Núcleo (core)
- d) Aplicación
**Correcta: c** — El core solo transporta a alta velocidad, con redundancia.

### Quiz: Un equipo apilable (stackable) se caracteriza por:
- a) Estar formado por tarjetas en un backplane
- b) Administrarse con una sola IP aunque haya varios equipos
- c) Ser exclusivo del core
- d) No tener puertos uplink
**Correcta: b** — La pila se gestiona como una sola unidad lógica.

### Quiz: ¿En qué capa se controla el acceso, la autenticación y se contemplan las redes inalámbricas?
- a) Acceso
- b) Núcleo
- c) Distribución
- d) Transporte
**Correcta: a** — El acceso es la entrada de usuarios y dispositivos a la red.

### Caso práctico
**Enunciado:** Un edificio tiene 100 usuarios: 10 de ancho de banda alto, 50 moderado y 40 bajo. Un switch de acceso de 48 puertos a 1 Gbps tiene uplink de 10 Gbps. (1) ¿Qué tipo de equipo para el acceso? (2) ¿Cuál es la sobresuscripción? (3) ¿Qué capa lleva políticas y dominios de broadcast? (4) ¿Qué equipo para el core? ==Resuelva.==
**Solución:**
- (1) **Stackable**: alta densidad de puertos, **una sola IP** de gestión
- (2) **48 × 1 = 48 Gbps** sobre **10 Gbps** → **4,8 : 1**
- (3) La capa de **distribución**
- (4) Equipo de **chasis**, **modular** y **redundante**

### Resumen para el examen
- **Tres capas:** acceso, distribución, núcleo
- **Acceso:** entrada y control · **Distribución:** políticas y broadcast · **Core:** alta velocidad, sin manipular tráfico
- **Standalone, stackable (una IP), chasis (modular, backplane)**
- **Sobresuscripción** = capacidad de puertos ÷ capacidad del uplink
> Narración: Para llevar al examen. El modelo tiene tres capas: acceso, distribución y núcleo. Acceso es entrada y control; distribución aplica políticas y segmenta broadcast; el core es alta velocidad y no manipula tráfico. Los equipos son standalone, stackable con una sola I P, y chasis, modular con backplane. Y la sobresuscripción es la capacidad de los puertos entre la capacidad del uplink.

## 03 - Dimensionamiento, intensidad de tráfico y grado de servicio (QoS)
*Spec:* `specs/Redes de Telecomunicaciones - 03 - Dimensionamiento, intensidad de tráfico y grado de servicio (QoS).json` · Fuente: diapositivas de clase

### Dimensionamiento, ==tráfico== y QoS
*Intensidad de tráfico · grado de servicio · diseño de RF*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema tres: dimensionamiento, intensidad de tráfico y grado de servicio, o Q o S. Después, tres preguntas tipo examen y un caso aplicado.

### Intensidad de tráfico
- Mide la **cantidad de tráfico** que pasa por la red en un momento dado
- Unidades: **bps**, **Bps** (bytes por segundo) y **pps** (paquetes por segundo)
- Se mide con **analizadores de tráfico**, **software de monitoreo** o **estadísticas del equipo** (routers y switches)
- Usos: **dimensionar**, **optimizar**, **facturar por uso** y **controlar la congestión**
> Narración: La intensidad de tráfico mide la cantidad de tráfico que pasa por la red en un momento dado. Se expresa en bits por segundo, bytes por segundo o paquetes por segundo. Se mide con analizadores de tráfico, software de monitoreo o las estadísticas de routers y switches. Y sirve para dimensionar, optimizar, facturar por uso y controlar la congestión.

### Medidas de tráfico y capacidad
- Tráfico agregado: `tráfico = usuarios × ancho de banda por usuario` — Base para dimensionar enlaces
- Conversión útil: `1 Byte = 8 bits  →  100 Mbps = 12,5 MBps`
- Tráfico telefónico (Erlang): `A = λ × h` — λ = llamadas por hora · h = duración media (en horas)
> Narración: El tráfico agregado es usuarios por ancho de banda por usuario; es la base para dimensionar enlaces. Recuerda que un byte son ocho bits, así que cien megabits por segundo son doce coma cinco megabytes por segundo. Y en telefonía, el tráfico en erlangs es A igual a lambda por h: llamadas por hora por duración media en horas.

### Dimensionamiento de una red (ejemplo de clase)
1. **1. Requisitos de capacidad** — 100 PCs; mínimo 100 Mbps por equipo
2. **2. Tipo de red** — LAN: pocos equipos en una ubicación
3. **3. Topología** — Estrella con un switch central
4. **4. Equipos** — Switch capa 3 de 1 Gbps, router y firewall
5. **5. Direccionamiento** — Una subred por área a partir de 168.90.5.0
6. **6. Probar y monitorear**
> Narración: Ejemplo de clase: cien computadoras. Primero, requisitos: al menos cien megabits por equipo. Segundo, es una L A N. Tercero, topología en estrella con un switch central. Cuarto, un switch de capa tres de un gigabit, un router y un firewall. Quinto, direccionamiento: una subred por área a partir de ciento sesenta y ocho punto noventa punto cinco punto cero. Y sexto, probar y monitorear.

### Subredes por área
| Área | Equipos | Subred |
|---|---|---|
| **Ingeniería** | 30 | 168.90.5.0/24 |
| **Ventas** | 40 | 168.90.6.0/24 |
| **Recursos humanos** | 30 | 168.90.7.0/24 |

*Nota:* Cada /24 admite 254 hosts: sobra espacio para crecer
> Narración: Una subred por área. Ingeniería, treinta equipos, subred ciento sesenta y ocho punto noventa punto cinco punto cero barra veinticuatro. Ventas, cuarenta equipos, punto seis. Y recursos humanos, treinta equipos, punto siete. Cada barra veinticuatro admite doscientos cincuenta y cuatro equipos, así que sobra espacio para crecer.

### Grado de servicio (QoS)
**Qué es**
- **Calidad del servicio** que recibe el usuario
- Cómo se aplican **ancho de banda, tiempo de respuesta, disponibilidad, fiabilidad y seguridad**
- Da **prioridad** a voz y datos en **tiempo real**
**Requisitos para voz (VoIP)**
- **Latencia baja**
- **Poco jitter**
- **Mínima pérdida de paquetes**
- **Ancho de banda** suficiente y **control de congestión**
> Narración: El grado de servicio, Q o S, es la calidad del servicio que recibe el usuario. Indica cómo se aplican ancho de banda, tiempo de respuesta, disponibilidad, fiabilidad y seguridad, y da prioridad a la voz y a los datos en tiempo real. Para voz sobre I P se requiere latencia baja, poco jitter, mínima pérdida de paquetes, ancho de banda suficiente y control de congestión.

### Diseño preliminar de radiofrecuencia (RF)
1. **1. Requisitos: capacidad, cobertura y calidad**
2. **2. Elegir el sistema de RF**
3. **3. Topología: estaciones base, repetidores y accesos**
4. **4. Analizar la interferencia**
5. **5. Planificar frecuencias y seleccionar equipos**
6. **6. Simular antes de implementar**
> Narración: Diseño preliminar de radiofrecuencia. Uno: requisitos de capacidad, cobertura y calidad. Dos: elegir el sistema de R F. Tres: definir la topología, con estaciones base, repetidores y puntos de acceso. Cuatro: analizar la interferencia. Cinco: planificar frecuencias y seleccionar equipos. Y seis: simular antes de implementar.

### Quiz: Un uso de la medición de intensidad de tráfico es:
- a) Cifrar mensajes
- b) Facturar por uso real de la red
- c) Asignar direcciones MAC
- d) Compilar programas
**Correcta: b** — También sirve para dimensionar, optimizar y controlar la congestión.

### Quiz: ¿Cuál NO es un requisito de QoS para voz sobre IP?
- a) Latencia baja
- b) Poca pérdida de paquetes
- c) Poco jitter
- d) Alta latencia para ahorrar ancho de banda
**Correcta: d** — La voz exige latencia baja; la alta latencia degrada la conversación.

### Quiz: En el diseño preliminar de RF, analizar «otras redes inalámbricas o dispositivos» corresponde a:
- a) Planificar frecuencias
- b) Seleccionar equipos
- c) Análisis de la interferencia
- d) Simulación
**Correcta: c** — Se evalúa su impacto sobre la red.

### Caso práctico
**Enunciado:** Una oficina tiene 100 PCs que necesitan 100 Mbps cada una, repartidas en 30, 40 y 30 por área. (1) Tráfico máximo agregado si todas transmiten a la vez. (2) ¿Cuántas subredes /24 y qué ventaja da? (3) ¿Qué métricas de QoS vigilar para videollamadas? (4) ¿Cómo medir la intensidad de tráfico? ==Resuelva.==
**Solución:**
- (1) **100 × 100 Mbps = 10 000 Mbps = 10 Gbps** en el peor caso
- (2) **3 subredes /24**: ordena la red y facilita **identificar dispositivos por área**
- (3) **Latencia, jitter, pérdida de paquetes y ancho de banda**
- (4) **Analizadores de tráfico**, **software de monitoreo** o **estadísticas** de routers y switches

### Resumen para el examen
- **Intensidad de tráfico:** bps, Bps, pps; sirve para dimensionar, optimizar, facturar y controlar
- **Dimensionar:** requisitos → tipo de red → topología → equipos → probar → monitorear
- **QoS:** ancho de banda, latencia, disponibilidad, fiabilidad; prioridad a voz
- **Diseño de RF:** requisitos, sistema, topología, interferencia, frecuencias, simulación
> Narración: Para llevar al examen. La intensidad de tráfico se mide en bits, bytes o paquetes por segundo, y sirve para dimensionar, optimizar, facturar y controlar. Dimensionar es requisitos, tipo de red, topología, equipos, probar y monitorear. Q o S son ancho de banda, latencia, disponibilidad y fiabilidad, con prioridad a la voz. Y el diseño de R F cubre requisitos, sistema, topología, interferencia, frecuencias y simulación.

## 04 - PCM: muestreo, cuantización y codificación
*Spec:* `specs/Redes de Telecomunicaciones - 04 - PCM: muestreo, cuantización y codificación.json` · Fuente: diapositivas de clase

### ==PCM==: muestreo, cuantización y codificación
*Nyquist · niveles · 64 kbps · DPCM · Delta · Sigma-Delta*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema cuatro: P C M, modulación por código de pulso. Muestreo, cuantización y codificación. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es PCM?
- **Modulación por Código de Pulso**: transmite audio **de forma digital**
- Convierte la señal **analógica** en una **secuencia de números digitales**
- Es la forma **tradicional** de pasar audio analógico a digital
- Usada en **telefonía, radiodifusión, TV digital, CD/DVD y medicina**
> Narración: P C M significa modulación por código de pulso. Transmite audio de forma digital: convierte la señal analógica en una secuencia de números digitales. Es la forma tradicional de pasar audio analógico a digital, y se usa en telefonía, radiodifusión, televisión digital, C D y D V D, y medicina.

### Etapas de PCM
**Muestreo → Cuantizar → Codificar → Enviar → Recuperar**
- **Muestreo**: Muestras regulares
- **Cuantizar**: Asigna un nivel
- **Codificar**: Palabra binaria
- **Enviar**: Canal o disco
- **Recuperar**: Decodifica
*Etapas: muestreo, cuantización, codificación, transmisión y reconstrucción. El receptor hace el proceso inverso*
> Narración: Las etapas de P C M son: muestreo, que toma muestras a intervalos regulares; cuantización, que asigna un nivel de amplitud; codificación, que genera una palabra binaria de longitud fija; transmisión o almacenamiento; y reconstrucción, donde el receptor decodifica e interpola para volver a la señal analógica.

### Muestreo y tasa de bits
- Teorema de Nyquist-Shannon: `fs ≥ 2 · fmax` — La frecuencia de muestreo debe ser al menos el doble de la frecuencia máxima
- Niveles de cuantización: `niveles = 2^n` — n = bits por muestra; más bits = más resolución, más datos
- Tasa de bits: `R = fs × n` — Voz: 8 000 muestras/s × 8 bits = 64 kbps
> Narración: Teorema de Nyquist-Shannon: la frecuencia de muestreo debe ser mayor o igual que dos veces la frecuencia máxima. Los niveles de cuantización son dos a la n, con n bits por muestra: más bits dan más resolución, pero más datos. Y la tasa de bits es fs por n. En voz: ocho mil muestras por segundo por ocho bits son sesenta y cuatro kilobits por segundo.

### Variantes de PCM
| Variante | Qué transmite | Característica |
|---|---|---|
| **PCM** | El **valor completo** de cada muestra | Palabra fija, p. ej. 8 bits |
| **DPCM** | La **diferencia** entre muestras sucesivas | **Menos información** y menos sensible al ruido |
| **Modulación Delta (DM)** | Solo el **cambio** respecto a la muestra anterior (**1 bit**) | Puede sufrir **error de gran salto** |
| **Sigma-Delta (Σ-Δ)** | **1 bit** a **alta frecuencia**, luego se filtra | Audio digital, TV digital, audio por Internet |

*Nota:* Más compresión por muestra = menos bits que enviar
> Narración: P C M transmite el valor completo de cada muestra, en una palabra fija. D P C M transmite la diferencia entre muestras sucesivas: menos información y menos sensibilidad al ruido. La modulación delta transmite solo el cambio respecto a la muestra anterior, con un bit, y puede sufrir error de gran salto. Y Sigma Delta usa un bit a alta frecuencia y luego filtra; se usa en audio digital, televisión digital y audio por Internet.

### Aplicaciones de PCM
**Comunicaciones**
- **Telefonía:** digitaliza la voz (**64 kbps**)
- **Radiodifusión:** señal digital por satélite o red terrestre
- **Televisión digital:** audio **PCM** + video **MPEG**
**Almacenamiento y salud**
- **Grabación de audio:** CD, DVD, discos duros
- **Cine y música:** audio analógico en medios digitales
- **Medicina:** señales de actividad cardíaca y cerebral
> Narración: En comunicaciones: telefonía, que digitaliza la voz a sesenta y cuatro kilobits; radiodifusión, por satélite o red terrestre; y televisión digital, con audio P C M y video M P E G. En almacenamiento y salud: grabación en C D, D V D y discos duros; cine y música; y medicina, para señales de actividad cardíaca y cerebral.

### Quiz: Según Nyquist-Shannon, para una señal de 4 kHz la frecuencia mínima de muestreo es:
- a) 2 kHz
- b) 4 kHz
- c) 8 kHz
- d) 16 kHz
**Correcta: c** — fs ≥ 2 × fmax = 2 × 4 kHz = 8 kHz.

### Quiz: ¿Qué variante de PCM transmite la diferencia entre muestras sucesivas?
- a) DPCM
- b) PCM convencional
- c) Sigma-Delta
- d) Ninguna
**Correcta: a** — DPCM envía diferencias, reduciendo la información transmitida.

### Quiz: Con n = 8 bits por muestra, ¿cuántos niveles de cuantización hay?
- a) 64
- b) 128
- c) 512
- d) 256
**Correcta: d** — 2^8 = 256 niveles.

### Caso práctico
**Enunciado:** Se digitaliza voz telefónica con fmax = 4 kHz y 8 bits por muestra. (1) ¿Frecuencia de muestreo mínima? (2) ¿Cuántos niveles de cuantización? (3) ¿Tasa de bits? (4) Si se pasa a 12 bits, ¿qué cambia? ==Resuelva.==
**Solución:**
- (1) **fs ≥ 2 × 4 kHz = 8 kHz** (8 000 muestras/s)
- (2) **2^8 = 256 niveles**
- (3) **8 000 × 8 = 64 000 bps = 64 kbps**
- (4) **2^12 = 4 096 niveles**: más resolución, pero **8 000 × 12 = 96 kbps** (más datos)

### Resumen para el examen
- **PCM:** muestreo → cuantización → codificación → transmisión → reconstrucción
- **Nyquist:** fs ≥ 2·fmax · **niveles = 2^n** · **R = fs × n**
- **Voz:** 8 kHz × 8 bits = **64 kbps**
- **Variantes:** DPCM (diferencias), Delta (1 bit), Sigma-Delta (1 bit a alta frecuencia)
> Narración: Para llevar al examen. P C M es muestreo, cuantización, codificación, transmisión y reconstrucción. Nyquist: fs mayor o igual que dos por fmax; los niveles son dos a la n; y la tasa es fs por n. En voz: ocho kilohertz por ocho bits, sesenta y cuatro kilobits. Y las variantes son D P C M, con diferencias; delta, con un bit; y Sigma Delta, con un bit a alta frecuencia.

## 05 - ATM: conmutación de celdas
*Spec:* `specs/Redes de Telecomunicaciones - 05 - ATM: conmutación de celdas.json` · Fuente: diapositivas de clase

### ==ATM==: conmutación de celdas
*Celda de 53 bytes · VPI y VCI · QoS · 155–622 Mbps*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema cinco: A T M, modo de transferencia asíncrono, y la conmutación de celdas. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es ATM?
- **Asynchronous Transfer Mode**: tecnología de **conmutación de paquetes**
- Divide los datos en **celdas** de **longitud fija** y las envía de forma **independiente y asíncrona**
- Transmite **datos, voz y video** con **calidad de servicio** predecible
- Combina lo mejor de las **redes de paquetes** y de las **redes de circuitos conmutados**
> Narración: A T M significa modo de transferencia asíncrono. Es una tecnología de conmutación de paquetes que divide los datos en celdas de longitud fija y las envía de forma independiente y asíncrona. Transmite datos, voz y video con calidad de servicio predecible, y combina lo mejor de las redes de paquetes y de las redes de circuitos conmutados.

### La celda ATM
- Tamaño de la celda: `53 bytes = 5 (cabecera) + 48 (carga útil)` — Longitud fija
- Qué lleva la cabecera: `VPI + VCI + control` — Determinan el enrutamiento entre nodos
- Porcentaje de cabecera: `5 / 53 ≈ 9,4 %` — Costo de usar celdas pequeñas
> Narración: La celda A T M mide cincuenta y tres bytes: cinco de cabecera más cuarenta y ocho de carga útil. La cabecera lleva el V P I, el V C I y datos de control, que determinan el enrutamiento entre nodos. Y la cabecera es cinco entre cincuenta y tres, cerca del nueve coma cuatro por ciento: el costo de usar celdas pequeñas.

### ¿Por qué 53 bytes?
**El problema**
- Antes: **tramas de tamaños distintos**: tráfico **impredecible**
- Voz y video (**paquetes pequeños**) mezclados con datos (**paquetes grandes**) generan **retardos inaceptables**
- Solución: **redes basadas en celdas**
**El compromiso**
- **EE. UU.** proponía **64 bytes**; **Europa**, **32**
- Retardo aceptable en telefonía: **24 ms**
- Término medio: **48 bytes** de usuario **+ 5** de cabecera
> Narración: El problema: antes las tramas tenían tamaños distintos y el tráfico era impredecible. Mezclar paquetes pequeños de voz y video con paquetes grandes de datos creaba retardos inaceptables. La solución: redes basadas en celdas. El compromiso: Estados Unidos proponía sesenta y cuatro bytes y Europa treinta y dos. El retardo aceptable en telefonía es de veinticuatro milisegundos. Se acordó un término medio: cuarenta y ocho bytes de usuario más cinco de cabecera.

### Circuitos y caminos virtuales
| Identificador | Significa | Función |
|---|---|---|
| **VPI** | Virtual Path Identifier | Identifica el **camino virtual** (grupo de circuitos) |
| **VCI** | Virtual Channel Identifier | Identifica el **circuito virtual** dentro del camino |

*Nota:* Los switches usan tablas de conmutación con VPI/VCI para enrutar cada celda
> Narración: El V P I identifica el camino virtual, un grupo de circuitos. El V C I identifica el circuito virtual dentro del camino. Los switches usan tablas de conmutación con V P I y V C I para enrutar cada celda.

### Cómo funciona una red ATM
**LAN origen → Switch ATM → Red ATM → Switch destino**
- **LAN origen**: Datos por línea digital
- **Switch ATM**: Celdas por fibra óptica
- **Red ATM**: Switches interconectados
- **Switch destino**: Entrega a la LAN
*Acceso punto a punto · 155 a 622 Mbps · un switch típico conecta 16 a 32 nodos*
> Narración: Los datos salen de la L A N de origen por una línea digital hacia un switch A T M, que los envía en celdas por fibra óptica. Atraviesan la red de switches interconectados y llegan al switch de destino, que los entrega a la L A N. El acceso es punto a punto, la velocidad va de ciento cincuenta y cinco a seiscientos veintidós megabits, y un switch típico conecta de dieciséis a treinta y dos nodos.

### Componentes y aplicaciones
| Componente | Función |
|---|---|
| **Switch ATM** | Enruta las celdas; múltiples conexiones simultáneas |
| **NIC ATM** | Convierte los datos en celdas en el equipo final |
| **Controlador ANIC** | Software que controla el flujo entre el equipo y el switch |
| **Servidor de gestión** | Monitorea y administra la red |

*Nota:* Aplicaciones: WAN, acceso a Internet, video bajo demanda, telefonía, datos. Hoy reemplazado en gran parte por Ethernet y MPLS
> Narración: El switch A T M enruta las celdas y maneja múltiples conexiones. La tarjeta de red A T M convierte los datos en celdas en el equipo final. El controlador A N I C es el software que controla el flujo entre el equipo y el switch. Y los servidores de gestión monitorean y administran la red. Se usa en redes de área amplia, acceso a Internet, video bajo demanda, telefonía y datos, aunque hoy fue reemplazado en gran parte por Ethernet y M P L S.

### Quiz: ¿Cuál es el tamaño de una celda ATM?
- a) 32 bytes
- b) 48 bytes
- c) 64 bytes
- d) 53 bytes
**Correcta: d** — 53 bytes: 5 de cabecera y 48 de carga útil.

### Quiz: En ATM, el enrutamiento entre nodos lo determinan:
- a) VPI y VCI
- b) Direcciones MAC
- c) Puertos TCP
- d) Máscaras de subred
**Correcta: a** — Los identificadores VPI y VCI van en la cabecera de cada celda.

### Quiz: ¿Por qué se eligieron celdas pequeñas de tamaño fijo?
- a) Para usar más cabecera
- b) Para que voz y video no sufran retardos por paquetes grandes
- c) Para eliminar los switches
- d) Porque Europa lo exigió sin acuerdo
**Correcta: b** — Celdas pequeñas y fijas hacen el tráfico predecible.

### Caso práctico
**Enunciado:** Un enlace ATM transmite 1 000 celdas. (1) ¿Cuántos bytes de carga útil se envían? (2) ¿Cuántos bytes de cabecera? (3) ¿Cuál es el total transmitido? (4) ¿Qué ventaja da la longitud fija para la voz? ==Resuelva.==
**Solución:**
- (1) **1 000 × 48 = 48 000 bytes** de carga útil
- (2) **1 000 × 5 = 5 000 bytes** de cabecera
- (3) **1 000 × 53 = 53 000 bytes** en total
- (4) Tiempos de **transmisión predecibles**: la voz **no espera** detrás de paquetes grandes

### Resumen para el examen
- **ATM:** conmutación de **celdas** de longitud fija
- **Celda = 53 bytes** (5 cabecera + 48 carga útil)
- **VPI** (camino) y **VCI** (circuito) enrutan en los switches
- **155–622 Mbps**, QoS predecible; reemplazado por Ethernet y MPLS
> Narración: Para llevar al examen. A T M conmuta celdas de longitud fija. La celda es de cincuenta y tres bytes: cinco de cabecera y cuarenta y ocho de carga útil. El V P I, camino, y el V C I, circuito, enrutan en los switches. Y trabaja entre ciento cincuenta y cinco y seiscientos veintidós megabits, con calidad de servicio predecible; hoy lo reemplazan Ethernet y M P L S.

## 06 - Frame Relay: circuitos virtuales y DLCI
*Spec:* `specs/Redes de Telecomunicaciones - 06 - Frame Relay: circuitos virtuales y DLCI.json` · Fuente: diapositivas de clase

### ==Frame Relay==: circuitos virtuales y DLCI
*PVC · SVC · trama · flag 7E · comparación con ATM*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema seis: Frame Relay, circuitos virtuales y D L C I. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es Frame Relay?
- Tecnología de **conmutación de paquetes** que usa **frames (tramas)**
- Conecta **LAN** a través de **WAN** de forma **rentable**
- Es **sin conexión** dedicada: los frames **no requieren un circuito físico exclusivo**
- Soporta desde **kilobits** hasta **megabits** por segundo
> Narración: Frame Relay es una tecnología de conmutación de paquetes que usa frames, o tramas. Conecta redes locales a través de redes de área amplia de forma rentable. Los frames no requieren un circuito físico exclusivo, y soporta velocidades desde kilobits hasta megabits por segundo.

### Circuitos virtuales (VC)
**Qué son**
- Conexión **lógica** entre dos **DTE**
- **No hay conexión eléctrica directa** de extremo a extremo
- **Comparten ancho de banda** entre varios usuarios
- Un sitio habla con cualquier otro **sin varias líneas dedicadas**
**DLCI**
- **Data Link Connection Identifier**
- Identifica el **circuito virtual** en cada salto
- Va en el **campo de dirección** de la trama
- Tiene **significado local**
> Narración: Un circuito virtual es una conexión lógica entre dos D T E. No hay conexión eléctrica directa de extremo a extremo, y se comparte el ancho de banda entre varios usuarios. Así, un sitio habla con cualquier otro sin varias líneas dedicadas. El D L C I, identificador de conexión de enlace de datos, identifica el circuito virtual en cada salto. Va en el campo de dirección de la trama y tiene significado local.

### PVC vs SVC
| Tipo | Cómo se establece | Estados |
|---|---|---|
| **PVC** (permanente) | **Preconfigurado** por el proveedor | Solo **IDLE** y **DATA TRANSFER** |
| **SVC** (conmutado) | **Dinámico**, con mensajes de señalización | **CALL SETUP, DATA TRANSFER, IDLE, CALL TERMINATION** |

*Nota:* En algunas publicaciones, los PVC se llaman «VC privados»
> Narración: Un P V C, circuito virtual permanente, lo preconfigura el proveedor y solo opera en los estados idle y data transfer. Un S V C, circuito virtual conmutado, se establece dinámicamente con mensajes de señalización, y pasa por call setup, data transfer, idle y call termination.

### Cómo se arma una trama Frame Relay
1. **1. Recibe un paquete de capa de red** — Por ejemplo, IPv4
2. **2. Agrega la dirección con el DLCI**
3. **3. Agrega el checksum (FCS)**
4. **4. Agrega flags 7E al inicio y al final** — 01111110
5. **5. Pasa la trama a la capa física**
> Narración: Cómo se arma la trama. Uno: recibe un paquete de capa de red, por ejemplo I P versión cuatro. Dos: agrega el campo de dirección con el D L C I. Tres: agrega el checksum. Cuatro: agrega los indicadores, o flags, siete E, en binario cero uno uno uno uno uno uno cero, al inicio y al final. Y cinco: pasa la trama a la capa física.

### Frame Relay vs ATM
| Aspecto | Frame Relay | ATM |
|---|---|---|
| **Unidad** | **Trama** de longitud **variable** | **Celda** de **53 bytes** fija |
| **Identificador** | **DLCI** | **VPI / VCI** |
| **Uso típico** | Interconexión de **LAN** y sucursales | **Voz y video** con QoS predecible |
| **Retardo** | Variable | Predecible |

*Nota:* Aplicaciones de FR: VPN, sucursales, telefonía por paquetes, redes gubernamentales y militares, automatización de fábricas
> Narración: Frame Relay usa tramas de longitud variable; A T M usa celdas fijas de cincuenta y tres bytes. Frame Relay se identifica con D L C I; A T M, con V P I y V C I. Frame Relay se usa para interconectar L A N y sucursales; A T M, para voz y video con calidad de servicio predecible. Y el retardo en Frame Relay es variable; en A T M, predecible. Aplicaciones de Frame Relay: V P N, sucursales, telefonía por paquetes, redes gubernamentales y militares, y automatización de fábricas.

### Quiz: ¿Qué identifica el DLCI en Frame Relay?
- a) Un circuito virtual
- b) Una dirección IP
- c) Un puerto TCP
- d) Una celda de 53 bytes
**Correcta: a** — El DLCI identifica el circuito virtual en cada salto.

### Quiz: Un circuito virtual permanente (PVC) solo opera en los estados:
- a) CALL SETUP y CALL TERMINATION
- b) IDLE y DATA TRANSFER
- c) SETUP y IDLE
- d) DATA TRANSFER y TERMINATION
**Correcta: b** — Al estar preconfigurado, no necesita establecer ni terminar la llamada.

### Quiz: Los flags de inicio y fin de una trama Frame Relay valen:
- a) 0xFF
- b) 0x00
- c) 0x7E
- d) 0x55
**Correcta: c** — 7E en hexadecimal = 01111110 en binario.

### Caso práctico
**Enunciado:** Una cadena de tiendas conecta 4 sucursales con la oficina central usando Frame Relay. (1) ¿Qué ventaja da frente a líneas dedicadas? (2) ¿PVC o SVC si los enlaces son fijos? (3) ¿Qué lleva el campo de dirección? (4) ¿Qué marca el inicio y el fin de cada trama? ==Resuelva.==
**Solución:**
- (1) **Comparte ancho de banda** y evita **varias líneas físicas dedicadas**: es más **rentable**
- (2) **PVC**: lo preconfigura el proveedor y los enlaces son permanentes
- (3) El **DLCI** que identifica el circuito virtual
- (4) El **flag 7E** (01111110)

### Resumen para el examen
- **Frame Relay:** tramas de longitud **variable** para unir LAN por WAN
- **VC** lógico; **DLCI** identifica el circuito en cada salto
- **PVC:** preconfigurado (IDLE, DATA TRANSFER) · **SVC:** dinámico (4 estados)
- **Trama:** flag 7E + dirección (DLCI) + datos + FCS + flag 7E
> Narración: Para llevar al examen. Frame Relay usa tramas de longitud variable para unir L A N por W A N. El circuito virtual es lógico y el D L C I lo identifica en cada salto. El P V C es preconfigurado, con idle y data transfer; el S V C es dinámico, con cuatro estados. Y la trama lleva flag siete E, dirección con D L C I, datos, F C S y flag siete E.

## 07 - PDH y las portadoras T1-E1
*Spec:* `specs/Redes de Telecomunicaciones - 07 - PDH y las portadoras T1-E1.json` · Fuente: diapositivas de clase

### ==PDH== y las portadoras T1/E1
*TDM · canales de 64 kbps · 1,544 y 2,048 Mbps · jerarquías*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema siete: P D H y las portadoras T uno y E uno. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es PDH?
- **Plesiochronous Digital Hierarchy**: jerarquía digital **plesiócrona**, «casi síncrona»
- Multiplexa señales de voz y datos de **distintas velocidades** en **un solo canal**
- Usa **TDM** y tramas de **125 µs** (8 000 tramas por segundo)
- Nació en los **años 60** y fue **reemplazada por SDH** desde los años 90
> Narración: P D H significa jerarquía digital plesiócrona, o casi síncrona. Multiplexa señales de voz y datos de distintas velocidades en un solo canal. Usa multiplexación por división de tiempo y tramas de ciento veinticinco microsegundos, o sea ocho mil tramas por segundo. Nació en los años sesenta y fue reemplazada por S D H desde los años noventa.

### T1 vs E1
**T1 (Norteamérica)**
- **24 canales** de voz de **64 kbps**
- **+ 8 kbps** de señalización
- **1,544 Mbps**
- Trama de **193 bits**
**E1 (resto del mundo)**
- **30 canales** de voz de 64 kbps
- **+ 2 canales** de 64 kbps (señalización y sincronía)
- **2,048 Mbps**
- Trama de **256 bits**
> Narración: T uno, usado en Norteamérica, tiene veinticuatro canales de voz de sesenta y cuatro kilobits, más ocho kilobits de señalización: uno coma quinientos cuarenta y cuatro megabits. Su trama es de ciento noventa y tres bits. E uno, usado en el resto del mundo, tiene treinta canales de voz de sesenta y cuatro kilobits, más dos canales de sesenta y cuatro, para señalización y sincronía: dos coma cero cuarenta y ocho megabits. Su trama es de doscientos cincuenta y seis bits.

### Cálculo de las portadoras
- Canal básico (DS0 / PDH-0): `64 kbps = 8 000 muestras/s × 8 bits`
- T1: `24 × 64 kbps + 8 kbps = 1 544 kbps` — 193 bits × 8 000 tramas/s
- E1: `32 × 64 kbps = 2 048 kbps` — 256 bits × 8 000 tramas/s
> Narración: El canal básico es de sesenta y cuatro kilobits: ocho mil muestras por segundo por ocho bits. T uno: veinticuatro por sesenta y cuatro, más ocho, igual a mil quinientos cuarenta y cuatro kilobits; o ciento noventa y tres bits por ocho mil tramas. E uno: treinta y dos por sesenta y cuatro, igual a dos mil cuarenta y ocho kilobits; o doscientos cincuenta y seis bits por ocho mil tramas.

### Jerarquías PDH
| Nivel | Americana (DS) | Europea (E) |
|---|---|---|
| **0** | 64 kbps | 64 kbps |
| **1** | **1,544 Mbps** (24 × 64 kbps) | **2,048 Mbps** (E1) |
| **2** | **6,312 Mbps** (4 × nivel 1) | 8 Mbps |
| **3** | **44,736 Mbps** (7 × nivel 2) | **34 Mbps** (E3) |
| **4** | **274,176 Mbps** (6 × nivel 3) | **139 Mbps** (E4) |

*Nota:* Cada nivel multiplexa varios del nivel anterior
> Narración: Las jerarquías PDH. Nivel cero: sesenta y cuatro kilobits en ambas. Nivel uno: en la americana, uno coma quinientos cuarenta y cuatro megabits; en la europea, dos coma cero cuarenta y ocho. Nivel dos: seis coma trescientos doce megabits, que son cuatro del nivel uno; en la europea, ocho megabits. Nivel tres: cuarenta y cuatro coma setecientos treinta y seis, siete del nivel dos; en la europea, treinta y cuatro. Y nivel cuatro: doscientos setenta y cuatro coma ciento setenta y seis; en la europea, ciento treinta y nueve.

### Problemas y ventajas de PDH
**Problemas**
- **Jitter:** variación en la llegada de las señales
- **Atenuación:** pérdida de intensidad; exige **repetidores**
- **Sincronización plesiócrona:** relojes **casi** iguales
- Menos flexible y **menor capacidad** que SDH
**Ventajas (caso TeleRed)**
- **Reutiliza** la infraestructura existente
- **Robusta y confiable**
- Ofrece niveles de servicio: **E1 hasta E3 (34 Mbps) y T3 (45 Mbps)**
- Evita el costo de migrar a **SDH o SONET**
> Narración: Problemas de P D H: jitter, la variación en la llegada de las señales; atenuación, que exige repetidores; sincronización plesiócrona, con relojes casi iguales; y menor flexibilidad y capacidad que S D H. Ventajas, según el caso TeleRed: reutiliza la infraestructura existente, es robusta y confiable, ofrece niveles de servicio desde E uno hasta E tres y T tres, y evita el costo de migrar a S D H o SONET.

### Quiz: ¿Cuántos canales de voz de 64 kbps transporta un E1?
- a) 24
- b) 30
- c) 32 de voz
- d) 64
**Correcta: b** — E1: 30 canales de voz + 2 de señalización y sincronía.

### Quiz: La velocidad de un T1 es:
- a) 2,048 Mbps
- b) 6,312 Mbps
- c) 34 Mbps
- d) 1,544 Mbps
**Correcta: d** — 24 × 64 kbps + 8 kbps = 1 544 kbps.

### Quiz: La duración de la trama PDH es de:
- a) 125 µs
- b) 125 ms
- c) 64 µs
- d) 1 ms
**Correcta: a** — 125 µs = 8 000 tramas por segundo.

### Caso práctico
**Enunciado:** TeleRed debe llevar 30 llamadas simultáneas entre una central y una sucursal en Guatemala (estándar E1). (1) ¿Basta un E1? (2) ¿Qué velocidad tiene el enlace? (3) ¿Qué problema aparece en tramos largos y cómo se resuelve? (4) Si crece a 120 canales de voz, ¿cuántos E1 necesita? ==Resuelva.==
**Solución:**
- (1) **Sí**: un E1 tiene **30 canales de voz**
- (2) **2,048 Mbps** (32 × 64 kbps)
- (3) **Atenuación y jitter** → **repetidores** que regeneran la señal
- (4) **120 ÷ 30 = 4 E1** (o multiplexar a un nivel superior)

### Resumen para el examen
- **PDH:** TDM con tramas de **125 µs**; **plesiócrona** (casi síncrona)
- **T1:** 24 × 64 + 8 = **1,544 Mbps** · **E1:** 30 + 2 canales = **2,048 Mbps**
- **Jerarquía americana:** 1,544 → 6,312 → 44,736 → 274,176 Mbps
- **Europea:** 2 → 8 → **34** → **139 Mbps**; problemas: **jitter y atenuación**
> Narración: Para llevar al examen. P D H usa multiplexación por división de tiempo con tramas de ciento veinticinco microsegundos, y es plesiócrona. T uno: veinticuatro por sesenta y cuatro más ocho, uno coma quinientos cuarenta y cuatro megabits. E uno: treinta más dos canales, dos coma cero cuarenta y ocho megabits. La jerarquía americana va de uno coma cinco a seis coma tres, cuarenta y cuatro coma siete y doscientos setenta y cuatro coma uno; la europea, de dos a ocho, treinta y cuatro y ciento treinta y nueve. Y sus problemas son jitter y atenuación.

## 08 - SDH: jerarquía digital síncrona
*Spec:* `specs/Redes de Telecomunicaciones - 08 - SDH: jerarquía digital síncrona.json` · Fuente: diapositivas de clase

### ==SDH==: jerarquía digital síncrona
*Sincronía · niveles STM · protección · gestión*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema ocho: S D H, jerarquía digital síncrona. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es SDH?
- **Synchronous Digital Hierarchy**: transmisión **óptica** de alta velocidad
- Todos los equipos se sincronizan con **una única fuente de reloj**
- Basada en **TDM sincronizado**; transporta grandes volúmenes de datos de forma **fiable y eficiente**
- Compatible con **otras tecnologías de transmisión**, incluida PDH
> Narración: S D H significa jerarquía digital síncrona. Es una transmisión óptica de alta velocidad. Todos los equipos se sincronizan con una única fuente de reloj. Se basa en multiplexación por división de tiempo sincronizada y transporta grandes volúmenes de datos de forma fiable y eficiente. Es compatible con otras tecnologías de transmisión, incluida P D H.

### Niveles STM
| Nivel | Velocidad | Relación |
|---|---|---|
| **STM-1** | **155 Mbps** (155,52) | Nivel base |
| **STM-4** | **622 Mbps** | 4 × STM-1 |
| **STM-16** | **2,5 Gbps** | 4 × STM-4 = 16 × STM-1 |
| **STM-64** | **10 Gbps** | 4 × STM-16 = 64 × STM-1 |

*Nota:* STM = Synchronous Transport Module. Cada nivel es múltiplo del anterior
> Narración: Los niveles se llaman S T M, módulo de transporte síncrono. S T M uno: ciento cincuenta y cinco megabits, el nivel base. S T M cuatro: seiscientos veintidós megabits, cuatro veces S T M uno. S T M dieciséis: dos coma cinco gigabits, cuatro veces S T M cuatro. Y S T M sesenta y cuatro: diez gigabits, cuatro veces S T M dieciséis. Cada nivel es múltiplo del anterior.

### SDH frente a PDH
| Aspecto | PDH | SDH |
|---|---|---|
| **Sincronización** | **Plesiócrona**: relojes casi iguales | **Síncrona**: un reloj único |
| **Capacidad** | Limitada | **Mucho mayor** |
| **Tasa de error** | Relativamente alta | **Menor** |
| **Flexibilidad** | Menos flexible | **Configuración dinámica**, altas y bajas de nodos sin interrumpir |
| **Protección y gestión** | Limitadas | **Respaldo, gestión de fallas y supervisión en tiempo real** |

*Nota:* SDH reemplazó gradualmente a PDH desde los años 90
> Narración: En sincronización, P D H es plesiócrona, con relojes casi iguales; S D H es síncrona, con un reloj único. En capacidad, P D H es limitada y S D H es mucho mayor. La tasa de error es menor en S D H. En flexibilidad, S D H permite configuración dinámica y agregar o quitar nodos sin interrumpir. Y S D H ofrece respaldo, gestión de fallas y supervisión en tiempo real. S D H reemplazó gradualmente a P D H desde los años noventa.

### Capas de la arquitectura SDH
**Física → Transporte → Servicios**
- **Física**: Fibra óptica; señal eléctrica a óptica
- **Transporte**: Multiplexa flujos en uno de alta velocidad
- **Servicios**: Voz, datos, video con QoS
*En la estructura interna: contenedores (C) → contenedores virtuales → multiplexación → línea*
> Narración: La arquitectura tiene tres capas. La física usa fibra óptica y convierte la señal eléctrica en óptica. La de transporte multiplexa varios flujos en uno de alta velocidad, con estructura jerárquica. Y la de servicios ofrece voz, datos y video con calidad de servicio. En la estructura interna, los datos se agrupan en contenedores, luego contenedores virtuales, y después se multiplexan y se arman en la capa de línea.

### Aplicaciones de SDH
**Transporte**
- **Voz:** llamadas, videoconferencia
- **Datos:** bases de datos, aplicaciones empresariales, nube
- **Redes de transporte:** interconectan nodos y conmutadores
**Redes móviles y de acceso**
- **Backhaul** de estaciones base **3G y 4G**
- **Redes de acceso:** llevan el tráfico del cliente al **núcleo**
- Equipos: **multiplexores, demultiplexores y regeneradores**
> Narración: En transporte, S D H lleva voz, como llamadas y videoconferencia; datos, como bases de datos, aplicaciones empresariales y nube; y sirve como red de transporte que interconecta nodos y conmutadores. En redes móviles, se usa como backhaul de estaciones base tres G y cuatro G. En redes de acceso, lleva el tráfico del cliente hacia el núcleo. Los equipos son multiplexores, demultiplexores y regeneradores.

### Quiz: ¿Cuál es la velocidad de un STM-1?
- a) 622 Mbps
- b) 2,5 Gbps
- c) 155 Mbps
- d) 10 Gbps
**Correcta: c** — STM-1 = 155 Mbps; es el nivel base de SDH.

### Quiz: ¿Qué diferencia fundamental tiene SDH frente a PDH?
- a) SDH es síncrona con un reloj único
- b) SDH usa solo cobre
- c) SDH no tiene niveles
- d) SDH tiene menor capacidad
**Correcta: a** — SDH sincroniza todos los equipos con una única fuente de reloj.

### Quiz: Un STM-16 equivale a:
- a) 4 × STM-1
- b) 8 × STM-1
- c) 32 × STM-1
- d) 16 × STM-1
**Correcta: d** — STM-n = n × 155 Mbps; STM-16 ≈ 2,5 Gbps.

### Caso práctico
**Enunciado:** Un operador móvil lleva el backhaul de 4 estaciones base con enlaces de 100 Mbps cada una hacia el núcleo. (1) ¿Cuánto tráfico suma? (2) ¿Basta un STM-1? (3) ¿Qué ventaja da SDH para la continuidad del servicio? (4) Si crece a 20 estaciones, ¿qué nivel STM es el mínimo? ==Resuelva.==
**Solución:**
- (1) **4 × 100 = 400 Mbps**
- (2) **No**: 400 Mbps > 155 Mbps; **hace falta STM-4 (622 Mbps)**
- (3) **Mecanismos de respaldo y protección** y **gestión de fallas**
- (4) **20 × 100 = 2 000 Mbps** → **STM-16 (2,5 Gbps)**

### Resumen para el examen
- **SDH:** transmisión óptica **síncrona** con **un reloj único**
- **STM-1 155 Mbps · STM-4 622 Mbps · STM-16 2,5 Gbps · STM-64 10 Gbps**
- **Ventajas sobre PDH:** capacidad, menos errores, **respaldo, gestión de fallas**
- **Usos:** transporte de voz y datos, **backhaul 3G/4G**, acceso y troncales
> Narración: Para llevar al examen. S D H es transmisión óptica síncrona con un reloj único. Los niveles son S T M uno, ciento cincuenta y cinco megabits; S T M cuatro, seiscientos veintidós; S T M dieciséis, dos coma cinco gigabits; y S T M sesenta y cuatro, diez gigabits. Frente a P D H ofrece más capacidad, menos errores, respaldo y gestión de fallas. Y se usa en transporte de voz y datos, backhaul tres G y cuatro G, acceso y troncales.

## 09 - DWDM: multiplexación densa por longitud de onda
*Spec:* `specs/Redes de Telecomunicaciones - 09 - DWDM: multiplexación densa por longitud de onda.json` · Fuente: diapositivas de clase

### ==DWDM==: multiplexación densa por longitud de onda
*Lambdas · canales · EDFA · OTN*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema nueve: D W D M, multiplexación densa por longitud de onda. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Por qué DWDM?
**El problema**
- En **STM-64 (10 Gbps)** el ancho de bit es de **picosegundos**
- Sobre esa velocidad la fibra **altera sus parámetros** de transmisión
- Aparecen **disturbios**: disminución de amplitud y **distorsión** de pulsos
**La solución**
- En vez de acelerar un solo canal, **enviar varias longitudes de onda** por la misma fibra
- Cada longitud de onda (**lambda**, un «color») lleva un **canal independiente**
- Se multiplica la **capacidad** sin tender más fibra
> Narración: El problema: en S T M sesenta y cuatro, a diez gigabits, el ancho de bit es de picosegundos. Sobre esa velocidad la fibra altera sus parámetros y aparecen disturbios: menor amplitud y distorsión de pulsos. La solución: en vez de acelerar un solo canal, enviar varias longitudes de onda por la misma fibra. Cada lambda, un color, lleva un canal independiente, y se multiplica la capacidad sin tender más fibra.

### ¿Qué es DWDM?
- **Dense Wavelength Division Multiplexing**: forma de **WDM** muy densa
- Transmite **simultáneamente** muchas señales de **distintas longitudes de onda** por **una sola fibra**
- Cada canal usa una lambda distinta, así que **no interfieren entre sí**
- El receptor usa un **demultiplexor** que separa las lambdas
> Narración: D W D M significa multiplexación densa por división de longitud de onda. Es una forma muy densa de W D M. Transmite simultáneamente muchas señales de distintas longitudes de onda por una sola fibra. Cada canal usa una lambda distinta, así que no interfieren entre sí. Y el receptor usa un demultiplexor que separa las lambdas.

### Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| **Rango de longitudes de onda** | **1530 – 1625 nm** |
| **Número de canales** | Hasta **80 – 96** |
| **Espaciado entre canales** | **0,8 a 0,4 nm** |
| **Velocidad por canal** | Hasta **100 Gbps** |

*Nota:* Capacidad total = número de canales × velocidad por canal
> Narración: El rango de longitudes de onda es de mil quinientos treinta a mil seiscientos veinticinco nanómetros. Admite hasta ochenta a noventa y seis canales. El espaciado entre canales es de cero coma ocho a cero coma cuatro nanómetros. Y la velocidad llega hasta cien gigabits por canal. La capacidad total es el número de canales por la velocidad por canal.

### Cómo funciona un enlace DWDM
**Láseres → Multiplexor → Amplificador → Demultiplexor → Receptor**
- **Láseres**: Una lambda por canal
- **Multiplexor**: Combina en una fibra
- **Amplificador**: Refuerza todos los canales
- **Demultiplexor**: Separa las lambdas
- **Receptor**: Convierte a datos
*La amplificación es óptica: no se convierte la señal a eléctrica*
> Narración: Cómo funciona un enlace: un láser por canal, cada uno con su lambda; el multiplexor combina todo en una fibra; los amplificadores refuerzan todos los canales a la vez; el demultiplexor separa las lambdas; y el receptor convierte cada una en datos. La amplificación es óptica: no se convierte la señal a eléctrica.

### Amplificación y gestión
| Elemento | Función |
|---|---|
| **EDFA** | Amplificador de **fibra dopada con erbio** |
| **SOA** | Amplificador óptico de **semiconductor** |
| **Raman** | Amplifica **en la propia fibra** |
| **Filtros y redes de difracción** | **Multiplexan y demultiplexan** longitudes de onda |
| **Gestión de red** | Mide **calidad y potencia por canal** y ajusta lambda y potencia |

*Nota:* DWDM-OTN: transporte óptico en redes de gran capacidad
> Narración: E D F A es el amplificador de fibra dopada con erbio. S O A es el amplificador óptico de semiconductor. Raman amplifica en la propia fibra. Los filtros de interferencia y las redes de difracción multiplexan y demultiplexan las longitudes de onda. Y la gestión de red mide la calidad y la potencia de cada canal, y ajusta lambda y potencia. D W D M con O T N es el transporte óptico en redes de gran capacidad.

### Aplicaciones de DWDM
**Redes y centros de datos**
- **Troncales de larga distancia** de telecomunicaciones
- **Interconexión de data centers** y edificios
- Más **velocidad y fiabilidad** entre servidores
**Medios y ciencia**
- **Video** HD y UHD sin pérdida de calidad
- **Televisión** por cable y satélite
- **Ciencia:** señales ópticas, por ejemplo en **LIGO**
> Narración: En redes y centros de datos: troncales de larga distancia, interconexión de data centers y edificios, con más velocidad y fiabilidad entre servidores. En medios y ciencia: video H D y U H D sin pérdida de calidad, televisión por cable y satélite, y señales ópticas en experimentos científicos, como L I G O.

### Quiz: ¿Qué distingue a cada canal en DWDM?
- a) Su dirección IP
- b) Su longitud de onda (lambda)
- c) Su tamaño de celda
- d) Su número de DLCI
**Correcta: b** — Cada canal viaja en una lambda distinta por la misma fibra.

### Quiz: ¿Qué amplificador usa fibra dopada con erbio?
- a) Raman
- b) SOA
- c) Regenerador eléctrico
- d) EDFA
**Correcta: d** — EDFA = Erbium-Doped Fiber Amplifier.

### Quiz: Si un sistema DWDM tiene 40 canales de 100 Gbps, su capacidad total es:
- a) 4 Tbps
- b) 400 Gbps
- c) 40 Gbps
- d) 10 Tbps
**Correcta: a** — 40 × 100 Gbps = 4 000 Gbps = 4 Tbps.

### Caso práctico
**Enunciado:** Un operador debe llevar 8 Tbps entre dos ciudades con una sola fibra. (1) ¿Cuántos canales de 100 Gbps necesita? (2) ¿Cabe en un sistema de 96 canales? (3) ¿Por qué se requieren amplificadores en un tramo largo? (4) ¿Qué ventaja da DWDM frente a tender más fibras? ==Resuelva.==
**Solución:**
- (1) **8 000 Gbps ÷ 100 Gbps = 80 canales**
- (2) **Sí**: 80 ≤ 96 canales
- (3) La señal óptica **se atenúa con la distancia**: **EDFA** u otro amplificador la refuerza
- (4) **Multiplica la capacidad** de la fibra existente: **menos costo y obra**

### Resumen para el examen
- **DWDM:** muchas **lambdas** en **una sola fibra**, cada una un canal
- **1530–1625 nm**, hasta **80–96 canales**, espaciado **0,8–0,4 nm**, hasta **100 Gbps** por canal
- **Capacidad = canales × velocidad por canal**
- **EDFA/SOA/Raman** amplifican sin pasar a eléctrico; usos: troncales y data centers
> Narración: Para llevar al examen. D W D M pone muchas lambdas en una sola fibra, cada una como un canal. Opera entre mil quinientos treinta y mil seiscientos veinticinco nanómetros, con hasta ochenta a noventa y seis canales, espaciado de cero coma ocho a cero coma cuatro nanómetros, y hasta cien gigabits por canal. La capacidad es canales por velocidad por canal. Y E D F A, S O A y Raman amplifican sin pasar a eléctrico; se usa en troncales y data centers.

## 10 - 1G y 2G: GSM, GPRS y EDGE
*Spec:* `specs/Redes de Telecomunicaciones - 10 - 1G y 2G: GSM, GPRS y EDGE.json` · Fuente: diapositivas de clase

### ==1G y 2G==: GSM, GPRS y EDGE
*Analógico a digital · TDMA · HLR y VLR · handoff*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema diez: uno G y dos G, con G S M, G P R S y EDGE. Después, tres preguntas tipo examen y un caso aplicado.

### De 1G a 2G
**1G (analógica)**
- Tecnología **analógica**: solo **voz**, sin datos
- **Ineficiente** en ancho de banda
- **Pocas llamadas** simultáneas
- **Sin seguridad**; propensa a interferencia
**2G GSM (digital, desde 1990)**
- **Voz, SMS y datos** (14,4 kbps)
- **Cifrado** de la información
- Permite **roaming** entre países
- Más **eficiencia** y calidad
> Narración: La primera generación era analógica: solo voz, sin datos. Era ineficiente en ancho de banda, soportaba pocas llamadas simultáneas, no tenía seguridad y era propensa a la interferencia. La segunda generación, G S M, es digital y llegó desde mil novecientos noventa. Integra voz, mensajes de texto y datos a catorce coma cuatro kilobits, cifra la información y permite el roaming entre países.

### Especificaciones técnicas de GSM
| Parámetro | Valor |
|---|---|
| **Acceso múltiple** | **TDMA** (y **FDMA** por portadoras) |
| **Ancho de banda por portadora** | **200 kHz** |
| **Usuarios por portadora** | Hasta **8** (ranuras de tiempo) |
| **Bandas** | **900 / 1800 MHz** (850 / 1900 en América) |
| **Seguridad** | Cifrado de voz y mensajes; **SIM** |

*Nota:* GSM = Global System for Mobile Communications. Modulación típica: GMSK
> Narración: Acceso múltiple: T D M A, y F D M A por portadoras. Ancho de banda por portadora: doscientos kilohertz. Usuarios por portadora: hasta ocho, en ranuras de tiempo. Bandas: novecientos y mil ochocientos megahertz, y ochocientos cincuenta y mil novecientos en América. Y seguridad: cifrado de voz y mensajes, con la tarjeta S I M. G S M significa sistema global para comunicaciones móviles; su modulación típica es G M S K.

### Registros del subsistema de red
| Registro | Qué almacena |
|---|---|
| **HLR** (Home Location Register) | Base de datos **principal** de abonados: identidad, servicios y localización parcial |
| **VLR** (Visitor Location Register) | Información **temporal** de los móviles en el área de una **MSC** |
| **EIR** (Equipment Identity Register) | Datos de **terminales**; impide el acceso de equipos **robados** |
| **AuC** (Authentication Center) | Parámetros de **seguridad**; solo en el AuC y la **SIM** |

*Nota:* Memoriza: HLR = casa · VLR = visitante · EIR = equipos · AuC = autenticación
> Narración: El H L R es la base de datos principal de abonados: identidad, servicios y localización parcial. El V L R guarda información temporal de los móviles en el área de una M S C. El E I R guarda datos de terminales e impide el acceso de equipos robados. Y el A u C guarda los parámetros de seguridad, que solo residen allí y en la S I M.

### GSM, GPRS y EDGE
| Tecnología | Qué aporta | Velocidad |
|---|---|---|
| **GSM** | Voz y datos por **conmutación de circuitos** | **14,4 kbps** |
| **GPRS (2.5G)** | Servicio general de **paquetes** vía radio; «siempre conectado», SMS, MMS y correo | **56 – 114 kbps** |
| **EDGE (2.75G)** | Datos **mejorados** para la evolución de GSM; **puente a 3G** | Mayor que GPRS |

*Nota:* GPRS envía unos 30 SMS por minuto; GSM, entre 6 y 10
> Narración: G S M ofrece voz y datos por conmutación de circuitos, a catorce coma cuatro kilobits. G P R S, dos coma cinco G, es el servicio general de paquetes vía radio: siempre conectado, con S M S, M M S y correo, de cincuenta y seis a ciento catorce kilobits. Y EDGE, dos coma setenta y cinco G, son datos mejorados para la evolución de G S M, un puente hacia tres G. G P R S envía unos treinta mensajes por minuto; G S M, entre seis y diez.

### Handoff vs handover
**Handoff**
- Transfiere una llamada o sesión **de una celda a otra** de la **misma red**
- Sin interrupciones notables para el usuario
**Handover**
- Concepto **más amplio**
- Entre **distintas tecnologías** (4G a 3G) o **redes de distintos operadores**
- Incluye **decisiones** según señal, carga y QoS
> Narración: Handoff es transferir una llamada o sesión de una celda a otra dentro de la misma red, sin interrupciones notables para el usuario. Handover es un concepto más amplio: entre distintas tecnologías, por ejemplo de cuatro G a tres G, o entre redes de distintos operadores, e incluye decisiones según señal, carga y calidad de servicio.

### Quiz: ¿Cuántos usuarios soporta una portadora GSM de 200 kHz?
- a) 2
- b) 4
- c) 16
- d) 8
**Correcta: d** — TDMA: 8 ranuras de tiempo por portadora.

### Quiz: ¿Qué registro almacena la información principal de los abonados en GSM?
- a) HLR
- b) VLR
- c) EIR
- d) AuC
**Correcta: a** — El HLR es la base de datos principal de abonados.

### Quiz: GPRS se caracteriza por:
- a) Ser analógico
- b) Conmutación de paquetes con 56–114 kbps
- c) Solo voz
- d) Usar ATM
**Correcta: b** — GPRS es el servicio general de paquetes vía radio (2.5G).

### Caso práctico
**Enunciado:** Un operador tiene 10 portadoras GSM de 200 kHz. (1) ¿Cuántos usuarios simultáneos admite? (2) ¿Qué ancho de banda ocupa en total? (3) Un usuario cruza de una celda a otra de la misma red durante una llamada: ¿handoff o handover? (4) ¿Qué elemento impide el acceso de un celular robado? ==Resuelva.==
**Solución:**
- (1) **10 × 8 = 80 usuarios** simultáneos
- (2) **10 × 200 kHz = 2 MHz**
- (3) **Handoff**: misma red, de celda a celda
- (4) El **EIR** (registro de identidad de equipos)

### Resumen para el examen
- **1G** analógica, sin seguridad · **2G GSM** digital, cifrado, roaming, SMS
- **GSM:** TDMA, **200 kHz**, **8 usuarios**, 900/1800 MHz (850/1900 América)
- **HLR · VLR · EIR · AuC** (registros del subsistema de red)
- **GPRS 56–114 kbps** (2.5G) · **EDGE** (2.75G) · **Handoff** (misma red) vs **handover** (más amplio)
> Narración: Para llevar al examen. Uno G es analógica y sin seguridad; dos G G S M es digital, con cifrado, roaming y S M S. G S M usa T D M A, doscientos kilohertz, ocho usuarios y bandas de novecientos y mil ochocientos, ochocientos cincuenta y mil novecientos en América. Los registros son H L R, V L R, E I R y A u C. G P R S llega de cincuenta y seis a ciento catorce kilobits y EDGE es dos coma setenta y cinco G. Y handoff es dentro de la misma red; handover es un concepto más amplio.

## 11 - 3G UMTS: arquitectura y HSPA
*Spec:* `specs/Redes de Telecomunicaciones - 11 - 3G UMTS: arquitectura y HSPA.json` · Fuente: diapositivas de clase

### ==3G UMTS==: arquitectura y HSPA
*WCDMA · Nodo B · RNC · SGSN · GGSN · interfaces Iu*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema once: tres G U M T S, su arquitectura y H S P A. Después, tres preguntas tipo examen y un caso aplicado.

### 3G y UMTS
- **3G:** transferencia de **multimedia**, conectividad permanente y hasta **7 veces más rápida** que la conexión telefónica estándar
- **UMTS** (Universal Mobile Telecommunications System): estándar 3G definido por **3GPP**
- Velocidad de hasta **2 Mbps**; permite **videollamadas**
- Más **estabilidad y seguridad** que 2G: autenticación y cifrado
> Narración: La tercera generación busca transferir multimedia, con conectividad permanente y hasta siete veces más velocidad que la conexión telefónica estándar. U M T S es el estándar tres G definido por el 3 G P P, con velocidades de hasta dos megabits, que permite videollamadas y ofrece más estabilidad y seguridad que dos G, con autenticación y cifrado.

### Evolución de la velocidad
| Tecnología | Nombre | Velocidad aproximada |
|---|---|---|
| **GSM** | 2G | 14,4 kbps |
| **GPRS** | 2.5G | 56 – 114 kbps |
| **UMTS** | 3G (WCDMA) | hasta **2 Mbps** |
| **HSDPA («H»)** | 3.5G, 3G+, Turbo3G | hasta **14 Mbps** (bajada) |
| **HSPA+ («H+»)** | 3.75G | más de **14 Mbps**; hasta 21 Mbps |

*Nota:* HSDPA = High Speed Downlink Packet Access
> Narración: G S M, dos G, catorce coma cuatro kilobits. G P R S, dos coma cinco G, de cincuenta y seis a ciento catorce kilobits. U M T S, tres G con W C D M A, hasta dos megabits. H S D P A, la H en la pantalla, conocida como tres coma cinco G, tres G más o Turbo tres G, hasta catorce megabits en bajada. Y H S P A más, la H más, con más de catorce megabits, hasta veintiuno.

### Arquitectura general de UMTS
**UE → Node B → RNC → Núcleo (CN)**
- **UE**: Equipo de usuario
- **Node B**: Estación base (interfaz Uu)
- **RNC**: Controla varios Node B
- **Núcleo (CN)**: MSC, SGSN, GGSN
*UTRAN = Node B + RNC (red de acceso) · Núcleo en dos dominios: CS (circuitos) y PS (paquetes)*
> Narración: La arquitectura va del equipo de usuario, U E, al Node B, la estación base, con la interfaz aérea U u. El Node B se conecta al R N C, que controla varios Node B. Luego viene el núcleo, con M S C, S G S N y G G S N. La red de acceso, U T R A N, es Node B más R N C. Y el núcleo se divide en dos dominios: conmutación de circuitos y conmutación de paquetes.

### Elementos de la red UMTS
| Elemento | Función |
|---|---|
| **Node B** | Interfaz aérea: **transmite y recibe** señales de radio; **control de potencia** |
| **RNC** | Controla varios Node B: **acceso, handover y recursos de radio** |
| **MSC** | Centro de conmutación: **llamadas de voz**, movilidad y autenticación |
| **SGSN** | **Paquetes**: movilidad, autenticación y enrutamiento hacia el exterior |
| **GGSN** | **Pasarela a Internet**: enrutamiento y asignación de direcciones IP |

*Nota:* Dominio CS: MSC · Dominio PS: SGSN y GGSN
> Narración: El Node B maneja la interfaz aérea: transmite y recibe señales de radio y controla la potencia. El R N C controla varios Node B: acceso, handover y recursos de radio. La M S C es el centro de conmutación de voz. El S G S N maneja paquetes: movilidad, autenticación y enrutamiento. Y el G G S N es la pasarela a Internet, con enrutamiento y asignación de direcciones I P. El dominio de circuitos usa la M S C; el de paquetes, el S G S N y el G G S N.

### Interfaces y protocolos
| Interfaz | Une | Protocolo |
|---|---|---|
| **Uu** | UE ↔ Node B (**WCDMA**) | — |
| **Iub** | Node B ↔ RNC | **NBAP**, ALCAP |
| **Iur** | RNC ↔ RNC (**nueva**, sin equivalente en GSM; permite **soft handover**) | **RNSAP** |
| **Iu** (Iu-CS / Iu-PS) | RNC ↔ núcleo (MSC / SGSN) | **RANAP** |

*Nota:* El transporte en la red de acceso usa ATM
> Narración: La interfaz U u une el equipo de usuario con el Node B, mediante W C D M A. La interfaz I u b une el Node B con el R N C, con los protocolos N B A P y A L C A P. La I u r une un R N C con otro; es nueva, sin equivalente en G S M, y permite el soft handover, con el protocolo R N S A P. Y la I u une el R N C con el núcleo, M S C o S G S N, con R A N A P. El transporte en la red de acceso usa A T M.

### Quiz: ¿Qué interfaz aérea usa UMTS entre el equipo de usuario y el Node B?
- a) TDMA
- b) WCDMA
- c) FDMA puro
- d) OFDMA
**Correcta: b** — La interfaz Uu se basa en WCDMA.

### Quiz: ¿Qué elemento actúa como pasarela hacia Internet y asigna direcciones IP?
- a) RNC
- b) SGSN
- c) MSC
- d) GGSN
**Correcta: d** — El GGSN conecta la red UMTS con redes externas.

### Quiz: La interfaz Iur permite:
- a) Soft handover entre RNC distintos
- b) Conectar el Node B con el RNC
- c) Conectar el núcleo con Internet
- d) Cifrar la SIM
**Correcta: a** — Iur comunica RNC con RNC; sin ella, solo hay hard handover.

### Caso práctico
**Enunciado:** Un usuario hace una videollamada en un auto y pasa del área de un RNC a otra de un RNC distinto. (1) ¿Qué interfaz permite el soft handover? (2) ¿Qué elemento controla el handover? (3) ¿Qué elemento da salida a Internet para sus datos? (4) ¿Cuánto tarda en bajar un archivo de 28 MB a 2 Mbps? ==Resuelva.==
**Solución:**
- (1) La interfaz **Iur** (RNC ↔ RNC)
- (2) El **RNC**
- (3) El **GGSN** (vía el SGSN, dominio de paquetes)
- (4) **28 MB × 8 = 224 Mbit ÷ 2 Mbps = 112 s** (≈ 1 min 52 s)

### Resumen para el examen
- **UMTS:** 3G con **WCDMA**, hasta 2 Mbps; **HSDPA** hasta 14 Mbps; **HSPA+** 21 Mbps
- **UTRAN:** Node B + RNC · **Núcleo:** MSC (circuitos), SGSN y GGSN (paquetes)
- **Interfaces:** Uu, Iub, **Iur** (soft handover), Iu · **NBAP, ALCAP, RANAP, RNSAP**
- Transporte en la red de acceso: **ATM**
> Narración: Para llevar al examen. U M T S es tres G con W C D M A, hasta dos megabits; H S D P A llega a catorce megabits y H S P A más, a veintiuno. La U T R A N es Node B más R N C, y el núcleo tiene M S C para circuitos, y S G S N y G G S N para paquetes. Las interfaces son U u, I u b, I u r, que permite soft handover, e I u. Los protocolos son N B A P, A L C A P, R A N A P y R N S A P. Y el transporte en la red de acceso es A T M.

## 12 - 4G LTE: OFDMA, MIMO y núcleo EPC
*Spec:* `specs/Redes de Telecomunicaciones - 12 - 4G LTE: OFDMA, MIMO y núcleo EPC.json` · Fuente: diapositivas de clase

### ==4G LTE==: OFDMA, MIMO y núcleo EPC
*eNodeB · MME · SGW · PGW · HSS · PCRF · IMS*
<sub>Repaso privados · Redes de Telecomunicaciones</sub>
> Narración: Repaso de redes de telecomunicaciones. Tema doce, el último: cuatro G L T E. O F D M A, M I M O y el núcleo E P C. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es 4G LTE?
- **LTE** = **Long Term Evolution**: evolución de las redes móviles anteriores, como 3G
- Según la **UIT**, una red es 4G si alcanza **100 Mbps en movimiento** y **1 Gbps en reposo**
- **Basada en IP**: conmutación de paquetes
- Entre **5 y 10 veces más rápida** que 3G; velocidades típicas de **5 a 100 Mbps** de bajada y **2 a 50 Mbps** de subida
> Narración: L T E significa evolución a largo plazo: es la evolución de redes móviles anteriores, como tres G. Según la U I T, una red es cuatro G si alcanza cien megabits en movimiento y un gigabit en reposo. Está basada en I P, con conmutación de paquetes. Es entre cinco y diez veces más rápida que tres G, con velocidades típicas de cinco a cien megabits de bajada y dos a cincuenta de subida.

### Técnicas que mejoran la eficiencia
| Técnica | Qué hace | Beneficio |
|---|---|---|
| **OFDMA** | **Subportadoras ortogonales** por usuario | Más **usuarios** sin interferirse |
| **MIMO** | **Múltiples antenas** (Tx y Rx) | Mejor **señal** y más velocidad |
| **QAM avanzada** | Más símbolos por **amplitud y fase** | Más **bits por símbolo** |
| **Resultado** | Mayor **eficiencia espectral** | Más datos y **menor latencia** |

*Nota:* OFDMA = acceso múltiple por división de frecuencia ortogonal · MIMO = Multiple Input Multiple Output
> Narración: O F D M A divide el ancho de banda en subportadoras ortogonales asignadas a distintos usuarios: más usuarios sin interferirse y mayor capacidad. M I M O usa múltiples antenas de transmisión y recepción: mejor calidad de señal, menos interferencia y más velocidad. La Q A M avanzada usa más símbolos con combinaciones de amplitud y fase: más bits por símbolo. El resultado es mayor eficiencia espectral y menor latencia.

### Arquitectura LTE
**UE → eNodeB → EPC → Redes externas**
- **UE**: Terminal de usuario
- **eNodeB**: Estación base (E-UTRAN)
- **EPC**: MME, SGW, PGW, HSS, PCRF
- **Redes externas**: Internet, IMS
*El eNodeB integra las funciones de acceso en un solo punto; el EPC es el núcleo (core) basado en IP*
> Narración: La arquitectura va del terminal de usuario al e Node B, la estación base de la red de acceso E UTRAN, luego al núcleo E P C, que incluye M M E, S G W, P G W, H S S y P C R F, y finalmente a redes externas, como Internet e I M S. El e Node B integra las funciones de acceso en un solo punto, y el E P C es el núcleo basado en I P.

### Elementos del EPC
| Elemento | Función |
|---|---|
| **eNodeB** | Transmite paquetes IP, gestiona **recursos de radio**, **handover** y **control de potencia**; elige el **MME** |
| **MME** | **Plano de control**: señalización, **movilidad**, autenticación; **selecciona SGW y PGW** |
| **SGW** | **Enruta paquetes** de usuario y controla el handover entre eNodeB |
| **PGW** | **Puerta de enlace** a redes externas; **asigna direcciones IP** |
| **HSS** | Base de datos de **suscriptores** (**HLR + AuC**): autenticación y autorización |
| **PCRF** | **Políticas, tarificación** y control de **QoS** |

*Nota:* HLR + AuC de 2G/3G se centralizan en el HSS
> Narración: El e Node B transmite paquetes I P, gestiona recursos de radio, handover y control de potencia, y elige el M M E. El M M E es el plano de control: señalización, movilidad y autenticación, y selecciona el S G W y el P G W. El S G W enruta los paquetes de usuario y controla el handover entre e Node B. El P G W es la puerta de enlace a redes externas y asigna direcciones I P. El H S S es la base de datos de suscriptores: centraliza el H L R y el A u C. Y el P C R F maneja políticas, tarificación y calidad de servicio.

### IMS y aplicaciones
**IMS (IP Multimedia Subsystem)**
- Plataforma que da **inteligencia** a la red
- Basada en **SIP**; permite **VoLTE** (voz sobre LTE)
- **P-CSCF, I-CSCF, S-CSCF**
- **SBC** controla la señalización con redes externas
**Aplicaciones de 4G**
- **Streaming** HD/4K, videoconferencia, juegos en línea
- **M2M e IoT** en industria
- **Monitoreo remoto** y mantenimiento predictivo
- **Logística**, realidad aumentada y virtual; **5G** como sucesor
> Narración: El I M S es la plataforma que da inteligencia a la red. Se basa en S I P y permite VoLTE, voz sobre L T E. Incluye P C S C F, I C S C F y S C S C F, y el S B C controla la señalización con redes externas. Aplicaciones: streaming H D y cuatro K, videoconferencia y juegos en línea; M dos M e I o T en la industria; monitoreo remoto y mantenimiento predictivo; y logística, realidad aumentada y virtual. El sucesor es cinco G.

### Quiz: ¿Qué elemento del EPC asigna las direcciones IP a los terminales y da salida a redes externas?
- a) MME
- b) SGW
- c) PGW
- d) HSS
**Correcta: c** — El PGW es la puerta de enlace hacia otras redes y asigna las IP.

### Quiz: MIMO consiste en:
- a) Usar múltiples antenas de transmisión y recepción
- b) Dividir el tiempo en ranuras
- c) Usar una sola portadora de 200 kHz
- d) Usar celdas de 53 bytes
**Correcta: a** — MIMO = Multiple Input Multiple Output.

### Quiz: El HSS de LTE centraliza las funciones de:
- a) MSC y BSC
- b) RNC y Node B
- c) SGSN y GGSN
- d) HLR y AuC
**Correcta: d** — HSS = HLR + AuC: base de datos de suscriptores y autenticación.

### Caso práctico
**Enunciado:** Un usuario llama por VoLTE, descarga un video y se mueve entre dos eNodeB. (1) ¿Qué elemento selecciona el SGW y el PGW? (2) ¿Quién controla el handover entre eNodeB en el plano de usuario? (3) ¿Qué plataforma da soporte a la voz sobre LTE? (4) ¿Qué técnica permite que varios usuarios compartan el ancho de banda sin interferirse? ==Resuelva.==
**Solución:**
- (1) El **MME** (plano de control)
- (2) El **SGW** (también el eNodeB gestiona el handover radio)
- (3) El **IMS**, basado en **SIP**, con el **SBC**
- (4) **OFDMA**: subportadoras ortogonales por usuario

### Resumen para el examen
- **4G (UIT):** 100 Mbps en movimiento y 1 Gbps en reposo; **LTE** = evolución, basada en IP
- **OFDMA, MIMO y QAM avanzada** → eficiencia espectral y baja latencia
- **eNodeB + EPC:** **MME** (control), **SGW**, **PGW** (IP y salida), **HSS** (HLR+AuC), **PCRF** (políticas)
- **IMS/SIP/SBC** para VoLTE · usos: streaming, IoT/M2M, industria 4.0 · sucesor: **5G**
> Narración: Para llevar al examen. Cuatro G, según la U I T, es cien megabits en movimiento y un gigabit en reposo; L T E es la evolución, basada en I P. O F D M A, M I M O y Q A M avanzada dan eficiencia espectral y baja latencia. La arquitectura es e Node B más E P C: M M E para control, S G W, P G W para I P y salida, H S S que reúne H L R y A u C, y P C R F para políticas. El I M S con S I P y S B C da VoLTE. Se usa en streaming, I o T, M dos M e industria cuatro punto cero, y el sucesor es cinco G.


# Método: del problema a una arquitectura que evoluciona

La arquitectura **no viene dada**. Nada de este método supone SPA, Nginx, FastAPI, PostgreSQL, Docker ni
microservicios: cada pieza se elige porque el problema la pide, y se dice por qué (`porque`). El ejemplo
de la skill (una distribuidora con Strangler Fig) enseña el **nivel de detalle y los principios del HTML**,
nunca qué arquitectura usar.

## 1. Entender el problema (5 min)

1. **Problemas** (de 3 a 6): cada uno es una frase de negocio con su consecuencia («cambiar un precio
   detiene el despacho»). Se numeran: el mapa los marca con insignias y la línea de tiempo dice cuándo se
   abren, avanzan y se resuelven.
2. **Restricciones duras:** plazo, «sin detener la operación», regulación (GDPR, HIPAA, PCI), presupuesto,
   equipo, legado que no se puede tocar, conectividad (sitios sin red, edge), volumen y picos.
3. **Atributos de calidad que deciden** (2 o 3, no 10): disponibilidad, latencia, consistencia,
   escalabilidad, seguridad, costo, time-to-market, facilidad de cambio, operabilidad, privacidad.
   Cada uno con el escenario que lo hace importar («a las 7 a. m. entran 3 000 pedidos en 10 min»),
   tomado del caso; si el caso no da la cifra, no se inventa: se dice «pico de la mañana».
4. **Actores y sistemas externos:** quién usa el sistema (roles) y con qué se integra (ERP, pasarela,
   sensores, otros equipos).

## 2. Elegir el estilo (con variantes)

Se generan **variantes reales** (subagentes, `--variantes`, por defecto 3), cada una con un estilo
distinto que podría resolver el caso, y se elige con una tabla de criterios. Catálogo (no exhaustivo):

| Estilo | Cuándo sí | Cuándo no |
|---|---|---|
| Monolito modular | Equipo chico, dominio aún confuso, time-to-market | Partes con ritmos de cambio o escala muy distintos |
| Microservicios | Equipos independientes, partes que escalan o cambian distinto, despliegue por servicio | Equipo chico, sin observabilidad ni CI/CD maduros |
| Orientada a eventos (pub-sub, event sourcing, CQRS) | Muchos consumidores de un hecho, desacople temporal, auditoría | Flujos simples request-respuesta, consistencia fuerte inmediata |
| Serverless / funciones | Carga intermitente o con picos, poco estado, pago por uso | Procesos largos, latencia estricta en frío, mucho estado |
| Strangler Fig sobre un legado | Modernizar sin apagar: fachada + extracción por partes | Sistema pequeño que se puede reemplazar de una vez |
| Hexagonal / limpia | Reglas de negocio ricas que deben sobrevivir a la tecnología | CRUD sin reglas |
| Edge / IoT (fog) | Sitios con mala conectividad, latencia local, muchos dispositivos | Todo centralizado y con buena red |
| Plataforma de datos (lakehouse, ETL/ELT, streaming) | Analítica, IA, muchas fuentes | Transaccional puro |
| Móvil offline-first | Usuarios en campo sin red estable | Solo escritorio en oficina |
| Multi-tenant SaaS | Muchos clientes con aislamiento | Un solo cliente |
| Mainframe / batch + APIs | Núcleo legado estable con canales nuevos | Greenfield |

Se pueden **combinar** (núcleo modular + eventos + un par de funciones). La variante elegida y las
descartadas aparecen en la sección «Estrategias» con **por qué esta y no las otras** (una línea cada una).

## 3. Capas y componentes

- **Capas (zonas)** según el estilo elegido, no una plantilla fija: p. ej. «Canales · Borde · Dominio ·
  Integración · Datos · Plataforma · Operación», o «Dispositivos · Gateway · Nube · Analítica», o
  «Apps · Funciones · Colas · Almacenes». Cada capa tiene `detalle` (una línea + lista corta).
- **Componentes (nodos):** uno por responsabilidad clara. Cada uno con `detalle` («Qué hace»: una línea y
  una lista), `porque` (qué problema resuelve o qué atributo protege), tipo correcto (`servicio`, `bd`,
  `cola`, `cliente`, `externo`, `dispositivo`…), y marcas `legacy`, `existente`, `simulado` o `categoria`
  cuando correspondan.
- **Lo que se puede simular dice SIMULADO**: todo sistema externo (pasarela, ERP, caja de un proveedor,
  correo y SMS, core bancario, APIs de terceros) y todo dispositivo físico (sensores, lectores, PLC, cajas,
  terminales) lleva `"simulado": true`: así se demostraría sin depender de él (mock o simulador). Si no
  aplica (Internet, el navegador del cliente), `"simulado": false` con su razón en `detalle`. Lo mismo para
  los equipos de la vista física que sean dispositivos o servicios de terceros.
- **Enlaces** con etiqueta corta del contrato real (`POST /pedidos`, `pedido_creado`, `gRPC`, `SQL`).
- **Fronteras:** el sistema, la solución, los externos, y las que expliquen algo (App móvil, Plataforma de
  datos). **Siempre dos, en cualquier arquitectura** (son principios del HTML, no tecnologías):
  - **Frontend** (título que empiece con «Frontend», p. ej. «Frontend · app y pantallas de planta»):
    rodea lo que usa la gente —web, app móvil, pantalla de sucursal o de planta, tablero, kiosco, incluso
    una plataforma existente que cambia su integración— y lleva **todos los flujos** de los usuarios con
    sus alternativas y errores, el mapa de **pantallas**, los **casos de uso** por actor y los **4 estados**
    de pantalla. Si los usuarios no tienen pantalla (un proceso por lotes), el «frontend» es la interfaz
    con la que se opera o consulta (tablero, reporte, consola).
  - **Backend** (título que empiece con «Backend»): rodea lo que corre del lado del servidor —API,
    servicios, funciones, procesos de datos— y lleva los **endpoints o eventos** (ruta o tópico, rol, qué
    hace, errores), la **secuencia** del caso principal y las **capas** (cómo viaja una petición).

## 4. Datos: cada almacén con su modelo, y su evolución

- **Un modelo global** (todas las tablas o colecciones) en la capa de datos y **un modelo propio por
  almacén** (recorte por áreas o modelo aparte): una base relacional, una de documentos, una caché, un
  data lake, la base del legado.
- Cada modelo dice su **forma normal** (`3FN`, `FNBC`, `1FN` en un almacén de documentos con motivo,
  `sin verificar` cuando no está documentado) con una nota que la justifica con tablas reales; una
  desnormalización deliberada (lectura, CQRS, analítica) se dice como tal.
- **Datos a lo largo del tiempo** (`modelo_fases`): cuando una migración cambia lo que vive en cada
  almacén, cada fase muestra su modelo: tablas que salen del legado, tablas nuevas, esquemas que se
  expanden y contraen, una proyección de lectura que aparece. Patrones de migración de datos que se
  nombran solo si ocurren:
  - **expand/contract** (agregar columna o tabla nueva, escribir en ambas, migrar lecturas, quitar la vieja);
  - **outbox** y **CDC** (captura de cambios) para publicar sin doble escritura;
  - **doble escritura con conciliación** (solo con un proceso que compare y corrija);
  - **backfill** (carga histórica) y **verificación de paridad**;
  - **capa anticorrupción** que traduce el modelo viejo al nuevo;
  - **base por servicio** (cada dato con un solo dueño) y **proyecciones de lectura** (CQRS).
- Nunca dos dueños de escritura de un mismo dato al final; si los hay en una fase intermedia, se dice y
  se marca como problema abierto.

## 5. Flujos

Uno por caso de uso importante (entrar, la acción principal de cada rol, la operación que más duele hoy),
con su camino normal y sus **alternativas (ámbar) y errores (rojo)** tomados de los errores reales de la
interfaz. Cada paso: qué hace el usuario, qué pasa en el sistema, endpoint o evento, y la pantalla en su
estado (cargando, con datos, vacío, error). Si hay un sistema actual, su flujo de hoy va en su capa para
comparar.

## 6. Seguridad, red y operación

- Controles **por capa** (no una sección aparte), cada uno con su referencia (`OWASP A01…A10`,
  defensa en profundidad, segmentación, no repudio…) y estado (`Diseñado` cuando no se implementa).
- **Vista física siempre**: **cada capa** lleva sus equipos y se voltea (⟲) a su red física. En sitio:
  routers, switches, AP, firewalls, servidores, terminales; en la nube: VPC y subredes, balanceadores,
  gateways (VPN, NAT, API), servicios gestionados; dispositivos y sitios remotos (sucursales, plantas) con
  su router o gateway. Además enlaces físicos con su medio, flujos de red con nombre (los de los casos de
  uso principales), VLSM y ACL. Si el caso no da direcciones ni cantidades, se usan supuestos **marcados
  como supuesto**: nunca se omite la vista. Una capa cuya red no controlas (un tercero, un SaaS) puede
  llevar `"sin_equipos": "<motivo>"`; omitir toda la vista exige `"sin_red_fisica": "<motivo>"` en el mapa
  y un motivo real (p. ej. una librería sin despliegue propio).
- **Contenedor u operación** de cada componente cuando aporta (imagen, puerto, healthcheck, escalado,
  función y su disparador, réplicas).

## 7. Evolución por fases: pensar cada parte a lo largo del tiempo

Las fases son el corazón del HTML. Antes de escribir el mapa se llena la **matriz parte × fase** en
`DISENO.md` (`—` no existe · `+` aparece · `~` cambia · `×` se retira · `·` sin cambios · `●` ya existe hoy). Es una herramienta de diseño: **no** va al HTML como tabla, se traduce en
`cambios`, `sub`, `migra`, `problemas` y `fases` de cada parte, que el detalle muestra como «Cómo cambia por fase»:

| Parte | Start | F1 | F2 | … | End |
|---|---|---|---|---|---|
| Fachada | — | + | ~ (enruta un % a precios) | … | · |

Reglas:
- Etiquetas `Start`, `F1`…`Fn`, `End`; títulos «Fase N: <meta>». **Nunca «Ola»**, nunca meses ni fechas
  que el caso no dé.
- Cada fase tiene **una meta** y cambia pocas partes. Primero lo que habilita (observabilidad, fachada,
  CI, datos de partida), después el piloto de menor riesgo y mayor dolor, al final lo más acoplado.
- El orden lo mandan las **dependencias**: una parte no sale antes que aquello de lo que depende (A
  depende de B si A lee datos que B escribe).
- Cada parte que cambia dice **qué cambia** (`sub` por fase, `fases: {"F2": "…"}`), cada migración se
  dibuja (`migra`), cada problema avanza (`problemas` con estado abierto, en curso, resuelto) y cada
  modelo de datos que cambia tiene su `modelo_fases`.
- Los acuerdos (SLA, OLA, contrato, SLR) dicen en qué fase aplican: `na` (aún no aplica), `med` (en
  medición: línea base) y `ok` (vigente). Nunca «cumple la meta»: nadie lo ha medido.
- Un caso sin legado también evoluciona: MVP → escala → regiones, o piloto en un sitio → todos los sitios.
- **Todo puede cambiar**, no solo aparecer o desaparecer: el punto de partida puede tener otras capas,
  otros componentes y otras fronteras que el final; una parte puede cambiar de nombre, de tipo, de capa,
  de tecnología, de controles de seguridad o de operación; una frontera puede crecer o achicarse; un enlace
  puede cambiar de protocolo. Todo eso va en `cambios` por fase (`fragmentos.md`), con su porqué en
  `fases`. La matriz de `DISENO.md` anota estos cambios en su celda («~ pasa a funciones», «~ la
  frontera del sistema incluye la app»).

## 8. Patrones

Solo los que el diseño tiene con sus roles (Strategy con sus estrategias, State con una clase por
estado, Circuit Breaker con sus tres estados, Outbox con su tabla y su publicador). Cada uno con un
diagrama mínimo (`cols` de cajas) y una frase de por qué. Si solo se parece, se usa su nombre real.

## 9. Cifras

Ninguna cifra que el caso no dé o que no se derive con una fórmula mostrada. Metas de acuerdos sí (son
compromisos de diseño), pero marcadas como meta. Sin KPI con valores por fase inventados.

# Formato del HTML «plano del sistema»

El HTML no es una colección de diagramas UML sueltos. Es una **explicación animada del
sistema**: quien lo abre debe entender qué hace el MVP, cómo viaja un dato de punta a punta y
por qué se tomó cada decisión, sin leer el código.

`construir_html.py` toma `contenido.json` (y opcionalmente `secciones/*.json`), valida todas
las referencias y genera una página autocontenida, sin dependencias salvo las fuentes de
Google, que tienen respaldo.

**Ejemplo completo de referencia:** `assets/plano/ejemplo-vitalnet.json` (un caso de hospitales). Es solo una muestra del formato y del nivel de detalle: el contenido de cada HTML sale del caso que se está resolviendo, sea del rubro que sea.
Ábrelo y copia su nivel de detalle.

## Estructura

```json
{"titulo": "VitalNet", "marca": "VitalNet", "estado": "diseño",
 "secciones": [{"id": "valor", "nav": "Solución", "orden": 0, "ceja": "…", "titulo": "…", "lead": "…", "bloques": [ … ]}],
 "trazabilidad": [{"curso": "…", "video": "NN - Tema", "concepto": "…", "aplicado_en": "ruta/archivo", "tipo": "código"}]}
```

- `estado`: `"diseño"` cuando sale del CONTRATO, antes de implementar; `"implementado"` al
  sincronizar con el código.
- **Secciones en paralelo:** cada agente escribe `secciones/<orden>-<id>.json` con **una**
  sección (`{"orden": 30, "id": "datos", …}`). El generador las junta, ordenadas por `orden`,
  con las de `contenido.json`.
- **Texto:** acepta `**negrita**`, `` `código` ``, listas con `- ` o `1. `, párrafos separados
  por una línea en blanco, `[[Implementado]]` (se vuelve una etiqueta de color) y
  `[texto](https://…)`.

**Navegación:** la página no lleva barra lateral ni índice (son pocas secciones) ni texto de ayuda bajo el mapa; el contenido usa todo el ancho. El mapa de arquitectura usa una cuadrícula holgada (`"ancho_celda": 300`, `"alto_celda": 150`, `"ancho_nodo": 212`, `"alto_nodo": 62`) para que haya espacio entre cajas y no se corten los nombres, y llena el ancho disponible (hasta 1,15× su tamaño natural).

## Secciones esperadas (ids)

| id | Qué debe dejar claro | Bloques mínimos |
|---|---|---|
| `caso` | **Primera si hay caso escrito** (`"orden": -10`, `"nav": "Enunciado"`, sin `titulo` de sección): el enunciado del caso, tal cual | Un solo bloque `enunciado`: `{"tipo": "enunciado", "titulo": "Enunciado", "texto": "<enunciado literal en un párrafo>"}`. Se ve igual que `valor` (título grande y párrafo con filete) |
| `problemas` | **Después de `caso`** (`"orden": -5`, `"titulo"` y `"nav"`: «Problemas»): lo que hoy impide cumplir el caso | `lead` de una línea y un bloque `puntos`: un ítem por problema, en lenguaje llano (título = el problema; `md` = qué pasa y qué provoca, 1–2 frases) sin `cifra`: el enunciado rara vez trae números y una cifra supuesta se lee como dato del caso. Sin etiquetas ni pills |
| `estrategias` | **Después de `problemas`** (`"orden": -3`, `"titulo"` y `"nav"`: «Estrategias»): cómo se ataca cada problema | `lead` de una línea y un bloque `puntos` con **un ítem por problema, en el mismo orden**: `ataca` = «Problema 0N · <problema>», `titulo` = la estrategia en palabras simples, `md` = qué se hace y por qué resuelve ese problema (2–3 frases, sin cifras supuestas) |
| `valor` | **Primera sección** (o justo después de `caso`, `problemas` y `estrategias`). La solución y su valor con pitch de ventas en un párrafo, **sin nombre de producto**: `"nav": "Solución"` | bloque `valor` con `"titulo": "Solución"` y sin `ceja` |
| `recorrido` | **Ya no es sección propia**: el usuario prefiere una sola arquitectura. El bloque `recorrido` sigue disponible, pero por defecto no se usa | — |
| `arquitectura` | **Una sola vista del sistema**: el mapa animado y nada más | Un único bloque `mapa` (`"id": "arq"`) con `"interaccion": "detalle"`: zonas de red (cada zona con `detalle`: una línea de resumen y una lista corta), y en **cada** nodo `detalle` (qué hace: una línea y una lista, en lenguaje simple), `porque` (por qué existe, una o dos frases), `archivos` y `curso`, enlaces etiquetados y `flujo` en los de datos. Al hacer clic en una capa (zona) o en un componente se muestra bajo el mapa su detalle («Qué hace» y «Por qué») y un esquema de lo que entra y sale; los archivos no se muestran. Sin barra de «flujo del usuario» encima del mapa: **los flujos van en la frontera Frontend** como `"flujos": [{"titulo","actor","pasos": [{"titulo","tipo": "ok|alt|error","desde": <índice del paso del que sale la rama>,"vuelve": <índice al que regresa>,"ruta": [ids de nodos conectados],"quien","usuario","sistema","endpoint","pantalla": {"nombre","url","estado": "cargando|datos|vacio|error","mensaje","elementos": [...]}}]}]`: uno por caso de uso (entrar, cada acción de cada rol), con su camino normal en fila y sus **alternativas (ámbar) y errores (rojo)** como ramas debajo del paso del que salen, tomadas de los códigos de error de los endpoints. Al hacer clic en un paso se ve su detalle (qué hace el usuario, qué pasa en el sistema, endpoint y un boceto de la pantalla en su estado) y su recorrido se anima **sobre el mapa** con el color de su tipo. El flujo de hoy (sistema actual) va como `flujos` de la capa del sistema actual. Reemplaza a la antigua sección «Cómo funciona». **Cada capa se voltea por separado** (botón ⟲ en su esquina) para mostrar sus equipos físicos dentro del mismo diagrama: zona con `"equipos": [{"id","tipo": "router|switch|switch3|firewall|servidor|bd|nas|ap|pc|iot|nube|internet","titulo","sub","d": "qué hace este equipo en este sistema, una frase","simulado"?}]` (al pasar el cursor por la etiqueta del tipo se ve qué es ese tipo de equipo, que la plantilla ya conoce, y su `d`) y `"subredes": [nombres del VLSM]`; el mapa lleva `"enlaces_fisicos": [{"de","a","medio","etiqueta"}]` (las conexiones lógicas de una capa volteada se atenúan y se dibujan las físicas entre capas volteadas) y `"vlsm": {base, subredes…}`: la cara física de una capa muestra su VLSM resaltado y la frontera muestra el VLSM completo. (`"reverso"` voltea la tarjeta entera; ya no se usa por defecto.) El modelo de datos va **dentro del mapa**: `"modelos": {"modelo": {<mismo formato que el bloque entidades, sin tipo>}}`, y la zona de datos lleva `"modelo": "modelo"` (el modelo global). **Cada nodo de base de datos lleva su propio modelo**, también la base del sistema actual y cualquier esquema aparte (p. ej. una CMDB): `"modelo": {"de": "modelo", "grupos": [ids de áreas], "tablas"?: [ids], "titulo": "Esquema X"}` recorta del global solo sus tablas y deja en el pie de cada tabla las relaciones hacia otros esquemas; una base que no está en el global (la del sistema actual) lleva su propio modelo en `modelos` con las tablas que da el caso o el CONTRATO, solo con sus claves y una `desc` de quién la escribe y quién la lee. Al hacer clic se muestra ahí el modelo en lienzo, titulado «Modelo de datos · <titulo del recorte o `titulo_corto` del modelo>». **La cabecera de cada modelo sale de sus propios datos**: número de tablas (con áreas, relaciones internas y hacia otros esquemas, e índices al pasar el cursor), su forma normal y solo las marcas de clave que de verdad aparecen. Cada modelo o recorte lleva su `forma_normal` (`"sin verificar"` cuando el esquema real no está documentado, como el del sistema actual; nunca se copia la del global) y `forma_normal_nota`: una frase de por qué está en esa forma, con tablas reales del modelo. Ya no hay sección `datos` aparte. El orden de intervención se explica en `estrategias` (sin sección aparte de olas); los casos de uso van en `frontend` |
| `datos` | **No es sección aparte**: el modelo vive en la capa Datos del mapa de arquitectura (ver `arquitectura`). `entidades` con **todas** las tablas (notas de constraints y FK con su acción), `tabla` de índices con la consulta que aceleran, `comparar` cascada vs protección. El bloque `entidades` va con `"lienzo": true` y `grupos` (`[{"id","titulo","color": "azul|morado|amarillo|verde|gris","fila","cols","tablas":[ids]}]`): pizarra con áreas por dominio, tablas que se arrastran libremente con sus relaciones y zoom. Abre mostrando el modelo **completo** (los nombres de tabla se agrandan al alejar para seguir legibles); se profundiza con +, pellizco/Ctrl+rueda o doble clic (sobre una tabla la deja al 100 %). Elige `cols` por área para que el conjunto quede apaisado (p. ej. un área grande en una sola fila). El bloque lleva `indices: [{"id","nombre","columnas","tipo","para","mejora"}]` (los de la tabla de índices) y cada campo indexado `"i": "<id del índice>"`: se marca con una **I** que, al pasar el cursor, muestra el nombre, el tipo y la consulta que acelera; `"forma_normal": "3FN"` se muestra junto al número de tablas |
| `backend` | **No es sección aparte**: es una frontera alrededor de los componentes del backend en el mapa | En `fronteras`: `{"titulo": "Backend", "nodos": [ids], "etiqueta": "centro", "detalle": "una línea", "capas": {diagrama animado}, "secuencia": {"actores": [...], "mensajes": [{"de","a","t","ret"?}]} (se anima mensaje por mensaje), "endpoints": [{"ruta": "POST /api/…","rol","hace","errores"}] (chips por recurso; el detalle va en el tooltip)}` |
| `frontend` | **No es sección aparte**: frontera alrededor de la SPA en el mapa | En `fronteras`: `{"titulo": "Frontend", "nodos": ["spa"], "detalle", "pantallas": {diagrama animado de navegación}, "casos": [{"actor","casos": [...]}] + "casos_rel": [{"de","a","t": "«include»|«extend»"}] (diagrama de casos de uso animado: actor por actor, se trazan sus líneas y se resaltan sus relaciones), "estados": {bloque estados con escenarios simulables}}`. Menos texto, más gráficos: cada diagrama pequeño (`cols`) tiene un punto animado que recorre sus flechas |
| `infraestructura` | **No es sección aparte**: vive en el mapa de arquitectura | Cada nodo que es un contenedor lleva `"contenedor": [["Imagen","…"],["Puerto","…"],["Healthcheck","…"],["Redes","…"]]`; la zona de datos y el nodo de la BD llevan `"continuidad": {"titulo","ficha","diagrama","tabla": DRP con RTO/RPO}`; el CI está en el nodo de GitHub Actions y las redes Docker en la frontera de la solución |
| `red` | **No es sección aparte**: la red física vive en el mapa de arquitectura (capas que se voltean a sus equipos) | En el mapa: `equipos` y `subredes` por zona, `enlaces_fisicos` (con `puerto_de`/`puerto_a`, se ven al pasar el cursor y en la cara física), `flujos_fisicos` (`[{"nombre","protocolo","descripcion","ruta":[ids]}]`, en la frontera; al hacer clic voltean las capas y animan el paquete), `vlsm`, `acl` y `redes_docker` (bloques `tabla`, en la frontera) |
| `iot` | **No es sección aparte**: lo simulado y los mocks se detallan en sus nodos del mapa de arquitectura | En cada nodo simulado o mock, `"simulacion": {"titulo": "Simulación|Mock", "ficha": [["clave","valor"]], "tabla"?: {"columnas","filas"}, "diagrama": {"titulo","cols","enlaces"?,"base"}, "fallas": [{"titulo","etiqueta","md","diagrama"}]}` (sale del `dispositivos.json` real); se muestra a todo el ancho bajo el detalle del componente |
| `itil` | **No es sección aparte**: los acuerdos y su evolución van en el mapa (línea de tiempo y componente de acuerdos en el repo) | En el mapa de arquitectura, `"evolucion": {"inicial","nota_kpis","etapas": [{"titulo","corto","nota","ocultar": [ids],"sub": {id: texto}}],"kpis": [{"titulo","valores": [uno por etapa]}],"acuerdos": [{"tipo": "SLA|OLA|Contrato|SLR","titulo","meta": "resumen en una línea","partes": "quién se compromete con quién (TI ↔ Dirección comercial, equipo interno, proveedor externo)","metas": [["qué se mide", "valor"], …],"respalda"?: "qué SLA sostiene (OLA, contrato) o a cuál da origen (SLR)","cubre": [ids, también del repo/CI],"estados": ["na|med|ok|dis" por etapa]}]}` (la tarjeta muestra tipo y estado, título, partes, la meta en filas, respalda y cubre; `ok` se lee «vigente»: aplica y se mide contra su meta, **nunca «cumple la meta»**, porque nadie lo ha medido): slider por fases fuera del mapa (sin título ni botón ▶: solo la pista con sus fases; la plantilla lo dibuja como un riel propio con la sensación de un control de three.js: posición continua con amortiguación en un ciclo de rAF, una parada por etapa con su etiqueta centrada debajo, título completo al pasar el cursor, arrastre que recorre las fases en vivo y se asienta en la parada al soltar, clic en el riel y teclado con flechas, Inicio y Fin; sin parpadeo cuando una fase con `cambios` redibuja el mapa) que muestra u oculta componentes y cambia subtítulos (p. ej. los módulos que le quedan al sistema actual); **sin indicadores con cifras** (`kpis`) salvo que el caso los dé: lo que cambia en cada fase ya se ve en el mapa; los acuerdos son **un solo componente en el repositorio** (nodo en la capa de GitHub, `ops/acuerdos.yml`, con `"nodo_acuerdos": "<id>"` en `evolucion`): al hacer clic traza líneas animadas hacia los servicios que cubren y muestra las tarjetas con su estado en la etapa elegida; al pasar el cursor por una tarjeta solo quedan las líneas de ese acuerdo. Las etapas se rotulan **por fase**, nunca «ola»: `corto` es `Start`, `F1`, `F2`, … `End` (etiqueta bajo cada punto del slider) y `titulo` es «Fase N: …»; el título y la nota de la etapa van **arriba** de la línea de tiempo; **sin meses ni fechas inventadas**; el caso solo fija el plazo total. La primera etapa («Hoy») muestra el **sistema actual con sus problemas**: zonas y nodos con `"solo_etapas": [0]` (pueden compartir celda con los nuevos), lo nuevo con `"desde_etapa": 1` (también fronteras) y `"problemas": [{"n","nodo","estado": "abierto|curso|resuelto","t"}]` con `"problemas_titulos"`: marcas ! / ✓ sobre el diagrama que cambian de rojo a verde con el tiempo. Además `"migra": [{"de","a","t"}]` por etapa (flecha naranja animada del legado al servicio nuevo) y `"legacy": true` en nodos o equipos (etiqueta LEGACY y borde punteado). La CMDB de ITIL va como nodo de la capa de datos: misma instancia PostgreSQL, esquema aparte (`itsm`: `cambios`, `elementos_config`, `relaciones_ci`), porque el cambio se registra en la misma transacción que la publicación. Las fuentes y sistemas externos (GitHub, Internet, respaldo externo, proveedores) van en su propia frontera (`"estilo": "ext"`, `"etiqueta": "abajo"`). Para separarla visualmente de la frontera de todo el sistema, sus capas y nodos pueden ir en filas fraccionarias (p. ej. `"fila": 4.25` y `"filas": 6.25`): deja ~40 px de aire entre ambas fronteras. |
| `seguridad` | **No es sección aparte**: los controles se reparten en las capas del mapa y en la frontera del sistema | En cada zona, `"seguridad": [{"t": "control", "ref": "OWASP A01…", "estado"?: "Diseñado", "d": "una frase"}]`. Al pasar el cursor por la etiqueta `ref` (o por el estado) se ve qué es la referencia y la vulnerabilidad que cubre; la plantilla ya las conoce para OWASP A01–A10 (también «OWASP A01 · A07») y para defensa en profundidad, segmentación, perímetro, integridad, no repudio, control interno, continuidad, red y ACL. Para otra referencia, o para precisar el riesgo, agrega `"vuln": "una frase"`. **Toda pill o etiqueta lleva descripción al pasar el cursor**: la plantilla trae un glosario (estados Implementado/Simulado/Mock/Diseñado/Fuera/Demo, SLA/OLA/SLR/Contrato, tipos de patrón, medios físicos, protocolos y puertos, permitir/denegar, red base y uso del VLSM, tipos de paso y estados de pantalla, estados de los acuerdos (vigente, en medición, aún no aplica), cardinalidades de las relaciones, SIMULADO y LEGACY); los acuerdos muestran meta, estado en la fase y qué cubren, y las áreas del modelo sus tablas. Para una etiqueta propia del caso, agrega al mapa `"glosario": {"texto de la pill": ["Título", "una frase"]}`; al terminar, comprueba que ninguna pill visible quede sin ficha. En el mapa, `"frontera": {"titulo", "zonas": [capas que son el sistema], "detalle", "seguridad", "notas": {capa: "subtítulo"}, "cruces": [{"desde","sub","hacia","lado": "izq|der","sale"?}]}`: contorno punteado clicable alrededor del sistema con un diagrama de contexto (actores externos, capas internas y un candado donde se cruza). Además `"fronteras": [...]` con más fronteras; con `"holgura": n` o `[arriba, derecha, abajo, izquierda]` se dibujan como rectángulo exterior (p. ej. «todo el sistema»); `"extras": ["flujos","vlsm","acl","redes_docker"]` elige qué tablas muestra cada frontera y `"cadena": false` quita las flechas entre capas en su diagrama de contexto |
| `patrones` | **No es sección aparte**: cada patrón va en el nodo del mapa de arquitectura que lo usa | En el nodo, `"patrones": [{"nombre","tipo","estado"?,"porque": "una frase","diagrama": {"cols": [["A"],["B"],["C","D"]],"enlaces"?: [["A","B","etiqueta"]],"base": "B"}}]`: al hacer clic en el componente se ve cada patrón con su diagrama y solo el porqué breve |
| `puertos` | **No va en el HTML: va en el `README.md`** (sección «Puertos y accesos», en Markdown) | Las mismas tablas de antes, como tablas Markdown: con columnas `Qué` · `Desde tu máquina` · `Puerto interno` · `Red` · `Para qué / quién`: una fila por servicio del compose (también los que no se publican: «solo interno») y una por ruta útil detrás de Nginx (app, `/api/`, `/health`, `/metrics`, `/api/stream`, `/sim/`), con la URL completa **como enlace** (`[`http://localhost:9100/sim/`](http://localhost:9100/sim/)`; lo que no se abre con GET, como un POST o una ruta interna, va sin enlace) y una columna **`Acceso`**: con qué se entra (usuario y clave de la demo, JWT, token de servicio, «público», «sin login (demo)»). Debajo, una `tabla` «Usuarios de la demo» con usuario, clave, rol y qué puede hacer, más el enlace al login. Las claves de la demo son todas `123456` y se escriben a la vista (también la de la base de datos). Los secretos de máquina (`JWT_SECRETO`, `SIM_TOKEN`) nunca van en el HTML: solo dónde están (`.env`); si algún otro valor no debe salir en la variante compartida, envuélvelo en `{{secreto:VALOR}}` (el HTML local lo muestra y `--artifact` lo oculta). Si el caso trae puertos propios (sistemas legados, firewall, VPN, MQTT), una segunda `tabla` «Puertos del caso» marcando lo simulado o diseñado. Cierra con una `nota` del comando para cambiar el puerto publicado. Con `--raiz`, cada puerto del `docker-compose.yml` debe aparecer aquí y la sección debe tener enlaces y accesos |
| `cobertura` | Requerimientos del caso y cursos | `cobertura` con los requerimientos; la trazabilidad de los 28 cursos se lee de `trazabilidad`. **Opcional**: si el usuario no la quiere en el HTML, la cobertura queda solo en el CONTRATO |

> Las secciones sin mapa (`caso`, `problemas`, `estrategias`, `valor`) se dibujan solas en **una columna centrada de 1000 px** y su texto ocupa todo ese ancho; la arquitectura usa el ancho completo.

## Bloques

### `valor` (primera sección)
```json
{"tipo": "valor", "titulo": "Solución", "texto": "Un párrafo de valor y pitch, sin el nombre del producto."}
```
`texto` es lo **primero** que se lee, bajo el nombre: el valor de la solución y
su **pitch de ventas**, en **un solo párrafo** (≈ 300–600 caracteres; se lee en 20 segundos).
Va en lenguaje de negocio, sin siglas ni nombres de tecnologías, y en este orden:
1. **Qué gana quién:** el problema del caso que desaparece, dicho como resultado.
2. **Cómo se nota:** un resultado medible o verificable que el MVP de verdad demuestra. No
   inventes cifras de mercado.
3. **Por qué esta solución:** el diferenciador. Por ejemplo, se monta sobre lo que ya
   existe, funciona sin conexión o deja evidencia auditable.
4. **Cómo empezar sin riesgo:** un piloto, crecimiento por etapas o lo que se puede probar
   hoy.

El generador avisa si falta, si tiene más de un párrafo, si pasa de 700 caracteres o si la
sección `valor` no es la primera.

### `portada`
Cuando hay sección `valor`, la portada no repite el título: muestra `pitch` (qué es),
`datos` y `hilo`.
```json
{"tipo": "portada", "ceja": "Caso: …", "titulo": "Nombre",
  "pitch": "Qué es, en una frase con **lo esencial**.",
 "datos": [{"k": "Sedes", "v": "4"}], "hilo": [{"t": "Monitor", "d": "Envía FC y SpO2 **(simulado)**."}]}
```

### `mapa` (arquitectura, capas, despliegue, red, pantallas, CI/CD)
`"interaccion": "detalle"`: en lugar de la cuadrícula de fichas bajo el mapa, un panel que muestra el detalle de la capa (zona: `titulo`, `sub`, `detalle`, `simulado` y sus componentes) o del componente en el que se hizo clic. Úsalo en el mapa de arquitectura.
Las posiciones son **explícitas** en una cuadrícula (`col`, `fila`, empezando en 0), así nada
se encima. Celda: 200 × 118 px (`ancho_celda` y `alto_celda` para cambiarla). Usa de 4 a 6
columnas.
```json
{"tipo": "mapa", "id": "arq", "titulo": "…", "descripcion": "…", "columnas": 6, "filas": 3,
 "zonas": [{"titulo": "DMZ · VLAN 10", "sub": "10.60.10.0/24", "col": [2, 2], "fila": [0, 1]}],
 "nodos": [{"id": "api", "titulo": "API FastAPI", "sub": "/api · JWT", "tipo": "servicio", "col": 3, "fila": 0,
            "simulado": false, "detalle": "Qué hace y por qué.", "archivos": ["backend/app/main.py"], "curso": "Curso · NN - Tema"}],
 "enlaces": [{"de": "nginx", "a": "api", "etiqueta": "proxy /api", "flujo": true, "paquetes": 2, "estilo": "async", "curva": 0}]}
```
- `tipo` de nodo: `servicio`, `bd`, `cliente`, `dispositivo`, `externo`, `cola`, `red`, o un equipo de red
  con ícono (ver «Topología física de red»).
- `flujo: true` anima paquetes de datos sobre el enlace; `estilo: "async"` lo dibuja punteado.
- Debajo del mapa salen automáticamente las fichas de todos los nodos.
- Como máximo **15 enlaces con etiqueta** por mapa (el generador avisa): con más, las
  etiquetas se cruzan. Divide en un mapa de contexto y otro de detalle, o deja sin etiqueta
  los enlaces secundarios.

### Topología física de red (un `mapa` con equipos, medios, puertos y flujos)
Es el diagrama que deja claro **por dónde pasa cada paquete**. Usa el mismo `mapa` con nodos de
equipo (dibujan su ícono) y enlaces con `medio`:
```json
{"tipo": "mapa", "id": "red-fisica", "titulo": "Topología física de la sede", "columnas": 5, "filas": 4,
 "zonas": [{"titulo": "Borde", "sub": "DMZ", "col": [0, 2], "fila": [0, 0]}],
 "nodos": [{"id": "core", "tipo": "switch3", "titulo": "Switch núcleo", "sub": "L3 · enruta VLAN", "col": 2, "fila": 1, "detalle": "…", "curso": "…"}],
 "enlaces": [{"de": "core", "a": "acc1", "medio": "troncal", "etiqueta": "VLAN 10,20", "puerto_de": "Te1/0/3", "puerto_a": "Te1/0/49"}],
 "flujos": [{"nombre": "Venta en caja", "ruta": ["pos", "acc1", "core", "srv", "bd"], "protocolo": "HTTPS", "descripcion": "…"}]}
```
- Equipos (`tipo`): `internet`, `router`, `firewall`, `switch3` (capa 3), `switch` (capa 2),
  `ap`, `balanceador`, `servidor`, `bd`, `nas`, `nube`, `pc`, `pos`, `iot`, `camara`,
  `impresora`, `telefono`, `usuario`.
- **Estilo Packet Tracer** (recomendado para la sede tipo): `"estilo": "packet-tracer"` dibuja cada
  equipo como ícono tipo Cisco (router y switches azules, firewall rojo, servidores, PC, AP,
  nube) sobre lienzo blanco, con el nombre debajo; en `sub` va el hostname y modelo o la IP
  (`R1 · ISR 4331`, `10.60.30.10`). Los cables toman el color de Packet Tracer (cobre negro, fibra
  naranja, serial rojo, consola celeste) y cada extremo lleva su luz verde de enlace activo.
- Medios (`medio`): `troncal` (802.1Q), `fibra`, `cobre`, `serial`, `consola`, `wan`, `vpn`, `inalambrico`. Un enlace
  con `medio` no lleva flecha (es un cable); la leyenda sale sola.
- `puerto_de` / `puerto_a`: interfaz en cada extremo (`Gi0/1`, `Te1/0/49`, `eth2`).
- `flujos`: cada uno es un botón; el paquete salta equipo por equipo por la `ruta` (pares
  consecutivos con enlace, en cualquier sentido) y se listan los saltos con puertos, VLAN y
  medio. Pon **al menos 3**: el hilo conductor, el acceso de un usuario y la salida a la nube,
  internet o el respaldo.
- Una sede tipo por diagrama (núcleo, acceso, borde y centro de datos). Si el caso tiene
  varias sedes o regiones, haz otro mapa de la WAN (sedes como `router` unidas por `wan`/`vpn`).

### `uml` (UML y otros diagramas, con Mermaid incluido en el HTML)
```json
{"tipo": "uml", "diagrama": "secuencia", "titulo": "Secuencia del hilo conductor",
 "descripcion": "Qué muestra y cómo leerlo.", "codigo": "sequenceDiagram\n  participant A as API\n  …"}
```
| `diagrama` | Mermaid | Para |
|---|---|---|
| `casos` | `flowchart LR`: actores `A((Cajero))`, casos `UC1([Registrar venta])` dentro de `subgraph S[Sistema]`, `-.->|include|` | Quién usa el sistema y para qué |
| `clases` | `classDiagram` con `<<interface>>`, `<|..` (implementa), `o--` (agrega), multiplicidad `"1" --> "*"` | Dominio y patrones (rotula la relación con el patrón: `: Strategy`) |
| `secuencia` | `sequenceDiagram` con `participant X as Nombre`, `->>`, `-->>`, `Note over` | Hilo conductor y autenticación |
| `estados` | `stateDiagram-v2` | Ciclo de vida de una entidad |
| `actividad` | `flowchart TD` con `([Inicio])`, decisiones `{¿Pregunta?}` y `-- Sí -->` | Procesos de negocio e ITIL |
| `componentes` | `flowchart LR` con `subgraph` por zona y `[(BD)]` | Contenedores C4 |
| `despliegue` | `flowchart TB` con `subgraph` anidados: host → red → contenedor con imagen y puerto | Infraestructura |
| `er` | `erDiagram` | Solo si no usas `entidades` |

**Legibilidad (obligatorio):**
- como máximo **12 nodos o participantes** por diagrama (si son más, divide);
- textos de nodo de 2 a 5 palabras (usa `<br/>` para una segunda línea);
- las decisiones `{…}` con **1 a 3 palabras**: un rombo con texto largo se vuelve enorme;
- `LR` para diagramas anchos y `TD`/`TB` para procesos;
- nada de emojis ni HTML aparte de `<br/>`;
- sin comillas tipográficas dentro de los nodos.

`construir_html.py` valida que el código empiece con un tipo Mermaid y avisa si falta alguno de
los diagramas obligatorios. `verificar_html.py` falla si un diagrama tiene error de sintaxis.
En la página, cada diagrama trae **Ampliar** (pantalla completa) y **Ver el código**.

### `recorrido` (paso a paso animado sobre un mapa)
```json
{"tipo": "recorrido", "mapa": "arq", "titulo": "…", "ms": 4500,
 "pasos": [{"de": "gw", "a": "api", "titulo": "Ingesta", "md": "Qué pasa y por qué.",
            "payload": {"id": "monitor-1", "valor": 131}, "payload_titulo": "Mensaje",
            "codigo": {"archivo": "backend/app/routers/lecturas.py", "texto": "…"}}]}
```
- Cada paso resalta el enlace `de → a`, mueve un paquete y muestra la explicación.
- Si no hay enlace entre esos nodos, usa `"nodo": "id"` para resaltar solo ese nodo.

### `entidades` (base de datos)
```json
{"tipo": "entidades", "columnas": 4,
 "tablas": [{"id": "paciente", "col": 1, "fila": 1, "desc": "…",
   "campos": [{"n": "id", "t": "serial", "k": "PK"}, {"n": "sede_id", "t": "int", "k": "FK", "ref": "sede.id", "nota": "ON DELETE RESTRICT"}]}],
 "relaciones": [{"de": "paciente", "a": "sede", "card": "N:1", "etiqueta": "atendido en"}]}
```
Ubica las tablas eje (las más referenciadas) en el centro para que se crucen menos líneas.

### `estados` (máquina de estados simulable)
```json
{"tipo": "estados", "columnas": 4, "filas": 2, "inicial": "abierto",
 "reloj": {"etiqueta": "SLA P1", "limite": 120},
 "estados": [{"id": "abierto", "titulo": "Abierto", "col": 0, "fila": 0, "desc": "…", "final": false}],
 "transiciones": [{"de": "abierto", "a": "en_progreso", "etiqueta": "reconoce"}],
 "escenarios": [{"titulo": "P1 a tiempo", "pasos": [{"estado": "abierto", "nota": "…"}, {"estado": "en_progreso", "min": 9}]}]}
```
`min` suma minutos al reloj; si se pasa del `limite`, la barra se pone roja.

### `vlsm` (tabla de direcciones calculada)
```json
{"tipo": "vlsm", "titulo": "…", "base": "10.80.0.0/16", "gateway": "primera",
 "subredes": [{"nombre": "Madrid · clínica", "zona": "Madrid", "hosts": 900, "vlan": 110}]}
```
- Ordena de mayor a menor número de hosts y calcula prefijo, máscara, red, primer y último
  host, broadcast, gateway y direcciones sin usar.
- Muestra una barra a escala y el paso a paso del cálculo.
- El generador lo verifica con Python y falla si algo no cabe.
- El plan reparte **el espacio de direcciones que el caso realmente asigna**: en un caso
  multisede, una subred de usuarios y una de IoT por sede, con hosts distintos según su
  tamaño; en un caso de nube, la VPC por zona de disponibilidad y por capa. Bloques iguales
  para todos no son VLSM.
- Lo que vive en otro espacio (las redes del compose, la red de un centro de datos, los
  `/30` de túneles en `169.254.0.0/16`) va en su propio bloque `vlsm` o se cita en el mapa;
  nunca se mete en una base que contradiga las direcciones del mapa de la misma sección.

### Otros bloques
- `tarjetas`: `{"items": [{"titulo", "etiqueta", "estado", "md", "campos": [["Problema", "…"]], "donde", "curso"}], "min": 240}`
- `tabla`: `{"titulo", "descripcion", "columnas": [], "filas": [[]], "nota"}`. Las celdas aceptan markdown y `[[etiqueta]]`.
- `metricas`: `{"items": [{"titulo", "valor", "unidad", "objetivo", "mejor": "mayor|menor", "max", "nota"}]}`
- `codigo`: `{"archivo", "texto", "nota"}`
- `comparar`: `{"a": {"titulo", "md"}, "b": {"titulo", "md"}}`
- `nota`: `{"clase": "atencion|curso", "titulo", "md"}`
- `texto`: `{"titulo", "md"}`
- `puntos`: `{"titulo", "items": [{"ataca": "Problema 01 · …", "titulo", "md", "cifra": "40 min", "cifra_nota": "de despacho detenido por cambio"}]}` (`ataca` es opcional: una línea pequeña arriba del título). Lista numerada; `cifra` es opcional (a la derecha) y solo se usa con un número que sale del caso; si ningún ítem la trae, la lista ocupa todo el ancho
- `cobertura`: `{"requerimientos": [{"r": "R1", "texto", "categoria": "Implementado + Mock", "donde", "curso"}]}`.
  Las categorías válidas son Implementado, Simulado, Mock, Diseñado y Fuera.
- `html`: `{"html": "…"}`. Es la salida de emergencia para algo que ningún bloque cubre.

## Reglas de calidad

1. **Explica, no enumeres.** Cada mapa tiene `descripcion`, cada nodo tiene `detalle` (qué
   hace y por qué) y cada paso del recorrido dice qué pasa y qué pasaría si fallara.
2. **Datos concretos:** puertos, rutas, IP, nombres de tablas, umbrales y tiempos de SLA. Nada
   de «la base de datos guarda los datos».
3. **Lo simulado se marca:** `simulado: true` en los nodos y «(simulado)» en el texto.
4. **Trazabilidad:** `curso` en los nodos y las tarjetas, más `trazabilidad` con varias filas
   por curso cuando aplica (una por concepto usado). `curso` y `video` se copian de
   `references/cursos/INDICE.md`.
5. **Fuentes reales:** `archivos`, `donde` y `codigo.archivo` apuntan a rutas del MVP. Al
   sincronizar, `--raiz OUT` avisa de las que no existen.
6. **Términos exactos.** SLA es con el cliente, OLA solo entre áreas internas y con un
   tercero es un **contrato de soporte**; cada OLA o contrato es más estricto que el SLA que
   respalda (un respaldo que sostiene un RPO de 15 min no puede ser diario). Disponibilidad
   es tiempo en servicio / tiempo de la ventana, no tasa de éxito de peticiones. Cualquier
   patrón con nombre (GoF, de resiliencia o de integración: State, Circuit Breaker, Bulkhead,
   Saga) se nombra solo si el código tiene sus roles y estados (State = una clase por estado;
   Circuit Breaker = cerrado/abierto/semiabierto que corta llamadas); si no, su nombre real
   (tabla de transiciones, compuerta de canary, cadena de hashes, proxy inverso).
7. **El recorrido muestra lo que de verdad viaja:** al sincronizar, cada `payload` se copia de
   una captura etiquetada en `OUT/docs/evidencia.txt` (`### POST /api/...` y debajo la
   respuesta). Las llamadas internas a un mock no se ven en un `curl` a la API: captúralas con
   `curl -s -X POST <base>/sim/mock/<id> -d '<el body que manda el backend>'`. Con
   `--evidencia OUT/docs/evidencia.txt`, el generador avisa de los valores que no aparecen en
   la evidencia; un payload recortado o ilustrativo lleva «simplificado» en `payload_titulo`.
8. Corre `verificar_html.py` y deja **0 bloques con error**, 0 textos encimados y 0 avisos de
   `construir_html.py`. Si una zona tiene `sub` largo, el generador lo baja a una segunda línea.

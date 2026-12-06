# Fragmentos del mapa: quién escribe qué

El mapa de arquitectura es un solo bloque `mapa`, pero lo escriben varios agentes a la vez, cada uno en su
fragmento de `OUT/docs/arquitectura/mapa/`. `SK/scripts/unir_mapa.py` los une por clave y valida. El
formato completo de cada campo está en `MV/references/formato-contenido.md` (filas `arquitectura`,
`itil` y `seguridad` de la tabla, más los bloques `mapa`, `entidades` y `vlsm`); el ejemplo armado en
fragmentos está en `SK/assets/ejemplo/mapa/` (imita su nivel de detalle, **no** su arquitectura).

## Reglas de unión

- Los elementos se identifican por clave: `nodos` por `id`; `zonas`, `fronteras` y `acuerdos` por
  `titulo`; `etapas` por `corto`; `enlaces` por `de`+`a`; `tablas` y `grupos` por `id`; `seguridad` por
  `t`; `patrones` por `nombre`; `flujos` por `titulo`.
- Un fragmento **completa** un elemento que ya existe con solo su clave y los campos nuevos:
  `{"nodos": [{"id": "pagos", "modelo": "pagos"}]}`. Uno con clave nueva se agrega.
- `"_borrar": true` quita un elemento. Un valor simple distinto gana el último (se avisa como conflicto:
  si aparece, alguien pisó un campo que no era suyo).
- **Nadie inventa ids:** todos salen de la tabla de ids de `OUT/DISENO.md`. Si falta uno, se reporta.

## Qué tomar y qué ignorar de `formato-contenido.md`

Ese archivo es de `mvp-videos`, que además implementa. Aquí **no** aplican: `archivos` reales, la
sección «puertos», «sale del CONTRATO», `redes_docker` obligatorio, la trazabilidad de los 28 cursos (con
`perfil: "arquitectura"` solo se citan los usados). La **red física sí es obligatoria** (ver abajo). `contenedor` es una lista
libre `[[clave, valor]]` de cómo se opera la parte (Runtime, Disparador, Escalado, Región, Imagen…), no
solo Docker. En los flujos, `pantalla` y `endpoint` son opcionales: un paso sin pantalla (un modelo que
decide, un evento) lleva su evento o tópico en `endpoint` y nada en `pantalla`.

## Reglas para que todo encaje

- **Crea cada parte en la base**, aunque nazca después: con `desde_etapa` (o `solo_etapas`) y su `id` real.
  Así los demás agentes la completan por `id` desde su fragmento. Usa `cambios` por fase solo para
  **modificar** algo que ya existe (nombre, tipo, lugar, detalle, alcance) o para quitarlo (`null`). Si una
  capa o parte nace **solo** dentro de `cambios`, sus campos de seguridad, flujos o datos también deben ir
  dentro de esa etapa (`evolucion.etapas[F2].cambios.zonas[...]`): evítalo salvo que sea necesario.
- La **frontera principal** es `frontera` (en singular, la que dibuja el contexto del sistema); se completa
  desde un fragmento con `{"frontera": {"seguridad": […]}}`. Las demás van en `fronteras` y cada una debe
  tener `zonas` o `nodos`.
- El `sub` de una etapa rige **desde esa etapa** hasta que otra lo cambie.
- Un flujo también tiene fase: `desde_etapa` o `solo_etapas` en el flujo lo muestra solo en esas fases
  (p. ej. el flujo de hoy solo en Start). Un flujo cuya ruta usa una parte que se retira debe tener fase.
- Los fragmentos nombran capas y fronteras por su **título original** (o su `id`), aunque `cambios` las
  renombre en una fase: la unión ocurre antes de aplicar los cambios. Con el título nuevo se crea una capa
  fantasma (sin `col` ni `fila`) y `unir_mapa.py` lo marca como error.
- `cambios` no es solo de la Base: cada agente puede agregar los cambios por fase de **sus** campos con
  `{"evolucion": {"etapas": [{"corto": "F4", "cambios": {"zonas": {"Datos": {"seguridad": […]}}}}]}}`
  (se une por `corto`); Seguridad escribe los cambios de controles, Datos los de modelos, etc.
- Forma normal de un modelo o recorte: `1FN`, `2FN`, `3FN`, `FNBC`, `desnormalizado`, `estrella`,
  `no cumple 1FN`, `crudo` o `sin verificar`, siempre con `forma_normal_nota`. Un recorte **no** hereda la
  del modelo global: pon la suya. `"campos": {"tabla": ["col1", "col2"]}` en un recorte deja solo esas
  columnas (expand/contract a nivel de columna, con `modelo_fases`).
- Los **4 estados de pantalla** (`estados` del Frontend) van en abanico: `columnas: 3`, `filas: 3`,
  Cargando en `(0, 1)` y Con datos, Vacío y Error en `(2, 0)`, `(2, 1)` y `(2, 2)`, con una transición de ida y
  una de vuelta por estado y `escenarios` para simular. En zigzag las flechas se cruzan.
- Dos cosas se llaman parecido: `fases` en una parte (texto por fase: por qué cambia) y `evolucion.fases`
  (bandas opcionales sobre la línea de tiempo, casi nunca necesarias). La matriz parte × fase vive solo en
  `DISENO.md`: el HTML **no** lleva tabla de fases (es redundante con «Cómo cambia por fase» del detalle).
- Las flechas se **rutean solas**: si la curva directa atraviesa una caja ajena, el motor prueba otros lados
  y curvaturas sin salirse del dibujo. Si en un mapa denso aún cruza algo (`revisar_html.mjs` lo marca por
  fase), mueve una caja o dale al enlace `"via": [[col, fila], …]`: puntos de paso en coordenadas de la
  cuadrícula (`[1.5, 0.5]` es el hueco entre las columnas 1 y 2, entre las filas 0 y 1).
- Una frontera por `nodos` se dibuja como el rectángulo que encierra a sus miembros: los no miembros no
  deben caer dentro (`unir_mapa.py` avisa). Si no se puede, usa una frontera por `zonas`.
- `legacy: true` marca lo que **se reemplaza** (LEGACY); `existente: true`, lo que ya existe y **se queda**
  (EXISTENTE), como máquinas, PLC o un ERP que no se toca.
- Tipos de patrón con ficha: `arquitectura`, `dominio`, `integración`, `migración`, `entrega continua`,
  `resiliencia`, `datos`, `mensajería`, `seguridad`, `concurrencia`, `presentación`, `despliegue`,
  `GoF creacional|estructural|comportamiento`. Otro tipo necesita su entrada en `glosario`.
- Referencias de seguridad con ficha: OWASP A01–A10, IEC 62443, ISA-95/Purdue, Sparkplug, PCI DSS,
  GDPR, privacidad, consentimiento, ISO 27001, NIST, zero trust y los principios (defensa en profundidad,
  segmentación…). Otra referencia: `vuln` en el control o una entrada en `glosario`.
- Cifras de red (hosts del VLSM, puertos) que el caso no da: se marcan como supuesto en `descripcion`.
- `nodo_acuerdos` es el componente donde viven los acuerdos (un repositorio, un catálogo de servicios, una
  wiki de operación): el que corresponda al diseño.
- `ocultar_fronteras: [títulos]` en una etapa oculta fronteras; en el diagrama de contexto de una frontera,
  `cadena: false` evita dibujar flechas entre capas que no forman una cadena.

## Fragmentos y dueños

| Archivo | Agente | Contenido |
|---|---|---|
| `00-base.json` | Base | `_seccion` (orden 20, id `arquitectura`, nav y título), `_bloques_despues` (vacío: sin tabla de fases), `tipo: "mapa"`, `id: "arq"`, `titulo`, `interaccion: "detalle"`, `columnas`, `filas` (pueden ser fraccionarias), `ancho_celda`, `alto_celda`, `ancho_nodo`, `alto_nodo`; **zonas** (`titulo`, `col: [c0, c1]`, `fila: [f0, f1]`, `sub`, `detalle`, `simulado`, `desde_etapa`, `solo_etapas`, `fases`); **nodos** (`id`, `tipo`, `titulo`, `sub`, `col`, `fila`, `detalle`, `porque`, `legacy`, `simulado`, `categoria`, `desde_etapa`, `solo_etapas`, `fases`, `curso`, `archivos` previstos); **enlaces** (`de`, `a`, `etiqueta`, `estilo`, `curva`, `via`, `flujo`, `paquetes`); **fronteras** (`titulo`, `zonas` o `nodos`, `holgura`, `pad`, `etiqueta`, `estilo`, `detalle`, `desde_etapa`, `cadena`, `notas`); **evolucion** (`inicial`, `nota_kpis`, `problemas_titulos`, `etapas`: `titulo`, `corto`, `nota`, `ocultar`, `ocultar_zonas`, `ocultar_fronteras`, `sub`, `migra`, `problemas`, **`cambios`**) |
| `10-datos.json` | Datos | `modelos` (global + uno por almacén que no sea recorte; con `titulo`, `titulo_corto`, `columnas`, `lienzo: true`, `tablas` con `campos` `{n, t, k, ref, i, nota}`, `relaciones` `{de, a, card, etiqueta}`, `grupos` `{id, titulo, color, fila, cols, tablas}`, `forma_normal`, `forma_normal_nota`, `indices`); en zonas y nodos: `modelo` (id o recorte `{"de", "grupos", "tablas", "titulo", "forma_normal", "forma_normal_nota"}`) y `modelo_fases` (`{"F3": <modelo o recorte>}`) |
| `20-flujos.json` | Flujos | **Frontera «Frontend»** (obligatoria): `flujos`, `pantallas`, `casos`, `casos_rel` y `estados` (los 4 estados de pantalla, con escenarios); **frontera «Backend»** (obligatoria): `endpoints`, `secuencia` y `capas`. Los flujos de los usuarios van en Frontend, no sueltos en las capas; solo el flujo de hoy puede ir en la capa del sistema actual. Formato de `flujos` (`titulo`, `actor`, `pasos`: `titulo`, `tipo: ok|alt|error`, `desde`, `vuelve`, `ruta` de ids **conectados por enlaces**, `quien`, `usuario`, `sistema`, `endpoint`, `pantalla: {nombre, url, estado, mensaje, elementos}`), y si aplica `pantallas`, `estados`, `endpoints`, `secuencia`, `capas`; el flujo de hoy en la capa del sistema actual |
| `30-seguridad-red.json` | Seguridad y red | En zonas: `seguridad` (`t`, `ref`, `estado`, `d`, `vuln` opcional), `equipos` (`id`, `tipo`, `titulo`, `sub`, `d`, `simulado`), `subredes`, `continuidad`; en fronteras: `seguridad`, `extras`, `cruces`; en nodos: `contenedor` (`[[clave, valor]]`: imagen o runtime, puerto, healthcheck, escalado, disparador), `continuidad`, `simulacion`; en la raíz: `vlsm`, `acl`, `redes_docker` (o la tabla de red que corresponda), `enlaces_fisicos`, `flujos_fisicos`. **Equipos en todas las capas** (en sitio o en la nube) para que cada una se voltee, enlaces físicos entre ellas, flujos de red de los casos de uso principales, VLSM y ACL; supuestos marcados como supuesto; la frontera principal lleva `"extras": ["flujos", "vlsm", "acl"]` |
| `40-patrones-acuerdos.json` | Patrones y acuerdos | En nodos: `patrones` (`nombre`, `tipo`, `estado`, `diagrama: {cols, enlaces?, base}`, `porque`); en `evolucion`: `acuerdos` (`tipo`, `titulo`, `meta`, `partes`, `metas`, `respalda`, `cubre`, `estados` uno por etapa) y `nodo_acuerdos`; en la raíz: `glosario` (`{"texto de la pill": ["Título", "una frase"]}`) |

Un agente puede agregar más fragmentos propios (`50-…json`) si el caso lo pide (p. ej. `vistas` extra en
nodos, una extensión). Las secciones de texto (`secciones/-10-caso.json`, `-5-problemas.json`,
`-3-estrategias.json`, `00-valor.json`) las escribe el agente Base. `00-valor.json` lleva la idea en una o dos frases (`texto`) y `partes` (4–7, `{titulo, md, resuelve: [n° de problema]}`); ver «Solución clara» en `principios-html.md`.

## Todo puede cambiar con el tiempo: `cambios` por fase

Cada etapa puede traer `cambios`, que se **acumulan desde Start hasta la fase elegida**. El mapa de cada fase
se dibuja con su propia especificación, así que el punto de partida puede ser totalmente distinto del
final (otras capas, otros componentes, otras fronteras):

```json
{"corto": "F1", "titulo": "Fase 1: separar canales", "cambios": {
  "mapa":      {"columnas": 5},
  "zonas":     {"Servidor único": {"titulo": "Legado", "col": [0, 0]}, "Nube": {"col": [2, 3], "fila": [0, 2], "detalle": "…"}},
  "nodos":     {"web": {"titulo": "App móvil", "tipo": "cliente", "col": 1, "legacy": false, "detalle": "…", "porque": "…"},
                "api": {"tipo": "servicio", "titulo": "API de pedidos", "col": 2, "fila": 0, "detalle": "…"},
                "app": null},
  "enlaces":   {"web>app": null, "web>api": {"etiqueta": "HTTPS"}},
  "fronteras": {"Sistema": {"nodos": ["web", "api", "db"]}, "Nube": {"nodos": ["api"]}},
  "modelos":   {"pedidos": {"tablas": […]}}
}}
```

- La clave de un componente es su `id`; la de una capa o frontera, su `id` o su **título original** (sigue
  sirviendo después de renombrarla). Una clave nueva **agrega** la parte desde esa fase; `null` la
  **quita** (y sus enlaces se van con ella); un objeto se mezcla campo por campo; una lista se reemplaza.
- Puede cambiar cualquier campo: título, tipo, capa y lugar (`col`, `fila`), `detalle`, `porque`,
  `contenedor`, `seguridad`, `patrones`, `modelo`, `flujos`, `equipos`, lo que abarca una frontera
  (`nodos`, `zonas`, `holgura`), las etiquetas de los enlaces, la cuadrícula (`mapa`) y las tablas de red.
- «Cómo cambia por fase» (en el detalle de cada parte) describe solo lo que cambió
  («ahora se llama…», «cambia de lugar», «cambia lo que abarca», «cambian sus controles»…); un texto
  propio en `fases: {"F1": "…"}` va primero y explica **por qué** cambia.
- Úsalo para lo estructural; para mostrar u ocultar algo basta `ocultar`, `desde_etapa` o
  `solo_etapas`, y para un subtítulo, `sub`. Ejemplo pequeño: `SK/assets/ejemplo-cambios/`.
- `unir_mapa.py` valida **cada fase** con sus cambios aplicados (celdas, ids, fronteras, rutas, modelos).

## Comprobar un fragmento

```bash
python3 -I SK/scripts/unir_mapa.py OUT/docs/arquitectura     # une y valida todo lo que hay
python3 -I MV/scripts/construir_html.py OUT/docs/arquitectura /tmp/prueba-<agente>.html
```

`unir_mapa.py` falla con ids inexistentes, celdas ocupadas por dos nodos a la vez, fases inexistentes en
`fases` o `modelo_fases`, recortes de áreas que no existen y acuerdos con un número de estados distinto al
de etapas; avisa cuando una ruta de flujo salta entre nodos sin enlace.

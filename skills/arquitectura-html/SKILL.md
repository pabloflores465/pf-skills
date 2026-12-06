---
name: arquitectura-html
description: A partir de un problema (texto o caso .docx/.pdf/.md) diseña una arquitectura propia —de cualquier estilo: monolito modular, microservicios, eventos, serverless, edge/IoT, plataforma de datos, móvil, Strangler Fig sobre un legado…— y entrega SOLO el HTML interactivo (sin implementar ni crear demo). Usa el motor de HTML y el conocimiento embebido de mvp-videos (28 cursos). El HTML trae un mapa animado por capas con detalle de cada componente, una línea de tiempo por fases que muestra cómo evoluciona cada parte (aparece, cambia, se retira, sus migraciones), modelos de datos por almacén que cambian por fase con su forma normal, flujos con pantallas, seguridad OWASP por capa, red física si aplica, patrones, acuerdos SLA/OLA y descripción en cada pill. Genera variantes de arquitectura y revisa el resultado con subagentes. Todo es extensible: plantilla propia, vistas y extensiones (three.js, Svelte compilado, D3).
disable-model-invocation: true
argument-hint: "[problema | ruta al caso .docx/.pdf/.md] [--salida arquitectura/<slug>] [--variantes 3] [--repo <nombre>]"
---

# Arquitectura en HTML (solo el HTML)

Argumentos recibidos: `$ARGUMENTS`

Entrega **un HTML** que explica una arquitectura diseñada para el problema y cómo evoluciona en el tiempo.
**No** escribe código de la solución, ni demo, ni simulador, ni docker-compose. Lo que se reutiliza de
`mvp-videos` son los **principios y el motor del HTML** y el conocimiento de los cursos; la arquitectura
es nueva en cada caso.

## Rutas

- `SK` = `${CLAUDE_SKILL_DIR}` (si aparece sin sustituir: la carpeta de este `SKILL.md`).
- `MV` = la skill `mvp-videos`: `SK/../mvp-videos`, o `~/.claude/skills/mvp-videos`. Si no existe, detente y
  pide instalarla: su plantilla y sus scripts son el motor del HTML.
- `OUT` = `--salida` o `arquitectura/<slug>` en el directorio actual, con ruta absoluta. El HTML vive en
  `OUT/docs/arquitectura/` (contenido, secciones y fragmentos) y sale a `OUT/docs/arquitectura.html`.
- `N_VAR` = `--variantes` (3; con 1 no se generan variantes).

Pasa siempre rutas absolutas a los subagentes.

## Material

| Archivo | Qué es | Quién lo lee |
|---|---|---|
| `SK/references/metodo.md` | Del problema a la arquitectura: atributos, catálogo de estilos, capas, datos y su evolución, flujos, seguridad, **fases** y patrones | Tú y todos los agentes |
| `SK/references/principios-html.md` | Los principios del HTML que se reutilizan en cualquier arquitectura (lista de chequeo del revisor) | Todos |
| `SK/references/fragmentos.md` | Qué fragmento del mapa escribe cada agente, sus campos y cómo se unen | Agentes de fragmentos |
| `SK/references/extensiones.md` | Vistas extra, extensiones (three.js, Svelte, D3) y plantilla propia | Quien necesite algo que la plantilla no trae |
| `SK/assets/ejemplo/` | Un caso completo en fragmentos (modernización de una distribuidora): imita su **nivel de detalle**, nunca su arquitectura, nombres ni dominio | Agentes de fragmentos |
| `SK/assets/ejemplo-cambios/` | Caso mínimo donde todo cambia por fase (`cambios`): capas, componentes, enlaces y fronteras | Agente Base |
| `SK/assets/ext/vista3d.js` | Extensión de ejemplo con three.js | Si el caso pide una vista espacial |
| `MV/references/formato-contenido.md` | Formato de cada bloque y campo de la plantilla | Agentes de fragmentos |
| `MV/references/reglas-mvp.md`, `MV/references/mapa-cursos.md`, `MV/references/resumenes/`, `MV/references/cursos/INDICE.md` | Conocimiento de los 28 cursos (citar `[Curso NN]`) | Tú y los agentes, según su área |
| `MV/references/casos/guia-casos.md` | Cómo recortar un caso escrito | Tú, si hay caso |
| `SK/scripts/unir_mapa.py` | Une los fragmentos y valida ids, celdas, rutas, fases y modelos | Todos |
| `MV/scripts/construir_html.py`, `MV/scripts/verificar_html.py` | Arman el HTML y comprueban que dibuje sin errores ni textos encimados | Todos |
| `SK/scripts/revisar_html.mjs` | Recorre el HTML como una persona (capas, componentes, fases, flujos, volteos) y reporta errores de JS, pills sin descripción y desbordes en celular | Tú y el revisor |

**Sin subagentes** (si la herramienta no está disponible o el usuario lo pide): haz los mismos pasos en
orden, tú solo — variantes breves en un archivo, `DISENO.md`, los cinco fragmentos uno tras otro y la
revisión con `revisar_html.mjs` y tus propias capturas.

## Fase 0 — Arranque (≤ 2 min)

En un solo mensaje: `mkdir -p OUT/docs/arquitectura/{secciones,mapa}`; lee `SK/references/metodo.md` y
`SK/references/principios-html.md`; si el argumento es una ruta, `python3 -I MV/scripts/leer_caso.py
"<ruta>" > OUT/CASO.md`; si es texto, guárdalo en `OUT/CASO.md`. Sin problema, pregunta una vez con
AskUserQuestion.

## Fase 1 — Variantes de arquitectura con subagentes (≤ 6 min)

Lanza **`N_VAR` subagentes a la vez** (un mensaje, en segundo plano), cada uno con un estilo distinto
del catálogo de `metodo.md` §2 que de verdad pueda resolver el caso (no tres versiones del mismo). Encargo:

> Lee `<OUT>/CASO.md`, `<SK>/references/metodo.md` y `<MV>/references/reglas-mvp.md`. Propón una
> arquitectura de estilo **<estilo>** para este caso en `<OUT>/variantes/<k>-<estilo>.md`: problemas que
> resuelve y cómo; capas y componentes (id, tipo, por qué); almacenes de datos con dueño y forma normal;
> fases Start → F1…Fn → End con la meta de cada una y la matriz parte × fase (`metodo.md` §7); riesgos;
> qué atributo de calidad gana y cuál sacrifica. Cita `[Curso NN]`. Sé concreto y breve (≤ 2 páginas).
> No escribas JSON ni HTML. Tienes 5 minutos.

Al volver, compara las variantes en una tabla con los atributos de calidad del caso y elige una (o una
combinación). Si dos quedan muy parejas y la elección cambia mucho el resultado, pregunta al usuario
con AskUserQuestion mostrando la tabla; si no, decide y sigue. Las descartadas van a «Estrategias»
con una línea de por qué no.

## Fase 2 — `OUT/DISENO.md`, la única fuente de verdad (tú, ≤ 5 min)

1. Problemas numerados (3–6) y restricciones del caso.
2. Decisión: estilo elegido, por qué, y por qué no las variantes descartadas.
3. **Tabla de ids:** capas (`titulo`, `col`, `fila`) y componentes (`id`, `tipo`, `titulo`, capa, `col`,
   `fila`), sin dos componentes en la misma celda en una misma fase; enlaces (`de → a`, etiqueta).
   Cuadrícula a la medida (columnas y filas que el diseño necesite; filas fraccionarias para separar).
4. **Fases** (`Start`, `F1`…, `End`): meta de cada una y la matriz parte × fase completa (componentes,
   capas **y fronteras**), con qué cambia en cada celda que no sea «igual»: aparece, se retira, cambia de
   nombre, tipo, capa, tecnología, controles, operación o alcance. El punto de partida puede ser muy
   distinto del final: lo que cambia de estructura va en `cambios` por fase (`fragmentos.md`). Problemas:
   en qué fase se abren, avanzan y se resuelven.
5. Datos: almacenes, dueño de cada dato, modelo global y por almacén, forma normal y **cómo cambian por
   fase** (`modelo_fases`) con el patrón de migración que se use (`metodo.md` §4).
6. Flujos (casos de uso por actor), seguridad por capa, **red física de cada capa** (equipos en sitio o en la
   nube, enlaces, flujos de red, VLSM y ACL, con supuestos marcados), patrones con roles reales,
   acuerdos con partes, metas y estado por fase.

## Fase 3 — Fragmentos en paralelo (≤ 8 min)

Lanza **a la vez** cinco subagentes (un mensaje, en segundo plano); cada uno escribe solo su fragmento de
`OUT/docs/arquitectura/mapa/` según `SK/references/fragmentos.md`:

| Agente | Escribe |
|---|---|
| Base | `mapa/00-base.json` (capas, componentes, enlaces, fronteras —siempre **Frontend** y **Backend**, con sus `nodos` o `zonas`—, evolución con etapas, `fases` por parte) y las secciones de texto `secciones/-10-caso.json`, `-5-problemas.json`, `-3-estrategias.json`, `00-valor.json`; además `contenido.json` con `{titulo, marca, estado: "diseño", perfil: "arquitectura", secciones: [], trazabilidad: [filas de los cursos usados]}` (`perfil` apaga los avisos propios de un MVP: red física obligatoria y los 28 cursos) |
| Datos | `mapa/10-datos.json` |
| Flujos | `mapa/20-flujos.json` |
| Seguridad y red | `mapa/30-seguridad-red.json` |
| Patrones y acuerdos | `mapa/40-patrones-acuerdos.json` (y extensiones o `vistas` si el diseño las pide, ver `extensiones.md`) |

Encargo común:

> Lee `<OUT>/DISENO.md` (fuente de verdad: usa **solo** sus ids), `<SK>/references/fragmentos.md`,
> `<SK>/references/principios-html.md` y `<MV>/references/formato-contenido.md`; mira el fragmento
> equivalente del ejemplo en `<SK>/assets/ejemplo/mapa/` para el nivel de detalle (no copies su dominio ni
> su arquitectura). Escribe solo tu archivo. Cita `[Curso NN]` donde decide algo. Ninguna cifra que el caso
> no dé. Al terminar, valida con `python3 -I <SK>/scripts/unir_mapa.py <OUT>/docs/arquitectura` (corrige lo
> tuyo; lo de otros, repórtalo) y con `python3 -I <MV>/scripts/construir_html.py <OUT>/docs/arquitectura
> /tmp/prueba-<agente>.html`. Tienes 7 minutos. Termina con lo que escribiste y lo que quedó pendiente.

## Fase 4 — Unir, construir y revisar con subagentes (≤ 8 min)

1. `python3 -I SK/scripts/unir_mapa.py OUT/docs/arquitectura` hasta 0 errores (los avisos se leen y se
   corrigen si importan). Encadena los pasos con `&&`: si uno falla, no revises un HTML viejo.
2. `python3 -I MV/scripts/construir_html.py OUT/docs/arquitectura OUT/docs/arquitectura.html`, después
   `python3 -I MV/scripts/verificar_html.py OUT/docs/arquitectura.html` (0 y 0) y
   `node SK/scripts/revisar_html.mjs OUT/docs/arquitectura.html --captura OUT/docs/capturas`
   (sin problemas).
3. Lanza **dos revisores a la vez** con ojos frescos (no les pases tus conclusiones, solo rutas):
   - **Interfaz:** abre el HTML en Chrome sin interfaz (CDP, como `revisar_html.mjs`), en escritorio
     (1600 px) y celular (390 px), tema claro y oscuro; abre capas, componentes, fronteras, fases, flujos y
     volteos; mira las capturas y reporta problemas visuales con evidencia (captura y qué se ve mal):
     textos cortados o encimados, flechas mal puestas, etiquetas que tapan, contraste, espacios vacíos o
     amontonados, pills sin ficha, cosas que no responden.
   - **Contenido:** contrasta el HTML (y `DISENO.md`) con `principios-html.md` y `metodo.md`: cifras
     inventadas, fases incoherentes (algo que se usa antes de nacer, dependencias violadas, dos dueños de
     un dato al final), almacenes sin modelo propio, acuerdos con «cumple la meta», patrones sin sus roles,
     sesgos de una arquitectura que el caso no pide.
   Cada revisor entrega una lista priorizada con evidencia. Tú corriges (o lanzas arreglos en paralelo
   por fragmento) y repites el paso 2.

## Fase 5 — Entregar

- Con la herramienta Artifact: `python3 -I MV/scripts/construir_html.py OUT/docs/arquitectura
  OUT/docs/arquitectura.artifact.html --artifact`, publícalo y da el enlace. Si no, `open
  OUT/docs/arquitectura.html` y da la ruta absoluta.
- Con `--repo`: `COMMIT_MSG="Arquitectura en HTML" bash MV/scripts/publicar_repo.sh OUT REPO "<título>"`
  (repositorio **privado**).
- Responde con: la arquitectura elegida y por qué (y las descartadas), las fases en una línea cada una,
  el enlace del HTML, lo que revisaron los subagentes y cómo quedó, y cualquier cambio a la plantilla o
  extensión creada.

## Si algo no cabe en la plantilla

Nada está fijo: capas, componentes, fronteras, fases, secciones y vistas salen del diseño. Si el caso pide
una vista que no existe, usa `vistas`, una extensión (three.js, Svelte compilado, D3) o una copia propia de
la plantilla, según `SK/references/extensiones.md`. Lo que sirva para todos los casos se propone para el
motor compartido en la respuesta final.

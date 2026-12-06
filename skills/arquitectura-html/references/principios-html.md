# Principios del HTML (lo que se reutiliza en cualquier arquitectura)

Estas reglas salen de iterar el HTML con el usuario. Son independientes de la arquitectura: valen igual
para un monolito, microservicios, funciones, IoT o una plataforma de datos. El revisor (subagente) las usa
como lista de chequeo.

## Estructura de la página

- Secciones, en orden: **Enunciado** (el caso, citado), **Problemas** (numerados), **Estrategias** (qué se
  hace y por qué esta arquitectura y no las variantes descartadas), **Solución** (bloque `valor`: el
  pitch en un párrafo de negocio, sin nombre de producto inventado como protagonista) y **Arquitectura**
  (un solo mapa interactivo; sin tabla de fases: cada parte cuenta su evolución en su detalle).
- Las secciones de texto van en una columna centrada de 1000 px; el mapa usa todo el ancho.
- **Menos texto, más gráfico y animación:** todo lo que se pueda mostrar en el mapa va en el mapa (capas,
  flujos, fases, acuerdos, datos), no en secciones aparte.

## Solución clara

- La sección **Solución** no es un párrafo denso: es **la idea en una o dos frases** (`texto`) y debajo
  **de 4 a 7 partes** (`partes: [{titulo, md, resuelve: [n° de problema]}]`), cada una con un título que
  se entienda solo («Qué se construye», «Qué pasa al comprar», «Qué no se toca», «Cómo se pone en marcha»),
  dos o tres frases en lenguaje llano y el problema que resuelve. Cada problema queda resuelto por al
  menos una parte. Sin jerga sin explicar (outbox, prometible, canary): se dice qué hace.

## Frontend y Backend, siempre

- Toda arquitectura tiene una frontera **Frontend** (lo que usa la gente) con todos los flujos, las
  pantallas, los casos de uso y los 4 estados, y una frontera **Backend** (lo del servidor) con endpoints o
  eventos, la secuencia del caso principal y las capas. Cambia qué rodean, no que existan.

## Animado por defecto

- Todo se mueve sin que nadie lo pida: paquetes en **todos** los enlaces de datos del mapa (un enlace se
  apaga con `"flujo": false`), casos de uso que se recorren por actor, secuencias y patrones animados, y la
  línea de tiempo que anima lo que nace o cambia. Respeta `prefers-reduced-motion`.

## El mapa

- Capas (zonas) con su nombre y red o subtítulo; los componentes en celdas que no se pisan; espacio
  deliberado entre grupos (filas fraccionarias como `4.25` para separar bloques).
- Clic en capa, componente o frontera = su detalle debajo del mapa, en columna centrada de 1000 px, en
  este orden: tipo y título → **Por qué** → **Esquema** (subtítulo, entra desde / sale hacia) → Qué hace
  → **Cómo cambia por fase** → acuerdos que lo cubren → contenedor u operación → patrones → modelo de
  datos → vistas extra. **Clic otra vez en lo mismo lo cierra** (toggle).
- Las listas del detalle y los esquemas muestran solo lo que existe en la fase elegida.
- Lo **legado** va marcado (LEGACY), lo que ya existe y se queda (EXISTENTE), y **todo lo que se puede
  simular** —sistemas externos y dispositivos físicos— dice **SIMULADO**.
- Las etiquetas de fronteras y migraciones no tapan títulos ni componentes; las flechas entran rectas a su
  caja y **ninguna atraviesa una caja que no sea su origen o su destino**, en ninguna fase; ningún texto se
  encima (lo comprueban `verificar_html.py` y `revisar_html.mjs`).

## Vista física

- **Cada capa se voltea (⟲) a su red física**: sus equipos (en sitio o en la nube), los cables o enlaces
  con su medio, y su subred del VLSM resaltada. La frontera principal muestra los flujos de red, el VLSM
  completo y las ACL. Sin cifras del caso, supuestos marcados como supuesto; nunca se omite.

## Línea de tiempo

- Sin título ni botón de reproducir: título y nota de la fase **arriba**, la pista abajo con
  `Start · F1 … · End`. «Fase», nunca «Ola». Sin meses inventados.
- **La pista se siente como un control de three.js, no como un formulario** (riel propio de la plantilla, nunca un
  `<input type="range">` nativo): la posición es un **valor continuo** que persigue su destino con amortiguación
  exponencial independiente de los cuadros por segundo (`x += (y − x)·(1 − e^(−λ·dt))`, como `THREE.MathUtils.damp`),
  dibujado en un ciclo de `requestAnimationFrame`, sin transiciones CSS de duración fija. Cada fase es una
  **parada visible** con su etiqueta **centrada justo debajo**; relleno y puntos recorridos en color de acento; la
  fase actual con su etiqueta en pastilla; título completo de la fase al pasar el cursor, **debajo** de la parada.
  **Arrastrar recorre las fases en vivo**: el cursor sigue al puntero con un poco de inercia y el mapa cambia al
  cruzar cada parada; al soltar se asienta en la más cercana. Un clic en el riel va a la parada más cercana;
  teclado con flechas, Inicio y Fin (`role="slider"`, `aria-valuetext` = título de la fase).
- **Nada parpadea al cambiar de fase.** Una fase con `cambios` redibuja el mapa: el mapa nuevo nace mostrando la
  fase anterior (sin transiciones) y desde ahí anima solo lo que cambia; la posición del riel y el arrastre en
  curso viven fuera del mapa y sobreviven al redibujo; el foco pasa al riel nuevo solo si se usaba el teclado (sin
  anillo de foco tras un clic). `revisar_html.mjs` lo comprueba (paradas, imán, arrastre real y parpadeo).
- Cambiar de fase cambia el mapa: aparecen y desaparecen componentes, cambian subtítulos, se dibujan las
  migraciones, las insignias de problemas avanzan y los acuerdos cambian de estado. Con `cambios`, cada
  fase puede tener otras capas, fronteras, enlaces y detalles: **todo lo que se ve puede evolucionar**, y
  el detalle de cada parte cuenta cómo cambió y por qué. Al voltear una capa a
  su vista física se ocultan las marcas que no aplican.

## Pills y etiquetas

- **Toda pill tiene descripción al pasar el cursor** (y con teclado): estados, tipos de acuerdo, OWASP y
  principios de seguridad, tipos de equipo, medios, protocolos y puertos, cardinalidades, tipos de
  patrón, estados de fase. La plantilla trae un glosario; lo propio del caso va en `"glosario"` del mapa.
- Los acuerdos van en tarjetas estructuradas: tipo y estado, título, partes, la meta en filas (qué se mide
  → valor), qué respaldan y qué cubren. Estado `vigente`, nunca «cumple la meta».

## Datos

- Cada almacén con su propio modelo (además del global), con su forma normal, sus claves reales, sus
  relaciones (y las que salen a otros esquemas) y sus índices. Si un modelo cambia por fase, se ve el de
  la fase elegida («desde F3»).

## Texto

- Español neutro, frases cortas, sin jerga innecesaria; listas cortas en lugar de párrafos.
- Ninguna cifra inventada; secretos de máquina solo por nombre (`JWT_SECRETO`), nunca su valor.
- `porque` y `detalle` de cada componente en lenguaje que entienda alguien de negocio.

## Calidad que se comprueba antes de entregar

`unir_mapa.py` sin errores · `construir_html.py` sin errores · `verificar_html.py`: 0 bloques con error y
0 textos encimados · `revisar_html.mjs`: 0 errores de JS, 0 pills sin descripción, sin desborde a 390 px ·
revisión visual de un subagente (escritorio y celular, claro y oscuro) sin problemas abiertos, que también
**arrastra, suelta y hace clic** en la línea de tiempo (el cursor se imanta, ninguna etiqueta queda tapada por
el cursor ni por un recuadro de foco).

# Frontend del MVP: diseño de información para cualquier rubro

Lee esto **junto con** `frontend-design/SKILL.md`, la skill oficial de Anthropic incluida
aquí. Esa skill fija la identidad visual: paleta, tipografía, tono y el proceso de plan,
revisión y crítica. Esta guía fija cómo se **entiende y se opera** una pantalla de MVP, sea
de hospitales, supermercados, fábricas, bancos, transporte, agricultura, edificios o
cualquier otro caso.

El kit `assets/frontend-kit/` ya resuelve la mayoría de las reglas: úsalo en vez de dibujar
componentes desde cero.

## 1. La prueba de los 5 segundos

Cada pantalla responde, sin hacer clic ni leer código:

1. **¿Qué necesita mi atención ahora?** Arriba van lo vencido, lo crítico y lo que crece.
2. **¿Estamos bien o mal?** Cada número lleva una meta y un estado (bien, atención o
   crítico) en palabras y en color.
3. **¿Qué hago?** Las acciones van junto al dato (Reconocer, Asignar, Reponer, Ver detalle).

## 2. Reglas que no se negocian

| Problema típico | Regla | En el kit |
|---|---|---|
| Un número solo («1», «0.18») | Todo número lleva unidad, contexto en palabras, meta y estado. Nada de jerga sin traducir: «ρ 0.18» se escribe «Saturación 18 %: 2,9 llegadas/h para 4 médicos». | `Kpi` (`contexto`, `meta`, `tono`, `estadoTexto`) |
| Porcentajes sin base («18 %») | Muestra el **absoluto** y el porcentaje: «4 de 22 camas · 18 %». | `Medidores` |
| Gráficas sin ejes | Eje Y con título y unidad, eje X con unidad o horas reales, leyenda, línea «ahora», umbral o meta y tooltip. Real contra pronóstico, con banda de incertidumbre. | `GraficaSerie` |
| Métricas técnicas crudas (MAPE, p95, F1) | Tradúcelas a una decisión: «error medio 36 %, úsalo como orientación». Los factores de un modelo explicable llevan nombre humano de un diccionario («apellidos parecidos», no `jw_apellidos`, «Jw apellidos» ni «intercepto»; nunca un `replace('_', ' ')`), su aporte en puntos porcentuales de probabilidad (no log-odds) y se ocultan los de aporte 0. | `Panel` `pie` + `Pill`, `Factores` (`etiquetas`) |
| Contexto contradictorio («Madrid» arriba, «Todas» en el filtro) | Una sola fuente de verdad del contexto (sede, tienda, planta, cuenta), visible en el encabezado y en el título de la página. Una vista que no admite «todas» fija el selector con la sede efectiva. | `useContexto()`, `useContextoRequerido(defecto)` |
| Pantalla vacía o a medio cargar | Los 4 estados siempre: esqueleto al cargar, vacío que invita a actuar, error que dice qué pasó y cómo seguir, y datos. | `useRecurso` + `ConEstados` |
| Tiempo real invisible | Indicador de conexión («En vivo» o «Sin conexión, reintentando…»), «Actualizado hace X» y resaltado del evento nuevo. | `useSSE`, `EstadoConexion`, `Feed` |
| Listas que no se pueden accionar | Tablas ordenadas por urgencia, con franja de estado por fila, fila clicable y SLA como cuenta regresiva. | `Tabla`, `VenceEn` |
| Datos simulados que parecen reales | Aviso «Datos simulados» y etiqueta en cada componente simulado. | `Aviso tono="simulado"`, `Pill tono="simulado"` |
| Espacio muerto o tarjetas desiguales | Rejilla de 12 columnas con anchos según la importancia (3/4/5/7/8); cada fila llena su ancho y las tarjetas de una fila tienen la misma altura. | `k-rejilla`, `k-c*` |
| Fechas, monedas y números crudos | Formatos locales: «hace 3 min», «1 h 12 min», `Q 1 250`, `96,4 %`, cifras tabulares. Fechas sin hora (nacimiento, vencimiento) solo con `fechaDia()`: `new Date('AAAA-MM-DD')` muestra el día anterior al oeste de Greenwich. Un porcentaje sobre 0 casos dice «sin casos» (`pctDe`). Plurales con `plural()` o `unidad={['cama', 'camas']}`. | `formato.ts` |

## 3. Estructura de la app (estilo por defecto)

Toda app usa **`ShellLateral`**:
- **Barra lateral** oscura con el tinte del acento, con:
  - la marca (nombre y un ícono propio del rubro);
  - el menú en grupos (p. ej. «Operación» y «Control»), con un `Icono` por pantalla y contadores de pendientes;
  - abajo, el enlace «Simulador (demo)».
- **Barra superior** con:
  - los selectores del contexto global (región, país, sede, tienda o planta), que filtran todas las pantallas;
  - a la derecha, «En vivo», el idioma si aplica, el usuario con su rol y «Cerrar sesión».
- **Login** con `LoginDemo`: la promesa del producto a la izquierda; a la derecha, el formulario y los usuarios de la demo a un clic (clave `123456`).
- **Monitor en vivo**: `TarjetaLectura` agrupadas por sede o tienda, junto a «Alertas e incidentes» (`Feed`) y «Incidentes pendientes» (`ResumenPrioridad`).
- **Colores de la barra lateral**: se cambian en `tokens.css` (`--k-lateral`, `--k-lateral-2`, `--k-lateral-texto`, `--k-lateral-activo`), según la identidad del caso.

`Shell` (barra superior) solo se usa en una app de 4 pantallas o menos.

## 4. Arquetipos de pantalla (sirven para cualquier rubro)

| Arquetipo | Para qué | Anatomía (de arriba hacia abajo) |
|---|---|---|
| **Panel operativo** | Estado general de la sede, tienda, planta o cuenta | Encabezado con contexto, conexión y «actualizado» → aviso si hay datos simulados → 4 `Kpi` con estado → capacidad (`Medidores`) junto a la tendencia (`GraficaSerie`) → `Feed` en vivo junto a la `Tabla` de pendientes |
| **Monitor en vivo** | Ver eventos al instante y actuar | Conexión prominente → filtros (sede, severidad) → `Feed` grande con acciones → resumen lateral de conteos. Cada lectura dice qué mide, con unidad, umbral y estado. El panel del simulador (`/sim/`) se enlaza en otra pestaña, nunca en un iframe |
| **Cola de trabajo** | Triaje, pedidos, tickets, solicitudes de crédito | `Tabla` ordenada por prioridad o vencimiento → panel de detalle con la explicación (por qué está arriba) y acciones. El filtro por defecto es **«Pendientes» = todo lo no resuelto** (abierto + en progreso): tomar un ticket nunca lo hace desaparecer de la vista inicial; el estado se ve en una columna y los contadores (nav, KPI) cuentan lo mismo |
| **Detalle de entidad** | Paciente, producto, máquina, cliente, vehículo | Encabezado con identidad y estado → datos clave → historial (`GraficaSerie`) → eventos → acciones. Los paneles de largo variable van en una columna o en `k-rejilla k-arriba` (sin huecos) |
| **Formulario o flujo** | Registrar, agendar, aprobar | Un solo objetivo por pantalla, campos agrupados, validación en línea, botón que dice exactamente qué hace y confirmación con el mismo verbo |
| **Ejecutivo** | Dirección: comparar sedes o regiones | KPIs por región en `Tabla` con franjas de estado → tendencia comparada → los 3 peores casos con enlace |

## 5. Proceso del agente de frontend (dentro de los 30 min)

1. **Plan de diseño (2 min).** Escribe en `frontend/src/ui/tokens.css` el bloque «Identidad»
   para este caso: fuentes, acento y tinte de neutros. Usa como punto de partida §6 y sigue
   `frontend-design/SKILL.md`: algo específico del rubro, no el aspecto genérico. **Carga**
   las fuentes (`<link>` de Google Fonts en `index.html` o `@fontsource`; `capturas.mjs`
   avisa si caen a la del sistema) y agrega al menos un elemento visual propio del rubro
   (iconografía, gráfico o motivo), no solo el acento.
2. **Copia el kit:** `cp -R <SK>/assets/frontend-kit/ui frontend/src/ui` e importa
   `tokens.css` y `kit.css` en `main.tsx`. Si el frontend no es React, usa solo
   `tokens.css` y `kit.css` con las mismas clases.
3. **Arma cada pantalla con la estructura de §3 y un arquetipo de §4.** Escribe los textos desde el usuario
   («Reconocer alerta», no «PATCH incidente»). Mira el ejemplo completo en
   `assets/frontend-kit/ejemplo/PanelOperativo.tsx`.
4. **Conecta los datos reales:** `useRecurso(() => api.get(...))` para cada panel y
   `useSSE('/api/stream', {...})` para el tiempo real.
5. **Revisión visual (obligatoria, 2–3 min):** con la app corriendo, en reposo y otra vez
   después de `make demo` (las pantallas del hilo conductor con datos),
   ```bash
   node <SK>/scripts/capturas.mjs http://localhost:PUERTO <OUT>/docs/capturas --rutas "/,/vivo,/incidentes"
   ```
   Si la app tiene login, agrega `--storage '{"<clave del token>":"<token>"}'` (obtén el token
   con `curl` al endpoint de login) para capturar las pantallas con sesión iniciada; nunca
   agregues al código un atajo de sesión (p. ej. un token en la URL). Corrige todo lo que
   marque: desborde, texto cortado, navegación recortada, valores crudos (`null`, `NaN`,
   decimales largos, `snake_case`, `[2, 8]`), textos de gráfica encimados, fuente sin cargar,
   iframes, panel sin gráfica y errores de consola. Luego **mira las capturas**, en escritorio
   y celular y en tema claro y oscuro, contra la lista de §6. Lo que veas mal se corrige o se
   reporta; no queda como «detalle menor».

## 6. Puntos de partida por rubro (adáptalos; no son plantillas)

| Rubro | Tono | Acento sugerido | Tipografía | Detalle propio del rubro |
|---|---|---|---|---|
| Salud | sereno, clínico, alto contraste en alertas | azul petróleo `#1f6f8b` | IBM Plex Sans / Plex Mono | signos vitales con unidades clínicas (lpm, %, mmHg) |
| Retail / supermercados | ágil, comercial | verde hoja `#2f7d3a` o naranja mercado `#c2561a` | Work Sans / DM Mono | SKU, unidades, quiebres de stock, moneda local |
| Industria / manufactura | robusto, de planta | amarillo seguridad `#c99a06` sobre grafito | Barlow / JetBrains Mono | OEE, piezas/min, estados de máquina |
| Banca / fintech | sobrio, confiable | azul tinta `#1d3f8f` | Source Sans 3 / IBM Plex Mono | montos con moneda, riesgo, antifraude |
| Logística / transporte | operativo, de mapa | azul ruta `#1a5fb4` | Archivo / Roboto Mono | ETA, km, rutas y estados de vehículo |
| Agro | natural, de campo | verde oliva `#5b7a1e` | Figtree / Space Mono | humedad del suelo, radiación, riego |
| Edificios / energía | técnico, limpio | cian `#0e7c86` | Manrope / IBM Plex Mono | kW, °C por piso, accesos |
| TI / nube / plataformas | preciso, de operación | índigo `#4338ca` sobre grafito | Inter / JetBrains Mono | estado de despliegues y migraciones, costo mensual, latencia p95, mapa de dependencias |
| Educación / gobierno | accesible, claro | azul institucional `#2a4d9b` | Atkinson Hyperlegible | lenguaje llano y máxima legibilidad |

El color semántico (bien, atención, crítico, simulado) es **el mismo en todos los rubros**:
no se usa como acento ni como decoración.

## 7. Lista de revisión de las capturas

- [ ] A 5 segundos se ve qué requiere atención y qué hacer.
- [ ] Ningún número va sin unidad, contexto y meta; ninguna sigla sin traducir. Las siglas
      ambiguas en el dominio (VPN, TCO, RPO) se escriben completas («valor presente neto»).
- [ ] Las barras muestran el absoluto («x de y»).
- [ ] El panel operativo y el detalle de entidad tienen al menos una `GraficaSerie` con
      datos reales; las gráficas tienen ejes con unidades, leyenda, «ahora» y umbral, y no
      quedan ni vacías ni planas.
- [ ] El contexto (sede, tienda o cuenta) es coherente en el encabezado, el título y los
      filtros.
- [ ] Los estados de carga, vacío y error están diseñados (provoca uno apagando la API).
- [ ] El indicador «En vivo» funciona y el evento nuevo se resalta.
- [ ] Con datos llegando en vivo, la página no «se va para arriba»: el scroll queda donde lo
      dejó el usuario (`html { overflow-anchor: none }` del kit; nada de `scrollIntoView` o
      `focus()` al actualizar). `capturas.mjs` baja al final y lo mide.
- [ ] Lo simulado está marcado.
- [ ] En celular (390 px) no hay desborde horizontal; la navegación es usable y las tablas
      se desplazan dentro de su caja.
- [ ] El tema claro y el oscuro se leen bien, y el foco del teclado es visible.
- [ ] Las tarjetas de una misma fila tienen la misma altura y no hay huecos grandes ni
      columnas vacías (paneles de largo variable: `k-arriba`).
- [ ] La misma fecha se ve igual en la lista y en el detalle.
- [ ] El texto usa verbos claros y los errores dicen qué pasó y cómo seguir.
- [ ] Nunca se ve `null`, `undefined`, `NaN` ni `[object Object]` (usa `unir()` y `num()`;
      `capturas.mjs` lo detecta).
- [ ] Plurales correctos (`plural(n, …)`), decimales con coma y cifras redondeadas (`num`,
      `pct`); nada de «8.0799 °C».
- [ ] Los mensajes que vienen de sistemas o simuladores se muestran en lenguaje humano.
- [ ] La demo no muestra datos de prueba (sedes, usuarios o registros creados por los tests).

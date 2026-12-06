# Kit de interfaz para MVPs (React + CSS, sin dependencias)

Es reutilizable en cualquier rubro: los componentes son genéricos (indicador, medidores, serie
de tiempo, tabla, feed, estados) y la identidad de cada caso se define solo en `tokens.css`.

## Instalar en un frontend Vite + React

```bash
cp -R <SK>/assets/frontend-kit/ui frontend/src/ui
```
```tsx
// main.tsx
import './ui/tokens.css';
import './ui/kit.css';
```
Cambia el bloque «Identidad» de `tokens.css` y **carga** sus fuentes (`<link>` de Google Fonts en
`index.html` o `@fontsource`): si no, todo cae a la fuente del sistema y `capturas.mjs` lo marca.

## Componentes

| Componente | Para qué | Claves |
|---|---|---|
| **`ShellLateral`** (por defecto) | Barra lateral oscura con menú agrupado, íconos y contadores; barra superior con el contexto (región, sede…), «En vivo», idioma, usuario y salir; enlace al simulador abajo; cajón con «Menú» en celular | `grupos=[{titulo, items:[{etiqueta, href, icono, cuenta, actual}]}]`, `contexto`, `derecha`, `usuario`, `onSalir`, `simulador={href}`, `Enlace={NavLink} hrefProp="to"`; colores `--k-lateral*` en tokens.css |
| `Icono` | Íconos de trazo para el menú: panel, vivo, alerta, cadena, grafica, globo, lista, documento, usuarios, config, calendario, mapa, dinero, caja, carrito, camion, fabrica, salud, frio, hoja, energia, escudo, simulador | `nombre` |
| `TarjetaLectura` + `Lecturas` | Monitor en vivo: una tarjeta por dispositivo con qué mide, valor y unidad, estado en pill, umbral, rango seguro dibujado y origen («sensor-1, hace 4 s») | `estado={tono, texto}`, `contexto`, `rango={min, max, seguro:[a, b]}`, `origen`, `cuando`, `nuevo`, `simulado` |
| `ResumenPrioridad` | Pendientes por prioridad (P1–P4) y el más antiguo | `conteos={P1: 2…}`, `masAntiguo` |
| `LoginDemo` | Login dividido (arte con la promesa + formulario) con los usuarios de la demo a un clic y la clave visible | `usuarios=[{usuario, rol}]`, `clave="123456"`, `onEntrar` |
| `Shell` | Barra superior simple (solo para apps de ≤ 4 pantallas) | `nav=[{etiqueta, href, actual, cuenta}]`, `contexto={<select/>}`, `Enlace={Link} hrefProp="to"` para react-router |
| `Cabecera` | Título, descripción, «En vivo» y «actualizado hace…» | `conexion`, `actualizado`, `acciones` |
| `Panel` | Contenedor con título, descripción y pie | `extra` (pill o botón a la derecha), `pie` (explicación de métricas) |
| `Kpi` | Número con unidad, contexto, meta, estado y tendencia | `tono: ok/atencion/critico`, `estadoTexto`, `tendencia=[…]`, `href` |
| `Medidores` | Capacidad usada con absoluto («x de y») y umbral | `items=[{etiqueta, valor, total, detalle}]`, `unidad`, `marca=0.85` |
| `GraficaSerie` | Serie de tiempo real contra pronóstico, con banda, umbral, «ahora» y tooltip | `series`, `banda`, `ejeY={titulo, unidad}`, `ejeX`, `umbral`, `ahora`, `resumen` (texto accesible) |
| `Factores` | Por qué un puntaje salió así (modelo explicable) | `items=[{variable, aporte}]` con `aporte` en **puntos porcentuales** (nunca log-odds), `etiquetas={variable: 'nombre humano'}` obligatorio, `subeEsMalo` |
| `Tabla` | Tabla ordenable con franja de estado y filas clicables | `columnas=[{clave, titulo, render, der}]`, `tono=(f)=>…`, `onFila` |
| `Feed` | Eventos en vivo con tiempo relativo, resaltado y acciones | `items=[{id, tono, etiqueta, titulo, detalle, cuando, nuevo}]`, `acciones` |
| `VenceEn` | Cuenta regresiva de SLA o plazo | `fecha` |
| `Pill`, `Aviso`, `EstadoConexion` | Estado en palabras y color | `tono` |
| `Vacio`, `ErrorCaja`, `Esqueleto`, `ConEstados` | Los 4 estados de una vista | `ConEstados r={useRecurso(...)} vacio={…}>{datos => …}` |

## Hooks y formatos

- `useRecurso(cargar, deps, esVacio?)` → `{estado, datos, error, actualizado, recargar}`.
- `useSSE(url, {evento: fn})` → estado de la conexión, con reconexión automática.
- `useReloj(ms)` vuelve a dibujar para actualizar los tiempos relativos.
- `useContexto()` → `[valor, set]`: el contexto global (sede, tienda, planta; `null` = todas), una sola
  fuente para el selector del `Shell` y las pantallas. Una vista que necesita un valor concreto usa
  `useContextoRequerido(defecto)`, que también mueve el selector: encabezado y título nunca se contradicen.
- `num`, `pct`, `pctDe(a, b)` («3 de 4 · 75 %», o «sin casos» si b es 0), `dinero`, `duracion`,
  `fechaDia('AAAA-MM-DD')` (fechas sin hora: nacimiento, vencimiento; nunca `new Date('AAAA-MM-DD')`,
  que al oeste de Greenwich muestra el día anterior), `relativo`, `hora(x, segundos?)`, `plural`, `unir` y `niceTicks`
  (todos con locale configurable con `setLocale`).
- `Kpi` y `Medidores` aceptan `unidad={['cama', 'camas']}` y eligen el plural según el número.

## Rejilla

`<div className="k-rejilla">` con hijos `k-c3`, `k-c4`, `k-c5`, `k-c6`, `k-c7` o `k-c8`
(12 columnas). En celular todo pasa a una columna, y `k-c3` va a 2 columnas en tabletas.
Las tarjetas de una fila igualan su altura; en una fila con paneles de largo variable (detalle de
entidad: historia, consentimiento, citas) usa `k-rejilla k-arriba` para que no queden huecos.

## Ejemplo

`ejemplo/PanelOperativo.tsx` es un panel completo (caso hospitales) que usa todos los
componentes. Para otro rubro cambian los datos y las palabras, no la anatomía. Compila en
TypeScript estricto y se revisó en 1440 px y 390 px, en tema claro y oscuro.

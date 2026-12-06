# Todo se puede modificar: plantilla propia, vistas y extensiones

El motor (plantilla y scripts de `mvp-videos`) es el punto de partida, no un límite. Tres niveles, del más
simple al más potente:

## 1. Vistas extra en un detalle (`vistas`)

Cualquier componente, capa o frontera puede llevar `"vistas": [bloques]`: se dibujan al final de su
detalle. Sirve cualquier tipo de bloque de la plantilla (`tabla`, `uml`, `codigo`, `tarjetas`, `estados`,
`comparar`, `metricas`, `html`, `entidades`) o uno de una extensión.

```json
{"id": "motor-reglas", "vistas": [{"tipo": "uml", "diagrama": "stateDiagram-v2", "titulo": "Estados de una regla", "codigo": "…"}]}
```

## 2. Extensiones del caso (`contenido.json → "extensiones"`)

Para lo que la plantilla no trae: una vista 3D de una planta o bodega (three.js), un componente Svelte
compilado, un gráfico D3, un simulador visual.

```json
"extensiones": [
  {"cdn": "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"},
  {"js": "ext/vista3d.js", "tipos": ["vista3d"]},
  {"css": "ext/vista3d.css"}
]
```

- Las rutas de `js` y `css` son relativas a `OUT/docs/arquitectura/`: copia ahí la extensión
  (`cp SK/assets/ext/vista3d.* OUT/docs/arquitectura/ext/`).
- `cdn`: solo cdnjs, jsdelivr o unpkg, **con versión exacta**. Se carga antes del script principal.
- `js`: se incrusta **dentro** del script principal, antes del montaje, envuelto en `try`. Tiene a mano
  `R` (tipos de bloque), `H(tag, attrs, ...hijos)`, `S(tag, attrs, ...hijos)` (SVG), `inline(md)`,
  `prosa(md)`, `conTip(el, () => [nodos])` (ficha al pasar el cursor), `GLOS` (glosario de pills) y
  `HOOKS.detalle` (`fn(tipo, obj, panel, ctx)` al abrir el detalle de un componente, capa o frontera).
  Registra tipos con `R.<tipo> = (b, ctx) => elemento` o `{el, montar}` (`montar` corre cuando el bloque
  ya tiene tamaño). `"tipos"` habilita esos tipos para `construir_html.py`. La fase elegida está en
  `ctx.etapa` (`{i, corto, titulo, etapas}`) y cada cambio de fase emite el evento `plano:fase` en
  `document`: una vista puede mostrar lo que aún no existe tenue (ver `desde` en `vista3d`).
- Un componente **Svelte** se compila aparte (`npx vite build` en modo librería, formato `iife`) y el
  bundle se incluye como `js`; la extensión lo monta dentro de `R.<tipo>`. Nada de módulos ES ni
  `import` dentro del HTML: todo en un solo archivo.
- Ejemplo completo con three.js: `SK/assets/ext/vista3d.js` (bloque `vista3d`: cajas 3D con etiqueta,
  rotación con el ratón y animación respetando `prefers-reduced-motion`).
- Las extensiones respetan los principios: ficha en cada pill propia (`conTip` o `glosario`), tema claro
  y oscuro con las variables CSS de la plantilla (`--ink`, `--muted`, `--line`, `--accent`, `--surface`),
  sin desborde a 390 px.

## 3. Plantilla propia del caso

Si hace falta cambiar el comportamiento del mapa o del detalle, copia
`MV/assets/plano/plantilla.html` a `OUT/docs/arquitectura/plantilla.html`: `construir_html.py` usa esa
copia automáticamente (o `--plantilla RUTA`). Cambia solo lo necesario y anótalo en `OUT/DISENO.md`
(«Cambios a la plantilla»); si el cambio sirve para todos los casos, propónlo para el motor compartido en
la respuesta final en vez de dejarlo solo en el caso.

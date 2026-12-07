# Everything can be modified: own template, views and extensions

The engine (template and scripts from `mvp-videos`) is the starting point, not a limit. Three levels, from the
simplest to the most powerful:

## 1. Extra views in a detail (`vistas`)

Any component, layer or boundary can carry `"vistas": [bloques]`: they are drawn at the end of its
detail. Any block type from the template works (`tabla`, `uml`, `codigo`, `tarjetas`, `estados`,
`comparar`, `metricas`, `html`, `entidades`) or one from an extension.

```json
{"id": "motor-reglas", "vistas": [{"tipo": "uml", "diagrama": "stateDiagram-v2", "titulo": "Estados de una regla", "codigo": "…"}]}
```

## 2. Case extensions (`contenido.json → "extensiones"`)

For what the template does not provide: a 3D view of a plant or warehouse (three.js), a compiled Svelte
component, a D3 chart, a visual simulator.

```json
"extensiones": [
  {"cdn": "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"},
  {"js": "ext/vista3d.js", "tipos": ["vista3d"]},
  {"css": "ext/vista3d.css"}
]
```

- The `js` and `css` paths are relative to `OUT/docs/arquitectura/`: copy the extension there
  (`cp SK/assets/ext/vista3d.* OUT/docs/arquitectura/ext/`).
- `cdn`: only cdnjs, jsdelivr or unpkg, **with an exact version**. It loads before the main script.
- `js`: it is embedded **inside** the main script, before mounting, wrapped in `try`. It has at hand
  `R` (block types), `H(tag, attrs, ...hijos)`, `S(tag, attrs, ...hijos)` (SVG), `inline(md)`,
  `prosa(md)`, `conTip(el, () => [nodos])` (card on hover), `GLOS` (pill glossary) and
  `HOOKS.detalle` (`fn(tipo, obj, panel, ctx)` when opening the detail of a component, layer or boundary).
  Register types with `R.<tipo> = (b, ctx) => elemento` or `{el, montar}` (`montar` runs when the block
  already has size). `"tipos"` enables those types for `construir_html.py`. The chosen phase is in
  `ctx.etapa` (`{i, corto, titulo, etapas}`) and each phase change emits the `plano:fase` event on
  `document`: a view can show what does not exist yet in a dimmed way (see `desde` in `vista3d`).
- A **Svelte** component is compiled separately (`npx vite build` in library mode, `iife` format) and the
  bundle is included as `js`; the extension mounts it inside `R.<tipo>`. No ES modules or
  `import` inside the HTML: everything in a single file.
- Complete example with three.js: `SK/assets/ext/vista3d.js` (`vista3d` block: 3D boxes with a label,
  rotation with the mouse and animation respecting `prefers-reduced-motion`).
- Extensions respect the principles: a card on each custom pill (`conTip` or `glosario`), light and dark
  theme with the template's CSS variables (`--ink`, `--muted`, `--line`, `--accent`, `--surface`),
  no overflow at 390 px.

## 3. Own template for the case

If you need to change the behavior of the map or the detail, copy
`MV/assets/plano/plantilla.html` to `OUT/docs/arquitectura/plantilla.html`: `construir_html.py` uses that
copy automatically (or `--plantilla RUTA`). Change only what is necessary and note it in `OUT/DISENO.md`
("Cambios a la plantilla"); if the change serves all cases, propose it for the shared engine in
the final response instead of leaving it only in the case.

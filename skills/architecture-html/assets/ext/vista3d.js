// Extensión de ejemplo: bloque «vista3d» con three.js (r128, cargado por "cdn").
// {"tipo": "vista3d", "titulo"?, "alto"?: 360, "elementos": [{"nombre", "x", "z", "ancho"?, "fondo"?, "alto"?, "y"?, "color"?: "accent|info|ok|warn|bad|muted", "desc"?, "desde"?: "F2"}]}
// "desde": la fase en que aparece; antes se ve tenue. Sigue la línea de tiempo con ctx.etapa y el evento «plano:fase».
// Cajas en un plano (una planta, una bodega, un rack, un clúster), con etiqueta y ficha al pasar el cursor; se gira arrastrando.
R.vista3d = (b, ctx) => {
  const caja = H('div', {class: 'v3d', style: `height:${b.alto || 360}px`}), capaEt = H('div', {class: 'v3d-et'});
  caja.append(capaEt);
  return {el: H('div', {}, b.titulo ? H('p', {class: 'kk'}, b.titulo) : null, caja, H('p', {class: 'v3d-ayuda'}, 'Arrastra para girar la vista.')),
    montar(){
      if (!window.THREE) { caja.append(H('div', {class: 'err-bloque'}, 'No cargó three.js (revisa la extensión "cdn").')); return; }
      const css = getComputedStyle(document.documentElement), col = k => new THREE.Color((css.getPropertyValue('--' + k) || '#888').trim() || '#888');
      const W = () => caja.clientWidth, Hh = () => caja.clientHeight;
      const ren = new THREE.WebGLRenderer({antialias: true, alpha: true}); ren.setPixelRatio(Math.min(2, devicePixelRatio)); ren.setSize(W(), Hh()); caja.prepend(ren.domElement);
      const esc = new THREE.Scene(), cam = new THREE.PerspectiveCamera(40, W() / Hh(), 0.1, 500);
      esc.add(new THREE.AmbientLight(0xffffff, 0.75)); const sol = new THREE.DirectionalLight(0xffffff, 0.6); sol.position.set(8, 14, 6); esc.add(sol);
      const els = b.elementos || [], xs = els.map(e => e.x), zs = els.map(e => e.z);
      const cx = (Math.min(...xs) + Math.max(...xs)) / 2 || 0, cz = (Math.min(...zs) + Math.max(...zs)) / 2 || 0, span = Math.max(6, Math.max(...xs) - Math.min(...xs), Math.max(...zs) - Math.min(...zs));
      const piso = new THREE.Mesh(new THREE.PlaneGeometry(span + 6, span + 6), new THREE.MeshLambertMaterial({color: col('line'), transparent: true, opacity: 0.35}));
      piso.rotation.x = -Math.PI / 2; piso.position.set(cx, 0, cz); esc.add(piso);
      const mallas = [];
      const etiquetas = els.map(e => {
        const h = e.alto || 1, m = new THREE.Mesh(new THREE.BoxGeometry(e.ancho || 1, h, e.fondo || 1), new THREE.MeshLambertMaterial({color: col(e.color || 'accent'), transparent: true})); mallas.push([m, e]);
        m.position.set(e.x, (e.y || 0) + h / 2, e.z); esc.add(m);
        const et = H('span', {class: 'v3d-pill', tabindex: 0}, e.nombre); capaEt.append(et); mallas[mallas.length - 1].push(et);
        conTip(et, () => [H('div', {class: 'tt'}, H('b', {}, e.nombre)), e.desc ? H('div', {class: 'col', html: inline(e.desc)}) : null].filter(Boolean));
        return {et, p: new THREE.Vector3(e.x, (e.y || 0) + h + 0.3, e.z)}; });
      // fase: lo que aún no aparece se ve tenue; colores del tema actual
      const pintar = () => { const ETs = ctx?.etapa?.etapas || [], i = ctx?.etapa?.i ?? ETs.length - 1, css2 = getComputedStyle(document.documentElement);
        mallas.forEach(([m, e, et]) => { const k = e.desde ? ETs.findIndex(E => E.corto === e.desde) : -1, ya = k < 0 || i >= k;
          m.material.color = new THREE.Color((css2.getPropertyValue('--' + (ya ? (e.color || 'accent') : 'muted')) || '#888').trim() || '#888'); m.material.opacity = ya ? 1 : 0.25;
          if (et) et.style.opacity = ya ? 1 : 0.45; }); };
      pintar(); document.addEventListener('plano:fase', pintar); matchMedia('(prefers-color-scheme: dark)').addEventListener?.('change', pintar);
      let ang = 0.7, alt = 0.9, arr = null; const R0 = span * 1.25 + 4; let R_ = R0;
      const encuadre = () => { R_ = R0 * Math.max(1, 1.5 / Math.max(0.5, W() / Hh())); };   // pantallas angostas: la cámara se aleja para que entre todo
      encuadre();
      const ubicar = () => { cam.position.set(cx + R_ * Math.cos(ang) * Math.cos(alt), R_ * Math.sin(alt), cz + R_ * Math.sin(ang) * Math.cos(alt)); cam.lookAt(cx, 0, cz); };
      caja.addEventListener('pointerdown', e => { arr = [e.clientX, e.clientY, ang, alt]; caja.setPointerCapture(e.pointerId); });
      caja.addEventListener('pointermove', e => { if (!arr) return; ang = arr[2] + (e.clientX - arr[0]) / 160; alt = Math.max(0.2, Math.min(1.35, arr[3] + (e.clientY - arr[1]) / 200)); });
      caja.addEventListener('pointerup', () => { arr = null; });
      new ResizeObserver(() => { ren.setSize(W(), Hh()); cam.aspect = W() / Hh(); cam.updateProjectionMatrix(); encuadre(); }).observe(caja);
      const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
      const cuadro = () => { if (!caja.isConnected) return; if (!arr && !quieto) ang += 0.0015; ubicar(); ren.render(esc, cam);
        etiquetas.forEach(({et, p}) => { const v = p.clone().project(cam); et.style.transform = `translate(-50%,-100%) translate(${(v.x + 1) / 2 * W()}px,${(1 - v.y) / 2 * Hh()}px)`; et.style.visibility = v.z < 1 ? 'visible' : 'hidden'; });
        requestAnimationFrame(cuadro); };
      cuadro(); } }; };
GLOS['vista 3d'] = ['Vista 3D', 'Representación espacial: arrastra para girarla.'];

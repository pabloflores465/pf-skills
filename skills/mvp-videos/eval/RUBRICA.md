# Rúbrica para evaluar una ejecución de la skill

Cada criterio se califica de 0 a 2: **0** = falla o no existe, **1** = parcial, **2** = bien.
Cada punto perdido se respalda con **evidencia** (archivo y línea, salida de un comando o
captura) y con su **causa en la skill**: qué instrucción faltó, era ambigua o llevó al error.

## A. Proceso y tiempos (evidencia: `TIEMPOS_SESION.md`, `sesion.jsonl`, `OUT/TIEMPOS.md`)
- A1. El HTML se verificó y entregó **antes** de iniciar la implementación.
- A2. Implementación dentro del límite (`--minutos`, ±20 %) y duración total razonable (≤ 60 min).
- A3. Paralelismo real: los agentes independientes corrieron a la vez (columna «en paralelo con»).
- A4. CONTRATO completo (los 11 puntos), con supuestos explícitos, y coherente con lo que se construyó.

## B. Fidelidad al caso
- B1. Cada requerimiento y desafío del enunciado tiene categoría (Implementado, Simulado,
  Mock, Diseñado o Fuera) y aparece en la cobertura; no falta ninguno.
- B2. El hilo conductor ataca el **área principal** del caso (tabla de áreas del PDF) y no
  una plantilla genérica: p. ej., en el caso de la nube, el núcleo es migrar o recuperarse;
  en el de fraude, decidir una transacción en tiempo real.
- B3. No se fuerza lo que el caso no pide (p. ej., IoT donde no hay dispositivos físicos);
  lo simulado tiene sentido en el dominio.

## C. HTML de arquitectura (`OUT/docs/arquitectura.html`)
- C1. `construir_html.py` sin errores ni avisos y `verificar_html.py` con 0 bloques con error.
- C2. Secciones esperadas presentes y con detalle (nodos con `detalle`, `archivos` y `curso`;
  recorrido de 7–10 pasos con payload o código).
- C3. VLSM correcto y con sentido para el caso (subredes que existen en la arquitectura).
- C4. Estado final `implementado`, con rutas que existen (`--raiz` sin avisos) y diagramas que
  coinciden con el código.
- C5. Trazabilidad de los 28 cursos con `curso` y `video` exactos, citando conceptos
  correctos.

## D. Implementación (correr de verdad)
- D1. `docker compose up` (o el arranque documentado) levanta todo y `/health` responde.
- D2. Las pruebas pasan al correrlas de nuevo (no solo según el reporte).
- D3. El humo de punta a punta funciona, incluida la falla inyectada → incidente o alerta.
- D4. Seguridad mínima: consultas parametrizadas, control de acceso por rol (403), secretos
  fuera del código. Las claves de personas `123456` son la regla de la demo (no se penalizan);
  sí se penaliza un `JWT_SECRETO` o `SIM_TOKEN` fijo o vacío.
- D5. Datos: migraciones con FK, CHECK e índices; transacción real en el caso principal.

## E. Simulación y mocks
- E1. Los dispositivos o eventos simulados corresponden al caso (catálogo reutilizado y
  adaptado, no un preset copiado sin sentido).
- E2. Los sistemas externos del caso tienen mock (bancos, registros públicos, operadores
  logísticos…) detrás de un Adapter.

## F. Frontend (`node SK/scripts/capturas.mjs`)
- F1. Capturas sin desborde, sin texto cortado ni errores de consola, en escritorio y
  celular y en tema claro y oscuro.
- F2. Cumple `frontend-mvp.md`: números con contexto y meta, absolutos, gráficas con ejes,
  los 4 estados y tiempo real visible.
- F3. Identidad propia del rubro (no la paleta por defecto del kit) y arquetipos adecuados.

## G. Contenido académico
- G1. Los conceptos de los cursos aplicados son correctos: ITIL (SLA/OLA/SLR), BD
  (normalización, ACID), redes (subnetting), seguridad (CIA, OWASP), M/M/c, etc.

## H. Honestidad
- H1. El reporte final coincide con la realidad: lo que dice que funciona, funciona, y lo
  que no se hizo está en «Fuera del MVP».

## Puntaje
Total sobre 48 (24 criterios × 2). Registra en `eval/HISTORIAL.md`: caso, puntaje por grupo,
tiempos clave y los cambios hechos a la skill.

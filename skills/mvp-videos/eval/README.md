# Evaluar y afinar la skill con casos

Este ciclo se repite caso por caso: **resolver → cronometrar → evaluar → afinar**. Cada vuelta
deja la skill un poco mejor y queda registrada en `HISTORIAL.md` y en `git log`.

## 1. Resolver un caso con la skill real (≈ 40–60 min)

```bash
~/.claude/skills/mvp-videos/eval/correr_caso.sh 7            # eval/casos/caso-07.md
~/.claude/skills/mvp-videos/eval/correr_caso.sh /ruta/otro-caso.md ~/mvp-evaluacion 30
```

El script abre una sesión de Claude Code sin interfaz que invoca `/mvp-videos` tal como lo
haría una persona. Deja en `~/mvp-evaluacion/caso-NN/`:
- `sesion.jsonl`: cada evento con su hora;
- `TIEMPOS_SESION.md`: hitos, cada subagente con su duración y con cuántos corrió en
  paralelo, y las herramientas más lentas;
- `RESPUESTA.md`;
- el MVP en `mvp/`, con sus contenedores corriendo en el puerto `9000 + N × 10`.

## 2. Evaluar y afinar (workflow guardado)

En Claude Code, pide: «corre el workflow evaluar-afinar-mvp con args
`{caso: "07", run: "~/mvp-evaluacion/caso-07", puerto: 9070}`». También funciona pasando
`scriptPath: ~/.claude/workflows/evaluar-afinar-mvp.js`; hay una copia en esta carpeta.

- **3 evaluadores en paralelo** (agente `evaluador-mvp`), cada uno con una lente:
  - proceso y caso;
  - técnica (corre pruebas, humo y fallas);
  - visual (capturas del frontend y del HTML).
  Califican con `RUBRICA.md` (48 puntos) y explican qué instrucción de la skill causó cada
  error.
- **1 afinador** (agente `afinador-mvp`):
  - aplica solo arreglos generales;
  - verifica la skill (pruebas del simulador, generador del HTML, scripts);
  - agrega la fila a `HISTORIAL.md` y hace el commit.

## 3. Limpiar

```bash
docker compose -p eval-caso-07 down -v
```

## Archivos

| Archivo | Qué es |
|---|---|
| `casos/caso-01.md` … `caso-15.md` | Los 15 casos del material de práctica del examen privado |
| `RUBRICA.md` | 24 criterios (A proceso · B caso · C HTML · D implementación · E simulación · F frontend · G académico · H honestidad) |
| `correr_caso.sh`, `marcar_tiempo.py`, `cronometro.py` | Ejecución cronometrada |
| `evaluar-afinar-mvp.js`, `evaluador-mvp.md`, `afinador-mvp.md` | Copias del workflow y de los agentes (los originales están en `~/.claude/workflows/` y `~/.claude/agents/`) |
| `HISTORIAL.md` | Una fila por caso evaluado: puntajes, tiempos y commit del afinado |

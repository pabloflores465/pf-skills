# Cómo convertir un caso escrito en un MVP de 30 minutos

Los casos de examen (ver `hospitales.md` y `supermercados.md`) describen empresas globales con
10 a 15 requerimientos enormes: IA, IoT, blockchain, cumplimiento, multi-país, gestión del
cambio… No se construye todo. Se construye **un hilo conductor que funciona de punta a punta**
y se demuestra que **cada requerimiento** del caso quedó atendido de alguna forma visible.

## Método (Fase 1, mientras escribes el CONTRATO)

1. **Numera los requerimientos.** Cada viñeta de «Requerimientos y Necesidades» y de
   «Desafíos Adicionales» es un `R1…Rn`. Cópialos textualmente, de forma breve.
2. **Clasifica cada uno** en exactamente una categoría:

| Categoría | Significa | Cómo se ve en el MVP |
|---|---|---|
| **Implementado** | Código real con prueba | Endpoint, pantalla, tabla o modelo funcionando |
| **Simulado** | Mundo físico o IoT | `simulador/` (dispositivos en tiempo real, fallas inyectables) |
| **Mock** | Sistema externo o legado | Mock del simulador (`/mock/<id>`) detrás de un Adapter |
| **Diseñado** | Organizacional, de escala o normativo | Diagrama o tabla en el HTML (ITIL, red, riesgos, plan de cambio) |
| **Fuera del MVP** | No cabe | Nota con el porqué y el siguiente paso |

   La meta es que ningún requerimiento quede sin categoría y que, como mínimo, la IA, el IoT
   y la seguridad estén **implementados o simulados**, no solo diseñados.
3. **Elige el hilo conductor:** un flujo que cruce la mayor cantidad de requerimientos:
   dispositivo IoT (simulado) → ingesta en el backend → BD → regla o IA → alerta o
   recomendación → incidente ITIL → dashboard ejecutivo. Todo lo demás cuelga de ese flujo.
4. **Lo global se modela con etiquetas:** `region`, `pais`, `sede`, `tienda`, `idioma` y
   `moneda` como columnas o etiquetas, más un selector en el dashboard. No se despliega en
   varios países: se muestra en el diagrama de red o infraestructura.
5. **Bloque `cobertura`** en la sección «Cobertura» del HTML, con `R#`, requerimiento,
   categoría, dónde (archivo, endpoint o diagrama) y curso/video. Es lo primero que evalúa
   quien lee el caso.

## Recetas rápidas (cada una cabe en 5–10 min de un agente)

| Necesidad del caso | Receta mínima y real | Cursos |
|---|---|---|
| IA / aprendizaje profundo / predicción | Pronóstico por suavizamiento exponencial o regresión lineal por región o sede, con métrica (MAE/MAPE) en validación temporal. Si no hay datos, se generan sintéticos con el simulador. Se explica por qué un modelo profundo sería la siguiente etapa. | IA 02–04, Análisis de datos 04–07, Sistemas Inteligentes |
| Triaje o priorización | Puntaje de riesgo con regresión logística (coeficientes entrenados con datos sintéticos) más reglas de seguridad, mostrando la explicación de cada factor: la API devuelve `variable`, `etiqueta` humana y `aporte` en puntos porcentuales de probabilidad (puntaje con el factor − puntaje con el factor en su valor de referencia), nunca log-odds | IA 04, Sistemas Inteligentes 01 |
| Sesgo y ética algorítmica | Prueba que compara la métrica del modelo entre grupos (sexo o región) y falla si la diferencia supera un umbral; tabla en el HTML | Factor Humano 08, Seguridad 08 |
| Optimización (camas, quirófanos, personal, transporte) | Algoritmo voraz o por prioridades con restricciones, con prueba. Cola M/M/c para dimensionar. | Métricas 05–06, Tiempo real 04 |
| Prescriptivo / reposición | Punto de reorden y stock de seguridad; sugerencia de pedido llamando al mock del ERP | Métricas, Ingeniería Económica |
| Sostenibilidad / huella de carbono | `CO2 = km × L/100km × factor (2.68 kg CO2/L diésel)` por ruta, más un KPI de desperdicio (unidades vencidas o tiradas) | Planeación Estratégica 07 (BSC/OKR) |
| Big Data / análisis de sentimiento | Léxico es/en sobre publicaciones del mock `redes-sociales`, con agregado por región; ingesta por lotes a una tabla de hechos | BD2 06–10 (NoSQL/columnar) |
| Blockchain / trazabilidad / auditoría | Tabla **append-only** encadenada con SHA-256 (`hash = sha256(prev_hash + payload)`), endpoint `/verificar` que detecta manipulación y anclaje opcional al mock `nodo-blockchain` | Seguridad 06 y 10 |
| Consentimientos / quién vio qué | Tabla de consentimientos y bitácora de accesos (usuario, recurso, cuándo, propósito) escrita en la misma transacción que la lectura | Seguridad 03, Riesgos 04 |
| GDPR / HIPAA / PCI / normativa ambiental | RBAC, cifrado en tránsito, minimización y seudonimización en la exportación para investigación, y tabla «norma → control → dónde» | Riesgos 04, Seguridad 08 |
| Interoperabilidad (HL7/FHIR, ERP, legados) | Adapter que traduce el recurso del mock (`ehr-legado-fhir`, `erp-proveedor`) al modelo propio, con prueba del mapeo | Arquitectura 04 y 12 |
| Omnicanal / recordatorios / teleconsulta | Endpoint que agenda y dispara el mock `sms-recordatorio` o `teleconsulta` (patrón Observer o cola) | Software de colaboración 07 |
| Multilingüe / multicultural | i18n es/en en el frontend (diccionario JSON) y preferencias por perfil o región | — |
| Dashboards ejecutivos | Pantalla de KPIs con filtros por región: stock, quiebres, incidentes y SLA, CO2, ocupación | Planeación Estratégica 07 |
| Ciberseguridad / resiliencia / DRP | Rate limiting, cabeceras de seguridad, backup de la BD con `pg_dump` y script de restauración probado, RTO y RPO en la tabla ITIL | Seguridad 07 y 09 |
| Migración / modernización (nube, legados) | Inventario con dependencias descubiertas (mock de NetFlow o CMDB); decisión 6R (retirar, conservar, rehospedar, replataformar, refactorizar, reemplazar) con reglas explicables; olas por dependencias donde la **primera ola es un piloto de baja criticidad y bajo riesgo** y el riesgo y la criticidad ordenan también **entre** olas (no solo desempatan); canary 0→10→50→100 % con compuerta de salud (error y p95 contra el origen) y reversión automática que abre incidente; DR (RTO/RPO) de los sistemas migrados, no solo de la BD de la herramienta | Arquitectura 04, 07 y 11, Tecnología IP 09, Riesgos 08–09, Seguridad 09 |
| Gestión del cambio / capacitación | **Diseñado**: plan breve en el HTML (ITIL Transición, RACI, comunicación); no se programa | Elaboración de Proyectos, Factor Humano |
| Riesgos económicos o políticos | **Diseñado**: matriz de riesgos (probabilidad × impacto, ALE) en el HTML | Riesgos 07–09, Ingeniería Económica |

## Caso 1 · Supermercados internacionales (`supermercados.md`)

**Preset del simulador:** `assets/simulador/presets/supermercados.json`. Tiene:
- 24 estantes con sensor de peso o stock (inventario con ventas Poisson y reposición);
- 8 cámaras de frío;
- 4 gateways LoRaWAN;
- contadores de clientes;
- 3 camiones (telemetría de consumo);
- mocks: ERP del proveedor, pago, redes sociales, nodo blockchain y tipo de cambio.

**Hilo conductor:** el estante IoT reporta el stock (MQTT o HTTP) → la API lo guarda → el
pronóstico por tienda y categoría estima la demanda → si el stock proyectado baja del punto
de reorden, se sugiere un pedido y se envía al ERP (mock) → se registra el lote en la cadena
de hashes (trazabilidad) → el dashboard ejecutivo muestra los quiebres, el desperdicio y el
CO2 de las rutas por región. Cuando una cámara de frío sale de rango, se abre un incidente
ITIL con SLA.

| R | Requerimiento | Categoría | Dónde |
|---|---|---|---|
| R1 | IA para demanda multirregional y multicultural | Implementado | `analitica/` pronóstico por región y categoría, con MAPE |
| R2 | Cadena de suministro sostenible | Implementado | KPI de CO2 por ruta (camiones simulados) y de desperdicio |
| R3 | Analítica predictiva y prescriptiva | Implementado | Pronóstico más sugerencia de reposición |
| R4 | Personalización por preferencias locales | Implementado (mínimo) | Surtido sugerido por región según ventas y sentimiento |
| R5 | IoT en tiempo real | Simulado | Simulador: estantes, cámaras de frío y gateways (panel en vivo) |
| R5b | Blockchain para la transparencia | Implementado + mock | Ledger encadenado con SHA-256 y `/verificar`, más el mock `nodo-blockchain` |
| R6 | Big Data y sentimiento | Implementado | Léxico es/en sobre el mock `redes-sociales` |
| D1 | Regulaciones ambientales por país | Diseñado | Tabla norma → control por país |
| D2 | Riesgo económico o político | Diseñado + mock | Matriz de riesgos; el mock `tipo-cambio` alimenta los precios en moneda local |
| D3 | Multilingüe y multicultural | Implementado | i18n es/en |
| D4 | Logística global y proveedores | Mock + diseñado | ERP del proveedor (mock) y diagrama de integración |
| D5 | Reportes y dashboards ejecutivos | Implementado | Pantalla de KPIs con filtro por región |

## Caso 2 · Red global de hospitales (`hospitales.md`)

**Preset del simulador:** `assets/simulador/presets/hospitales.json`. Tiene:
- 12 monitores de signos vitales (UCI, emergencias y hospitalización, en 4 sedes);
- 10 wearables de pacientes en domicilio (batería, BLE y pérdida de paquetes);
- 5 glucómetros;
- 4 bombas de infusión (PID);
- refrigeradores de vacunas;
- llegadas a urgencias (Poisson);
- mocks: HCE legada FHIR, laboratorio, teleconsulta, SMS y registro inmutable.

**Hilo conductor:** el monitor o wearable transmite los signos vitales en tiempo real → la
API los ingiere → la regla más un puntaje de riesgo (regresión logística, con su
explicación) detecta deterioro → se genera una alerta al personal y un incidente ITIL
priorizado → la cola de triaje se reordena → el dashboard muestra la ocupación, la saturación
de urgencias pronosticada por sede y los SLA. Cada lectura de un expediente queda en la
bitácora de accesos encadenada y respeta el consentimiento.

| R | Requerimiento | Categoría | Dónde |
|---|---|---|---|
| R1 | IA: ocupación, triaje y apoyo diagnóstico | Implementado | Pronóstico de llegadas por sede y puntaje de triaje explicable; el apoyo diagnóstico queda diseñado |
| R2 | Optimización de quirófanos, camas y personal | Implementado (mínimo) | Asignación voraz de camas o quirófanos con restricciones, y M/M/c en urgencias |
| R3 | Atención omnicanal y personalización | Implementado + mock | Citas y recordatorios (mock SMS), teleconsulta (mock) y preferencia de idioma |
| R4 | IoT médico y wearables en tiempo real | Simulado | Simulador: monitores, wearables, glucómetros y bombas, con alertas tempranas |
| R5 | Plataforma de datos unificada | Implementado (mínimo) | Modelo FHIR-like (Patient y Observation) y exportación seudonimizada para investigación |
| R6 | Trazabilidad y confianza (blockchain) | Implementado + mock | Bitácora de accesos y consentimientos encadenada con SHA-256, más `blockchain-auditoria` |
| D1 | GDPR, HIPAA y leyes locales | Implementado + diseñado | RBAC, consentimiento, seudonimización y tabla norma → control |
| D2 | Equidad y sesgo | Implementado | Prueba de paridad del puntaje entre grupos |
| D3 | Interoperabilidad y migración | Mock + implementado | Adapter FHIR desde `ehr-legado-fhir`; migración progresiva en el diagrama |
| D4 | Gestión del cambio y capacitación | Diseñado | Plan ITIL de transición y RACI |
| D5 | Ciberseguridad y continuidad | Implementado + diseñado | Hardening, backup y restauración probados, RTO y RPO, y DRP en el HTML |

## Si el caso es otro

Aplica el mismo método. Si el caso menciona dispositivos (sensores, máquinas, vehículos,
equipos médicos, cajas, lectores, robots, medidores o drones), parte del preset más parecido o
de `assets/simulador/dispositivos.json` y ajusta `dispositivos` y `mocks`. Para una flota,
usa `"cantidad"` con `"etiquetas"`.

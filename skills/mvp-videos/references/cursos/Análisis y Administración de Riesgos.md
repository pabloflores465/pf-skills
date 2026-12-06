# Análisis y Administración de Riesgos

Videos: 9. Nombre en las specs: Análisis y Administración de Riesgos.

## 01 - Introducción: gobernanza como administración de riesgos y CIA
*Spec:* `specs/Análisis y Administración de Riesgos - 01 - Introducción: gobernanza como administración de riesgos y CIA.json` · Fuente: diapositivas de clase

### Gobernanza como administración de riesgos y la tríada CIA
*Confidencialidad, integridad y disponibilidad*
<sub>Riesgos · Tema 1</sub>
> Narración: En este video vemos por qué la gobernanza es una forma de administrar riesgos, qué dicen los reportes de brechas, y la tríada C I A: confidencialidad, integridad y disponibilidad.

### Gobernanza = administración de riesgos
- Aplica a **todos los campos**: empresas, ONU, ONG, gobiernos
- Todos los sistemas están **sujetos a riesgo**
- Se apoya en **buenas y malas prácticas** de administración
- Implicación: ==hay mucho trabajo== por hacer
> Narración: La gobernanza es una forma de administración de riesgos. Aplica a todos los campos: empresas, la O N U, organizaciones no gubernamentales y gobiernos. Todos los sistemas están sujetos a riesgo, y se aprende de las buenas y malas prácticas de otros. La implicación es que hay mucho trabajo por hacer.

### Reporte DBIR (Verizon)
**Incidente**
- Evento que **compromete** un activo
- Puede o no haber exposición de datos
- Se reporta como **incidente verificado**
**Brecha**
- **Breach**: los datos sí fueron expuestos
- Es el subconjunto confirmado
- Son las que **sí pasaron**
> Narración: El D B I R, el Data Breach Investigations Report de Verizon, distingue entre incidentes y brechas. Un incidente es un evento que compromete un activo, aunque no siempre se expongan datos. Una brecha, o breach, es cuando los datos sí fueron expuestos: son las que sí pasaron.

### La tríada CIA
**Confidencialidad → Integridad → Disponibilidad**
- **Confidencialidad**: Solo ve quien debe
- **Integridad**: Datos reales
- **Disponibilidad**: Siempre accesible
*Cada control de seguridad protege al menos uno de los tres pilares*
> Narración: La tríada C I A tiene tres pilares. Confidencialidad: que solo vea los datos quien debe verlos. Integridad: que los datos sean los reales y no hayan sido alterados. Disponibilidad: que el sistema esté accesible cuando se necesita. Cada control de seguridad protege al menos uno de los tres.

### Confidencialidad e integridad
| Pilar | Idea | Controles |
|---|---|---|
| Confidencialidad | Mostrar solo los datos requeridos según su sensibilidad | Cifrado, control de acceso |
| Integridad | Los datos mostrados son los reales | Hashes, firmas, auditoría |

*Nota:* La sensibilidad depende de la prioridad del sistema
> Narración: La confidencialidad consiste en mostrar solo los datos requeridos, según su sensibilidad, que depende de la prioridad del sistema. Se protege con cifrado y control de acceso. La integridad garantiza que los datos que muestra el sistema son los reales, y se protege con hashes, firmas digitales y auditoría.

### Disponibilidad: los nueves
| Disponibilidad | Caída máxima al año |
|---|---|
| 99 % | ≈ 3.65 días |
| 99.9 % | ≈ 8.76 horas |
| 99.99 % | ≈ 52.6 minutos |
| 99.999 % | ≈ 5.26 minutos |

*Nota:* Objetivo clásico: 99.999 % (cinco nueves)
> Narración: La disponibilidad se mide en nueves. Con noventa y nueve por ciento se permiten unos tres días y medio de caída al año. Con tres nueves, unas ocho horas y media. Con cuatro nueves, unos cincuenta y dos minutos. Y con cinco nueves, el objetivo clásico, apenas unos cinco minutos al año.

### Quiz: La gobernanza se describe como una forma de:
- a) Programación de sistemas
- b) Administración de riesgos
- c) Diseño de redes
- d) Contabilidad
**Correcta: b** — La gobernanza es administración de riesgos y aplica a todos los campos.

### Quiz: Garantizar que los datos que muestra el sistema son los reales es:
- a) Confidencialidad
- b) Disponibilidad
- c) No repudio
- d) Integridad
**Correcta: d** — Eso es integridad: los datos no han sido alterados.

### Quiz: Un sistema con disponibilidad de 99.999 % puede estar caído al año aproximadamente:
- a) 5 minutos
- b) 5 horas
- c) 5 días
- d) 52 minutos
**Correcta: a** — Cinco nueves equivalen a unos 5.26 minutos de caída al año.

### Caso práctico
**Enunciado:** Un hospital permite que cualquier empleado vea los expedientes de todos los pacientes. Además, un médico descubre que se modificó una dosis en un expediente sin registro, y el sistema estuvo caído 2 días por ransomware. Identifica qué pilares de la tríada CIA fallaron.
**Solución:**
- **Confidencialidad**: todos ven todo; falta control de acceso
- **Integridad**: dosis alterada sin registro; falta auditoría
- **Disponibilidad**: 2 días caído; ≈ 99.5 % anual, lejos de 99.999 %
- Fallaron los **tres** pilares
- Medidas: roles, hashes y bitácoras, respaldos y plan de recuperación

### Resumen para el examen
- **Gobernanza** = administración de riesgos
- **Incidente** vs **brecha** (DBIR)
- **C**onfidencialidad · **I**ntegridad · **A**disponibilidad
- Cinco nueves ≈ **5 min** de caída al año
- Todos los sistemas están sujetos a riesgo
> Narración: Para llevar al examen: la gobernanza es administración de riesgos. Un incidente no es lo mismo que una brecha. La tríada C I A es confidencialidad, integridad y disponibilidad, y cinco nueves son unos cinco minutos de caída al año. Todos los sistemas están sujetos a riesgo.

## 02 - Gobernanza: misión, metas, objetivos y tipos de políticas
*Spec:* `specs/Análisis y Administración de Riesgos - 02 - Gobernanza: misión, metas, objetivos y tipos de políticas.json` · Fuente: diapositivas de clase

### Gobernanza: misión, metas, objetivos y políticas
*Los cuatro tipos de políticas*
<sub>Riesgos · Tema 2</sub>
> Narración: En este video vemos cómo la gobernanza parte de la misión, las metas y los objetivos, y cómo las organizaciones los hacen cumplir con políticas: senior, regulatorias, consultivas e informativas.

### De la misión a la acción
**Misión → Meta → Objetivos → Políticas → Estándares**
- **Misión**: Razón de ser
- **Meta**: Dónde llegar
- **Objetivos**: Medibles
- **Políticas**: Reglas internas
- **Estándares**: Cómo cumplir
*La organización fuerza el cumplimiento mediante políticas y estándares*
> Narración: Todo parte de la misión, la razón de ser de la organización. De ella sale la meta, hacia dónde se quiere llegar, y de la meta salen los objetivos medibles. Internamente, la organización fuerza el cumplimiento de todo esto mediante políticas y estándares.

### Responsabilidad social empresarial
- La **R S E** es importante en las metas
- Ejemplos: ayudar al medio ambiente, programas sociales, becas
- Mejora el **boca a boca** (WOM, word of mouth)
- Ayuda a **reducir la parte que nos toca** de los incidentes
> Narración: La responsabilidad social empresarial es importante en las metas. Incluye ayudar al medio ambiente o impulsar programas sociales. Sirve para mejorar el boca a boca, el W O M, y ayuda a reducir la parte que nos toca de los incidentes.

### Tipos de políticas
| Tipo | Para quién | Cumplimiento |
|---|---|---|
| Senior | Gerencias y jefaturas | Responsabilidad legal |
| Regulatory | Leyes y la industria | Obligatorio; hay auditores |
| Advisory | Recomendaciones | Sin consecuencias |
| Informative | Solo informa | Sin requisitos |

*Nota:* Las políticas no están escritas en piedra: cambian
> Narración: La política senior está diseñada para gerencias y jefaturas, y ata la responsabilidad legal. La regulatoria sigue leyes federales, estatales o de la industria, es obligatoria y hay auditores. La consultiva, o advisory, son recomendaciones, y si no se cumplen no hay consecuencias. La informativa solo informa, sin requisitos explícitos. Las políticas no están escritas en piedra: cambian con la empresa.

### Ejemplos reales
**Regulatory**
- **Licencia de conducir**
- **Tarjeta de circulación**
- Siempre hay una **consecuencia**
- Detrás hay una ley
**Advisory**
- Recomendación: **si la cumples, te irá bien**
- Una advertencia, no una orden
- Si no la cumples **no hay auditoría**
- Ni consecuencia
> Narración: Un ejemplo de política regulatoria es la licencia de conducir o la tarjeta de circulación: siempre hay una consecuencia, porque detrás hay una ley. En cambio, una política consultiva es una recomendación: si la cumples te irá bien, pero si no, no habrá auditoría ni consecuencia.

### Política senior y estándares
- Senior: gerencias, responsabilidad legal si el equipo no llega a la meta
- Ejemplo: política del management para acceder a lo que necesite
- Los **estándares** definen criterios para niveles inferiores
- Ej.: **Scrum** y reuniones ágiles
- Se pueden seguir **solo los lineamientos** que apliquen al giro del negocio
> Narración: La política senior ata la responsabilidad legal de la gerencia cuando el equipo no llega a la meta. Los estándares, en cambio, definen criterios para los niveles inferiores, por ejemplo Scrum y las reuniones ágiles. Si un estándar tiene cien páginas, se siguen solo los lineamientos que se ajusten al giro del negocio.

### Quiz: Una política que sigue leyes y siempre tiene consecuencia si no se cumple es:
- a) Informative
- b) Advisory
- c) Regulatory
- d) Senior
**Correcta: c** — Es la regulatoria: obligatoria, con leyes y auditores.

### Quiz: Una política que solo da recomendaciones y no tiene consecuencias es:
- a) Advisory
- b) Regulatory
- c) Senior
- d) Estándar
**Correcta: a** — La consultiva (advisory) recomienda; no cumplirla no genera consecuencias.

### Quiz: ¿Qué política está diseñada para las gerencias y ata la responsabilidad legal?
- a) Informative
- b) Advisory
- c) Regulatory
- d) Senior
**Correcta: d** — La política senior se dirige a las gerencias y jefaturas.

### Caso práctico
**Enunciado:** Una empresa publica: «Se recomienda usar contraseñas de 12 caracteres», «Todo empleado debe cumplir la ley de protección de datos», «El gerente responde legalmente si su área incumple la meta» y «Bienvenido a la intranet». Clasifica cada política.
**Solución:**
- Contraseñas de 12 caracteres: **Advisory** (se recomienda)
- Ley de protección de datos: **Regulatory** (ley y auditores)
- Gerente responde legalmente: **Senior**
- «Bienvenido a la intranet»: **Informative**
- Las políticas pueden cambiar con la empresa

### Resumen para el examen
- **Misión → meta → objetivos**
- Se hacen cumplir con **políticas y estándares**
- **Senior**, **Regulatory**, **Advisory**, **Informative**
- Regulatory = ley y auditores; Advisory = sin consecuencia
- La RSE mejora el boca a boca
> Narración: Para llevar al examen: de la misión salen las metas y los objetivos, que se hacen cumplir con políticas y estándares. Los cuatro tipos son senior, regulatory, advisory e informative. La regulatoria tiene ley y auditores, la consultiva no tiene consecuencia, y la responsabilidad social mejora el boca a boca.

## 03 - Estándares, baselines, guías, procedimientos y SLA
*Spec:* `specs/Análisis y Administración de Riesgos - 03 - Estándares, baselines, guías, procedimientos y SLA.json` · Fuente: diapositivas de clase

### Estándares, baselines, guías, procedimientos y SLA
*Los documentos que bajan la política a la práctica*
<sub>Riesgos · Tema 3</sub>
> Narración: En este video vemos los documentos que bajan una política a la práctica: estándares, baselines, guías y procedimientos, y el acuerdo de nivel de servicio, o S L A.

### Jerarquía documental
**Política → Estándar → Baseline → Guía → Pasos**
- **Política**: Reglas generales
- **Estándar**: Obligatorio
- **Baseline**: Mínimo
- **Guía**: Recomendada
- **Pasos**: Procedimiento
*De lo general y obligatorio a lo específico y operativo*
> Narración: La política establece las reglas generales. El estándar define cómo cumplirla y es obligatorio. El baseline es el mínimo necesario. La guía es una recomendación. Y el procedimiento detalla los pasos. Vamos de lo general y obligatorio a lo específico y operativo.

### Comparación
| Documento | Qué es | ¿Obligatorio? |
|---|---|---|
| Estándar | Publicaciones o libros de años, como ISO | Sí |
| Baseline | Fundamento y prerrequisito del estándar | No |
| Guía | Elaboración de la empresa; recomendada | No |
| Procedimiento | Pasos para cumplir política y estándar | Sí |

*Nota:* Si sigues la guía, llegas al objetivo, pero no es obligatoria
> Narración: Los estándares son publicaciones o libros que llevan años, como I S O, y son obligatorios. El baseline es el fundamento y prerrequisito para cumplir un estándar, y no es obligatorio. La guía la elaboran las empresas, y si la sigues llegas al objetivo, pero no es obligatoria, como una guía de estudio. El procedimiento son los pasos para cumplir la política y el estándar, y es obligatorio.

### Política vs procedimiento
**Política**
- **Reglas establecidas**
- Son como **manuales de uso**
- Dicen **qué** se debe hacer
- Alto nivel
**Procedimiento**
- **Algoritmo**: sucesión de pasos
- Resuelve un problema concreto
- Dice **cómo** hacerlo
- Bajo nivel y detallado
> Narración: La política son reglas establecidas, como manuales de uso. Dice qué se debe hacer, a alto nivel. El procedimiento es un algoritmo, una sucesión de pasos para resolver un problema concreto. Dice cómo hacerlo, con mucho detalle.

### SLA: acuerdo de nivel de servicio
- Acuerdo entre el **proveedor de T I** y el **cliente**
- Sirve para **administrar a terceros** que administran por mí
- Define **desempeño y tiempos de reacción** mínimos
- Ejemplo de riesgo: **mal uso de recursos**
- Se mide con métricas como **disponibilidad** y tiempo de respuesta
> Narración: El S L A es un acuerdo entre el proveedor de T I y el cliente. Sirve para administrar a terceros que administran por mí. Define el desempeño y los tiempos de reacción mínimos. Un ejemplo de riesgo que cubre es el mal uso de recursos. Se mide con métricas como disponibilidad y tiempo de respuesta.

### Ejemplo de métricas de un SLA
| Métrica | Compromiso |
|---|---|
| Disponibilidad | 99.9 % mensual |
| Respuesta a incidente crítico | Máximo 1 hora |
| Resolución | Máximo 8 horas |
| Penalización | Crédito si se incumple |

*Nota:* El SLA convierte expectativas en compromisos medibles
> Narración: Un S L A típico fija una disponibilidad, por ejemplo noventa y nueve punto nueve por ciento mensual, un tiempo máximo de respuesta a un incidente crítico, un tiempo máximo de resolución, y una penalización, como un crédito, si se incumple. El S L A convierte expectativas en compromisos medibles.

### Quiz: Los documentos obligatorios que provienen de publicaciones de años, como ISO, son:
- a) Guías
- b) Baselines
- c) Procedimientos
- d) Estándares
**Correcta: d** — Los estándares son publicaciones consolidadas y obligatorias.

### Quiz: Un documento recomendado pero NO obligatorio, elaborado por la empresa, es una:
- a) Guía
- b) Estándar
- c) Procedimiento
- d) Política regulatoria
**Correcta: a** — La guía se recomienda, pero no es obligatoria.

### Quiz: Un acuerdo entre el proveedor de T I y el cliente que fija niveles mínimos de servicio es:
- a) Una baseline
- b) Un SLA
- c) Una política senior
- d) Un procedimiento
**Correcta: b** — Eso es el S L A, o acuerdo de nivel de servicio.

### Caso práctico
**Enunciado:** Una empresa contrata un proveedor de hosting. Quiere garantizar 99.9 % de disponibilidad, respuesta a fallas críticas en 1 hora y un manual paso a paso para restaurar el servidor. Además, tiene una lista de buenas prácticas opcionales. Indica qué documento corresponde a cada necesidad.
**Solución:**
- Disponibilidad y respuesta con el proveedor: **SLA**
- Manual paso a paso para restaurar: **Procedimiento**
- Lista de buenas prácticas opcionales: **Guía**
- Configuración mínima del servidor: **Baseline**
- Criterios obligatorios adoptados (ej. ISO): **Estándar**

### Resumen para el examen
- **Estándar**: obligatorio, publicaciones como ISO
- **Baseline**: mínimo, prerrequisito
- **Guía**: recomendada, no obligatoria
- **Procedimiento**: pasos, algoritmo
- **SLA**: acuerdo proveedor-cliente
> Narración: Para llevar al examen: el estándar es obligatorio, como I S O. El baseline es el mínimo y prerrequisito. La guía es recomendada y no obligatoria. El procedimiento es una sucesión de pasos. Y el S L A es el acuerdo de nivel de servicio entre proveedor y cliente.

## 04 - Estándares internacionales y cumplimiento: HIPAA, PCI DSS, COBIT, GDPR
*Spec:* `specs/Análisis y Administración de Riesgos - 04 - Estándares internacionales y cumplimiento: HIPAA, PCI DSS, COBIT, GDPR.json` · Fuente: diapositivas de clase

### Estándares internacionales y cumplimiento
*HIPAA, PCI DSS, COBIT y GDPR*
<sub>Riesgos · Tema 4</sub>
> Narración: En este video vemos cuatro marcos de cumplimiento: H I P A A, P C I D S S, COBIT y G D P R. Cada uno afecta objetivos distintos de la empresa.

### Panorama
| Marco | Qué protege | Origen |
|---|---|---|
| HIPAA | Datos de pacientes | Ley de EE. UU. |
| PCI DSS | Tarjetas de crédito | Industria de pagos |
| COBIT | Gobierno de T I | ISACA |
| GDPR | Datos de ciudadanos europeos | Unión Europea |

*Nota:* Cada uno cubre un área distinta de la empresa
> Narración: H I P A A es una ley de Estados Unidos que protege los datos de pacientes. P C I D S S es el estándar de la industria de pagos para proteger tarjetas de crédito. COBIT es el marco de ISACA para el gobierno de la tecnología. Y G D P R es la ley de la Unión Europea para proteger los datos de sus ciudadanos. Cada uno cubre un área distinta.

### HIPAA: datos de pacientes
1. **Corregir información incorrecta**
2. **Aislar la arquitectura que la maneja**
3. **Capacitar a los trabajadores**
4. **Controlar la divulgación de la información**
5. **Capacitar a todos los niveles**
> Narración: H I P A A protege los datos personales de pacientes de hospitales. La infraestructura que los maneja debe ser independiente: no se mezcla información normal con la del estándar. Pide corregir información incorrecta, aislar la arquitectura, capacitar a los trabajadores en cómo manejar la información, controlar su divulgación, y capacitar a todos los empleados de todos los niveles. Cuándo, cómo y qué se comparte es crucial.

### PCI DSS: tarjetas de crédito
**Qué es**
- **Payment Card Industry**
- Protege al **tarjetahabiente** y al banco beneficiario
- Lineamientos que partieron de **HIPAA**
**Ejemplo**
- **No mostrar** todos los dígitos de la tarjeta
- Mostrar solo los **últimos cuatro**
- Proteger los datos almacenados y en tránsito
> Narración: P C I D S S, Payment Card Industry, protege tanto al tarjetahabiente como al banco beneficiario, con lineamientos que partieron de H I P A A. Un ejemplo clásico es no mostrar todos los dígitos de la tarjeta, solo los últimos cuatro, y proteger los datos almacenados y en tránsito.

### COBIT (ISACA)
- **ISACA** es un instituto que da prácticas para manejar la tecnología
- COBIT es un **marco de trabajo** con buenos lineamientos de gobierno de T I
- Permite **calificar áreas** de la empresa
- Se decide **qué mejorar** y qué no
- Mejor administración → mejor **presupuesto** al año siguiente
> Narración: ISACA es un instituto que da prácticas para manejar la tecnología. COBIT es su marco de trabajo, con buenos lineamientos para el gobierno de T I. Permite calificar áreas de la empresa y decidir qué mejorar y qué no. Mientras mejor administración, mejor presupuesto se puede invertir al año siguiente.

### GDPR y el rol del SIEM
- Ley promovida por la **Unión Europea**
- Aplica a **cualquier sistema** que maneje datos de ciudadanos europeos
- Se nota en las **cookies** de los sitios web
- El **SIEM** es el cerebro: monitorea todo y saca reportes
- Esos reportes ayudan a la **auditoría** de los cuatro marcos
> Narración: G D P R es una ley promovida por la Unión Europea. Cualquier sistema que maneje datos de ciudadanos europeos debe seguir sus normas, y se nota en los avisos de cookies. El S I E M es el cerebro de la red: monitorea todo y saca reportes que ayudan a la auditoría de estos cuatro marcos.

### Quiz: ¿Qué marco protege los datos personales de pacientes de hospitales?
- a) PCI DSS
- b) COBIT
- c) HIPAA
- d) GDPR
**Correcta: c** — H I P A A protege los datos de pacientes.

### Quiz: El estándar de la industria de pagos para proteger tarjetas de crédito es:
- a) PCI DSS
- b) HIPAA
- c) COBIT
- d) ISO 27001
**Correcta: a** — Es P C I D S S, Payment Card Industry Data Security Standard.

### Quiz: Una empresa de Guatemala maneja datos de ciudadanos europeos. ¿Qué norma debe seguir?
- a) HIPAA
- b) COBIT
- c) PCI DSS
- d) GDPR
**Correcta: d** — G D P R aplica a cualquier sistema que maneje datos de ciudadanos europeos.

### Caso práctico
**Enunciado:** Una tienda en línea guarda números completos de tarjetas, vende a clientes en España y tiene un módulo de historial médico para su seguro de salud. La directiva quiere medir qué tan bien administra su T I para decidir presupuesto. ¿Qué marcos aplican?
**Solución:**
- Tarjetas completas visibles: **PCI DSS** (mostrar solo últimos 4)
- Clientes en España: **GDPR** (datos de europeos, cookies)
- Historial médico: **HIPAA** (aislar la arquitectura)
- Medir la gestión de T I: **COBIT** (calificar áreas)
- El **SIEM** ayuda a monitorear y generar reportes de auditoría

### Resumen para el examen
- **HIPAA**: pacientes
- **PCI DSS**: tarjetas de crédito
- **COBIT**: gobierno de T I (ISACA)
- **GDPR**: datos de europeos
- **SIEM**: monitoreo y reportes de auditoría
> Narración: Para llevar al examen: H I P A A protege pacientes, P C I D S S protege tarjetas, COBIT es el marco de gobierno de T I de ISACA, y G D P R protege datos de ciudadanos europeos. El S I E M monitorea y genera reportes para la auditoría.

## 05 - Seguridad del personal: contratación, acuerdos y despido
*Spec:* `specs/Análisis y Administración de Riesgos - 05 - Seguridad del personal: contratación, acuerdos y despido.json` · Fuente: diapositivas de clase

### Seguridad del personal
*Contratación, acuerdos laborales y despido*
<sub>Riesgos · Tema 5</sub>
> Narración: En este video vemos cómo la seguridad del personal reduce riesgos al contratar, al firmar acuerdos y al despedir a alguien.

### Por qué importa
- En Guatemala hay **delincuencia y lavado de dinero**
- Un chequeo de personal puede parecer normal, pero **reduce el riesgo**
- Los **estándares internacionales** son un must
- Incluso países de primer mundo a veces **no los aplican**
- Un puesto de riesgos exige **más verificación**
> Narración: La seguridad del personal importa porque en Guatemala hay delincuencia y lavado de dinero. Un chequeo de personal puede parecer normal, pero reduce el riesgo. Los estándares internacionales son un must, aunque incluso países de primer mundo a veces no los aplican, y un puesto de riesgos exige más verificación.

### Verificaciones al contratar
| Verificación | Qué se revisa |
|---|---|
| Referencias | Profesionales, laborales y personales |
| Datos | CV, empleos pasados, DPI de la persona |
| Otros registros | Banco, militares, servicio civil |
| Pruebas | Drogas, polígrafo, psicométricas |

*Nota:* Para un puesto de riesgos, los últimos trabajos deben tener relación con riesgos
> Narración: Al contratar se verifican referencias profesionales, laborales y personales. Se verifican los datos: el currículum, los empleos pasados y que el D P I pertenezca a la persona. También otros registros, como bancarios, militares o de servicio civil, y pruebas de drogas, polígrafo y psicométricas. Para un puesto de riesgos, los últimos trabajos deben tener relación con riesgos.

### Acuerdos de trabajo
**Cuándo se firman**
- Al **unirse** a la empresa
- Al ser **promovido** a un puesto más sensible
- Incluyen **NDA**
- Detallan **consecuencias**
**Qué especifican**
- Lo que **tú debes dar**
- Lo que **la empresa te dará**: prestaciones
- **NDA**: no irse a la competencia ni dentro de un radio
- Posibilidad de cambiar de trabajo
> Narración: Los acuerdos se firman al unirse a la empresa y cuando se promueve a un puesto más sensible. Incluyen el N D A y detallan las consecuencias. Especifican lo que tú debes dar y lo que la empresa te dará, como prestaciones. El N D A puede prohibir irse a la competencia, incluso dentro de cierto radio.

### Despido seguro
1. **Entrevista de salida**
2. **Devolver llaves, badges y material**
3. **Seguridad lo acompaña a la salida**
4. **Cambiar contraseñas y quitar accesos**
5. **Notificar a los compañeros**
> Narración: En un despido seguro se hace una entrevista de salida, crucial para saber lo que aqueja al empleado. Devuelve llaves, badges, permisos de parqueo y todo el material. Alguien de seguridad lo acompaña para salir del perímetro. Se cambian contraseñas y se quitan los accesos a sistemas, correos y archivos por completo. Y se notifica a los compañeros quién ya no es colaborador y quién es nuevo.

### Descripción de puesto
- Quita la **ambigüedad** y confusión de requisitos
- Define **tecnologías**, tiempo y experiencia requerida
- Incluye **bases legales**: qué acciones aplican si el trabajo está mal
- Indica penalidades por **trabajo negligente**
- Son guías: **evitan riesgos**
> Narración: Una buena descripción de puesto quita la ambigüedad: define tecnologías, tiempo y experiencia requerida. Incluye bases legales, es decir, a qué acciones está sujeto el empleado si el trabajo está mal, y las penalidades por trabajo negligente. Son guías porque con ellas evitamos riesgos.

### Quiz: ¿Cuál de estos NO es parte de un despido seguro?
- a) Devolver llaves y badges
- b) Quitar accesos a sistemas
- c) Dejarle sus contraseñas activas unos días
- d) Acompañarlo fuera del perímetro
**Correcta: c** — Las contraseñas deben deshabilitarse de inmediato.

### Quiz: Un acuerdo que impide al empleado irse con la competencia es un:
- a) SLA
- b) NDA
- c) DPI
- d) Baseline
**Correcta: b** — El N D A, acuerdo de confidencialidad, puede limitar competir o irse a la competencia.

### Quiz: Una descripción de puesto bien hecha sirve principalmente para:
- a) Eliminar la ambigüedad y los riesgos de requisitos
- b) Aumentar el salario
- c) Reemplazar la entrevista
- d) Evitar el NDA
**Correcta: a** — Quita la ambigüedad y confusión de los requisitos.

### Caso práctico
**Enunciado:** Un administrador de sistemas es despedido por la tarde. Al día siguiente se detecta que aún entra a los servidores con su usuario, y se descubre que se llevó su laptop corporativa y un badge. Se había ido a trabajar con la competencia. ¿Qué falló y qué se debió hacer?
**Solución:**
- Falló: **accesos sin revocar** el mismo día
- Falló: no se recuperaron **laptop ni badge**
- Debió: **deshabilitar usuario y contraseñas** al notificar
- Debió: **devolver material** y escolta de seguridad
- Debió: **NDA** firmado y entrevista de salida

### Resumen para el examen
- **Contratación**: referencias, datos, registros, pruebas
- **Acuerdos** y **NDA** al ingresar y al ser promovido
- **Despido**: devolver todo, quitar accesos, escolta
- **Descripción de puesto** sin ambigüedad
- Todo esto **evita riesgos**
> Narración: Para llevar al examen: al contratar se verifican referencias, datos, registros y pruebas. Los acuerdos y el N D A se firman al ingresar y al ser promovido. En el despido se devuelve todo, se quitan accesos y se escolta a la persona. Y la descripción de puesto sin ambigüedad evita riesgos.

## 06 - Roles, separación de funciones y rotación de puestos
*Spec:* `specs/Análisis y Administración de Riesgos - 06 - Roles, separación de funciones y rotación de puestos.json` · Fuente: diapositivas de clase

### Roles, separación de funciones y rotación de puestos
*Owner, custodian, user y controles de personal*
<sub>Riesgos · Tema 6</sub>
> Narración: En este video vemos los roles de seguridad de la información, la separación de funciones y la rotación de puestos, tres controles que reducen el riesgo de fraude y de depender de una sola persona.

### Roles de la información
| Rol | Quién es | Responsabilidad |
|---|---|---|
| Owner | Dueño de la información | Responsable último; clasifica y define quién accede |
| Custodian | Custodio técnico | Mantiene el activo funcional: backups y permisos |
| User | Usuario final | Usa el sistema siguiendo las políticas |

*Nota:* Con poco personal, una misma persona puede ser owner y custodian
> Narración: El owner es el dueño de la información. Es el responsable último de protegerla, clasifica los activos en niveles y define quién puede acceder. Puede tener responsabilidad monetaria si no cumple. El custodian es el custodio técnico: mantiene el activo funcional, hace backups regulares y restaura datos, y configura permisos y directorios. El user es el usuario final. Con poco personal, una misma persona puede ser owner y custodian.

### El custodian en acción
- Realiza **backups regulares** y restaura datos
- Verifica **directorios y permisos** de archivos
- Crea **usuarios** y asigna o **deniega permisos**
- Revisa **defectos** en las herramientas
- Mantiene los documentos clasificados en **infraestructura segura**
> Narración: El custodian realiza backups regulares y restaura datos cuando se necesita. Verifica que los directorios y los permisos de archivos estén bien implementados. Crea usuarios, asigna permisos específicos y los deniega en cualquier aplicación. Revisa defectos en las herramientas y mantiene los documentos clasificados en una infraestructura segura.

### Separación de funciones
**Tarea crítica → Persona A → Persona B → Resultado**
- **Tarea crítica**: Se divide
- **Persona A**: Inicia
- **Persona B**: Aprueba
- **Resultado**: Control cruzado
*Evita desperdicio, abuso de recursos y fraude*
> Narración: En la separación de funciones, una tarea crítica se divide entre varias personas. Una persona inicia, otra aprueba, y el resultado queda con un control cruzado. Así se evita el desperdicio, el abuso de recursos y el fraude. Esto reduce la dependencia de individuos y evita puntos únicos de falla, algo difícil en empresas pequeñas.

### Rotación de puestos
**Beneficios**
- Reduce desperdicio, abuso y **fraude**
- Reduce la **dependencia** de una sola persona
- Da **capacitación** y crecimiento
- Reduce **monotonía** y fatiga
**Requisitos**
- Requiere **separación de funciones** bien hecha
- Mueve personal clave a **otros puestos**
- El fraude es **más difícil** de ocultar
- Puede ser difícil en **empresas pequeñas**
> Narración: La rotación de puestos reduce el desperdicio, el abuso y el fraude, reduce la dependencia de una sola persona, da capacitación y crecimiento, y reduce la monotonía y la fatiga. Requiere una separación de funciones bien hecha, mueve al personal clave a otros puestos, hace más difícil ocultar el fraude, y puede ser difícil en empresas pequeñas.

### Quiz: ¿Quién es el responsable último de proteger la información y define quién puede acceder?
- a) Custodian
- b) User
- c) Auditor
- d) Owner
**Correcta: d** — El owner, dueño de la información, es el responsable último.

### Quiz: Hacer backups regulares y asignar permisos de archivos es responsabilidad del:
- a) Custodian
- b) Owner
- c) User
- d) Gerente general
**Correcta: a** — Son tareas técnicas del custodian.

### Quiz: La separación de funciones busca principalmente evitar:
- a) Rotación de personal
- b) Capacitación
- c) Fraude y dependencia de una sola persona
- d) Uso de estándares
**Correcta: c** — Reduce fraude, abuso y puntos únicos de falla.

### Caso práctico
**Enunciado:** En una pequeña empresa, una sola contadora crea proveedores, aprueba facturas y emite pagos. Nadie más revisa y nunca ha tomado vacaciones. Se descubre un pago a un proveedor falso. ¿Qué principios se violaron y qué se debe hacer?
**Solución:**
- Se violó la **separación de funciones**
- Una persona concentra **crear, aprobar y pagar**
- Punto único de falla: **dependencia individual**
- Aplicar **rotación de puestos** y vacaciones obligatorias
- Separar: quien crea proveedores ≠ quien aprueba ≠ quien paga

### Resumen para el examen
- **Owner**: dueño, responsable último
- **Custodian**: backups, permisos, infraestructura
- **User**: usuario final
- **Separación de funciones**: evita fraude
- **Rotación**: reduce dependencia y fraude
> Narración: Para llevar al examen: el owner es el responsable último, el custodian mantiene backups, permisos e infraestructura, y el user es el usuario final. La separación de funciones evita el fraude, y la rotación de puestos reduce la dependencia de una sola persona.

## 07 - Conceptos de riesgo: amenaza, vulnerabilidad, activo y protección
*Spec:* `specs/Análisis y Administración de Riesgos - 07 - Conceptos de riesgo: amenaza, vulnerabilidad, activo y protección.json` · Fuente: diapositivas de clase

### Conceptos de riesgo
*Amenaza, vulnerabilidad, activo y protección*
<sub>Riesgos · Tema 7</sub>
> Narración: En este video vemos los cuatro conceptos base del análisis de riesgos: activo, amenaza, vulnerabilidad y protección, y cómo se relacionan entre sí.

### Los cuatro conceptos
| Concepto | Definición |
|---|---|
| Activo | Recurso, proceso o sistema con valor |
| Amenaza | Circunstancia natural o humana con impacto adverso |
| Vulnerabilidad | Ausencia o debilidad de una protección |
| Protección | Contramedida que reduce el riesgo |

*Nota:* La protección reduce el riesgo, pero no lo lleva a cero
> Narración: Un activo es un recurso, proceso o sistema con valor para la organización. Una amenaza es cualquier circunstancia natural o hecha por el hombre que puede causar un impacto adverso. Una vulnerabilidad es la ausencia o debilidad de una protección. Y una protección es una contramedida que reduce el riesgo, pero no lo lleva a cero.

### Tipos de activos
**Tangibles**
- **Hardware**, RAM, CPU, servidores, UPS
- Patentes y software comprado
- Su valor se refleja en **costo y dinero**
**Intangibles**
- **Código**, programas, imagen pública
- Accesos y privacidad
- Valor = **ventaja competitiva**
> Narración: Los activos tangibles son hardware, memoria, procesadores, servidores y U P S, además de patentes y software. Su valor se refleja en el costo y el dinero. Los intangibles son el código, los programas, la imagen pública, los accesos y la privacidad. Su valor es la ventaja competitiva.

### Qué es un activo
**Recurso → Proceso → Producto → Sistema**
- **Recurso**: Hardware
- **Proceso**: Script o programa
- **Producto**: Conjunto de procesos
- **Sistema**: Todo lo engloba
*Cada uno es un activo distinto; si no tiene valor para la organización, no es activo*
> Narración: Un recurso es algo como hardware. Un proceso es un programa o script con entrada y salida. Un producto es un conjunto de procesos, y depende del sistema, que lo engloba todo. Cada uno es un activo distinto, y si algo no tiene valor para la organización, no es un activo.

### Amenazas
- **Naturales**: terremotos, huracanes, tormentas
- **Hechas por el hombre**: acceso no autorizado, errores, inyección de datos
- También: huelgas, disputas laborales, robos, **código malicioso**
- Mayor impacto en el activo = **mayor prioridad**
- Las amenazas **pueden mitigarse**
> Narración: Las amenazas pueden ser naturales, como terremotos, huracanes y tormentas, o hechas por el hombre, como acceso no autorizado, errores, inyección de datos, huelgas, disputas laborales, robos y código malicioso. Mientras mayor el impacto en el activo, mayor la prioridad. Y las amenazas pueden mitigarse.

### Vulnerabilidad y riesgo
- Prioridad de una vulnerabilidad: `costo del impacto · probabilidad · frecuencia` — Con eso se obtiene un score alto o bajo
- Riesgo: `Riesgo = Amenaza × Vulnerabilidad × Valor del activo` — Sin protección, el riesgo se dispara
> Narración: La prioridad de una vulnerabilidad depende del costo del impacto, la probabilidad y la frecuencia, y con eso se obtiene un score alto o bajo. El riesgo combina la amenaza, la vulnerabilidad y el valor del activo. Sin protección, el riesgo se dispara.

### Quiz: La ausencia o debilidad de una protección que permite que una amenaza se materialice es:
- a) Un activo
- b) Una vulnerabilidad
- c) Una contramedida
- d) Una política
**Correcta: b** — Esa es la definición de vulnerabilidad.

### Quiz: ¿Cuál es un ejemplo de activo intangible?
- a) Un servidor
- b) Una UPS
- c) La imagen pública de la empresa
- d) Una laptop
**Correcta: c** — La imagen pública es intangible: su valor es la ventaja competitiva.

### Quiz: Una contramedida que reduce el riesgo asociado a una amenaza es:
- a) Una protección
- b) Un activo
- c) Una vulnerabilidad
- d) Un incidente
**Correcta: a** — La protección reduce el riesgo, pero no lo elimina por completo.

### Caso práctico
**Enunciado:** Una clínica guarda sus expedientes en un servidor sin respaldo en una zona sísmica. Tiene un antivirus actualizado. Identifica activo, amenazas, vulnerabilidad y protección.
**Solución:**
- **Activo**: servidor y expedientes (tangible e intangible)
- **Amenazas**: terremoto (natural) y código malicioso (humana)
- **Vulnerabilidad**: no hay respaldo
- **Protección**: antivirus; cubre malware, no el terremoto
- **Riesgo alto**: sin protección contra la amenaza sísmica

### Resumen para el examen
- **Activo**: recurso, proceso o sistema con valor
- **Amenaza**: natural o humana, impacto adverso
- **Vulnerabilidad**: debilidad de protección
- **Protección**: reduce el riesgo, no a cero
- Tangible vs intangible
> Narración: Para llevar al examen: el activo tiene valor, la amenaza es natural o humana, la vulnerabilidad es una debilidad de protección, y la protección reduce el riesgo sin llevarlo a cero. Los activos pueden ser tangibles o intangibles.

## 08 - Valoración de activos e identificación y priorización de amenazas
*Spec:* `specs/Análisis y Administración de Riesgos - 08 - Valoración de activos e identificación y priorización de amenazas.json` · Fuente: diapositivas de clase

### Valoración de activos y priorización de amenazas
*De identificar el valor a decidir qué proteger primero*
<sub>Riesgos · Tema 8</sub>
> Narración: En este video vemos cómo se valoran los activos, cómo se identifican las amenazas y cómo se priorizan según su severidad, frecuencia y probabilidad.

### Base del manejo de riesgo
**Identificación → Análisis → Protección**
- **Identificación**: Activos y riesgos
- **Análisis**: Valor y amenazas
- **Protección**: Contramedidas
*El análisis inicial identifica riesgos mediante la evaluación de activos*
> Narración: El manejo de riesgo se basa en tres elementos. Primero la identificación de activos y riesgos. Luego el análisis, del valor y las amenazas. Y con base en el análisis se provee la protección. El análisis inicial identifica riesgos mediante la evaluación de activos.

### Valoración de activos
| Tipo de valor | Qué incluye | Dificultad |
|---|---|---|
| Inicial | Compra, licencias, desarrollo, mantenimiento, soporte | La más común |
| Organizacional | Costo de adquirir o recrear la información | Difícil; suele ser intangible |
| Externa pública | Patentes, código propietario, reputación | Muy difícil de medir |

*Nota:* Lo propietario no debe estar a la vista del público
> Narración: El valor inicial incluye compra, licencias, desarrollo, mantenimiento y soporte, y es la valoración más común. El valor organizacional es el costo de adquirir o recrear la información, y es difícil porque suele ser intangible. El valor externo o público incluye patentes, código propietario y reputación, y es muy difícil de medir. Estas cosas no deben estar a la vista del público.

### Para qué sirve valorar
- Identifica qué **riesgos son más altos**
- Permite un análisis de **costo-beneficio**
- Las decisiones de gestión se basan en este análisis
- Impacta la **adquisición de protecciones**
- Enfoque **cuantitativo** (software, probabilidades) o **cualitativo** (estimación por abstracción)
> Narración: Valorar los activos permite identificar qué riesgos son más altos y hacer un análisis de costo-beneficio. Las decisiones de gestión se basan en ese análisis, y afecta la adquisición de protecciones. El enfoque puede ser cuantitativo, con software y probabilidades, o cualitativo, con estimaciones por abstracción.

### Priorizar amenazas
1. **Elegir los activos prioritarios (top 3 o 5)**
2. **Definir las amenazas de cada uno**
3. **Identificar las consecuencias**
4. **Estimar frecuencia y probabilidad**
5. **Atender primero las de prioridad alta**
> Narración: Primero se eligen los activos prioritarios, el top tres o cinco según los recursos. Luego se definen sus amenazas y se identifican las consecuencias. Después se estima qué tan frecuente y qué tan probable es cada amenaza. Y se atienden primero las de prioridad alta; cuando se acaban, se pasa a las bajas. Se enfoca una por una.

### Tipos de amenazas
**Naturales**
- **Terremotos**
- **Huracanes**
- **Tormentas**
**Humanas**
- **Acceso no autorizado**
- **Errores** e inyección de datos
- **Huelgas**, disputas laborales, robos
- **Código malicioso**
> Narración: Las amenazas naturales son terremotos, huracanes y tormentas. Las humanas afectan la tecnología de los sistemas: acceso no autorizado, errores, inyección de datos, huelgas, disputas laborales, robos y código malicioso.

### Severidad, frecuencia y probabilidad
- ¿Qué tan **severa** será el impacto en el activo?
- ¿Qué tan **frecuente** es la amenaza?
- ¿Qué tan **probable** es que suceda o no?
- Primero **alta prioridad**, de **medianas para arriba**
- Poco probable y muy costosa: se **decide** si se atiende
> Narración: Se pregunta qué tan severa será la afectación al activo, qué tan frecuente es la amenaza y qué tan probable es que suceda. Se prioriza de medianas para arriba. Si una amenaza es poco probable pero muy costosa, se debe decidir si se atiende o no.

### Quiz: ¿Cuál es la valoración de activos más común?
- a) Externa pública
- b) Organizacional
- c) Inicial: compra, licencias, desarrollo y soporte
- d) Ninguna
**Correcta: c** — La valoración inicial incluye compra, licencias, desarrollo, mantenimiento y soporte.

### Quiz: El valor de patentes, código propietario y reputación corresponde a la valoración:
- a) Inicial
- b) Organizacional
- c) Cuantitativa
- d) Externa pública
**Correcta: d** — Es la valoración externa o pública, muy difícil de medir.

### Quiz: Una amenaza muy frecuente, muy probable y de alto impacto debe:
- a) Atenderse primero
- b) Ignorarse
- c) Atenderse al final
- d) Transferirse siempre
**Correcta: a** — Es de alta prioridad y se atiende primero.

### Caso práctico
**Enunciado:** Una empresa tiene tres amenazas: A) falla de servidor, frecuente, probable y de impacto alto; B) terremoto, raro, poco probable, impacto muy alto; C) error de captura, frecuente, probable, impacto bajo. Solo hay presupuesto para atender una ahora. ¿Cuál priorizas y por qué?
**Solución:**
- **A) Falla de servidor**: frecuencia, probabilidad e impacto altos
- B) Terremoto: impacto muy alto pero **poco probable**; se decide con costo-beneficio
- C) Error de captura: frecuente pero **impacto bajo**
- Se atiende A primero; luego B o C según el análisis
- Se enfoca **una por una**

### Resumen para el examen
- Identificación → análisis → protección
- Valor **inicial**, **organizacional**, **externa pública**
- Análisis **cuantitativo** vs **cualitativo**
- Priorizar: top 3-5 activos, severidad, frecuencia, probabilidad
- Amenazas **naturales** y **humanas**
> Narración: Para llevar al examen: el manejo de riesgo va de la identificación al análisis y a la protección. El valor de un activo puede ser inicial, organizacional o externo. El análisis puede ser cuantitativo o cualitativo. Se priorizan los activos principales según severidad, frecuencia y probabilidad. Y las amenazas son naturales o humanas.

## 09 - Análisis cualitativo vs cuantitativo y tratamiento del riesgo
*Spec:* `specs/Análisis y Administración de Riesgos - 09 - Análisis cualitativo vs cuantitativo y tratamiento del riesgo.json` · Fuente: diapositivas de clase

### Análisis cualitativo vs cuantitativo y tratamiento del riesgo
*SLE, ARO, ALE y las cuatro respuestas al riesgo*
<sub>Riesgos · Tema 9</sub>
> Narración: En este video comparamos el análisis cualitativo con el cuantitativo, calculamos la pérdida anual esperada, y vemos las cuatro formas de tratar un riesgo.

### Cualitativo vs cuantitativo
**Cualitativo**
- Usa **abstracción** y estimaciones
- Escalas: **alto, medio, bajo**
- Rápido y barato
- Subjetivo
**Cuantitativo**
- Usa **números y probabilidades**
- Resultado en **dinero**
- Requiere más datos y software
- Permite **costo-beneficio**
> Narración: El análisis cualitativo usa abstracción y estimaciones, con escalas de alto, medio y bajo. Es rápido y barato, pero subjetivo. El cuantitativo usa números y probabilidades, expresa el resultado en dinero, requiere más datos y software, y permite un análisis costo-beneficio.

### Análisis cuantitativo
- Pérdida por incidente (SLE): `SLE = Valor del activo × Factor de exposición` — Factor de exposición: % del activo que se pierde
- Pérdida anual esperada (ALE): `ALE = SLE × ARO` — ARO = tasa anual de ocurrencia
- Valor de una protección: `ALE antes − ALE después − costo anual` — Si es positivo, vale la pena
> Narración: La pérdida por incidente, S L E, es el valor del activo por el factor de exposición, el porcentaje que se pierde. La pérdida anual esperada, A L E, es el S L E por la tasa anual de ocurrencia, A R O. Y el valor de una protección es el A L E antes, menos el A L E después, menos el costo anual de la protección. Si es positivo, vale la pena.

### Tratamiento del riesgo
| Respuesta | Idea | Ejemplo |
|---|---|---|
| Reducción | Aplicar controles para bajar el riesgo | Cifrado, antivirus |
| Asignación | Transferir la pérdida a un tercero | Seguro |
| Evitación | Cambiar el paradigma y no exponerse | Dejar la actividad riesgosa |
| Aceptación | Asumir el riesgo si es poco probable | Riesgo bajo |

*Nota:* El riesgo residual nunca llega a cero
> Narración: La reducción aplica controles para bajar el riesgo, como cifrado o antivirus. La asignación transfiere la pérdida a un tercero, como una aseguradora, y nos permite enfocarnos en los riesgos que sí podemos defender. La evitación cambia el paradigma para no exponerse. Y la aceptación asume el riesgo cuando la probabilidad es baja. El riesgo residual nunca llega a cero.

### Costos y auditorías
- El costo se mide en **dinero**, ligado a **KPIs**
- Las **auditorías internas** ayudan a descubrir el ALE antes
- Otros costos: **operaciones normales**, asignación de recursos
- Recursos desperdiciados por **cambios**
- Costo de la **protección**, como el cifrado
> Narración: El costo se mide en dinero y se liga a indicadores clave, los K P I. Las auditorías internas ayudan a descubrir el A L E antes de aplicar una protección. También cuentan los costos de operaciones normales, la asignación de recursos, los recursos que se desperdician por cambios, y el costo de la protección, como el cifrado.

### Quiz: La fórmula ALE = SLE × ARO calcula:
- a) La probabilidad
- b) La pérdida anual esperada
- c) El costo del seguro
- d) El factor de exposición
**Correcta: b** — El A L E es la pérdida anual esperada.

### Quiz: Contratar un seguro para transferir la pérdida potencial es:
- a) Reducción
- b) Aceptación
- c) Asignación
- d) Evitación
**Correcta: c** — Transferir a un tercero es asignación.

### Quiz: El análisis que usa estimaciones con escalas alto, medio y bajo es:
- a) Cuantitativo
- b) Probabilístico
- c) Financiero
- d) Cualitativo
**Correcta: d** — Es el análisis cualitativo.

### Caso práctico
**Enunciado:** Un servidor vale Q100,000. Si falla se pierde el 40% de su valor, y falla en promedio una vez cada dos años. Una protección cuesta Q8,000 al año y baja la ocurrencia a una vez cada diez años. ¿Conviene la protección?
**Solución:**
- **SLE** = 100,000 × 0.40 = **Q40,000**
- **ALE antes** = 40,000 × 0.5 = **Q20,000**
- **ALE después** = 40,000 × 0.1 = **Q4,000**
- Valor = 20,000 − 4,000 − 8,000 = **Q8,000**
- Positivo: **sí conviene** la protección

### Resumen para el examen
- **Cualitativo**: estimación; **cuantitativo**: dinero
- **SLE** = valor × factor de exposición
- **ALE** = SLE × ARO
- Reducción, asignación, evitación, aceptación
- Protección vale si **ALE antes − después − costo > 0**
> Narración: Para llevar al examen: el análisis cualitativo estima y el cuantitativo usa dinero. El S L E es el valor por el factor de exposición, y el A L E es el S L E por el A R O. Las respuestas al riesgo son reducción, asignación, evitación y aceptación. Y una protección vale la pena si el A L E antes menos el A L E después menos su costo es positivo.


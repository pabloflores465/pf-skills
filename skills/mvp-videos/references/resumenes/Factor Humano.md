<!-- hash: 46f8395e397c -->
# Factor Humano — resumen

## 01 - Persona, dignidad y la empresa como comunidad (fuente: conocimiento general)
**Conceptos clave**
- Persona: ser racional y libre, con inteligencia y voluntad; sujeto, no simple recurso; individual y social.
- Dignidad: valor inherente y esencial (no accidental: no depende de riqueza, salud o cargo); se respeta en trabajadores, empleadores, clientes y proveedores.
- La cuidan: igualdad de acceso sin discriminación, seguridad (vida e integridad), trato respetuoso libre de acoso, libertad de trabajar. La ofenden: tratos humillantes o discriminatorios, violencia, discriminación salarial o de condiciones, falta de seguridad, acoso.
- La dignidad del trabajo reside en la persona, no en el tipo de trabajo. Buen trabajo integra salario, horario y relaciones; primer requisito del Decálogo del Buen Trabajo: cuidar la dignidad.
- Empresa = comunidad de personas (convive hasta 3/4 de su tiempo); participación y colaboración, intereses comunes; la productividad sube salarios reales y utilidades.
- Información sincera y recíproca → confianza → solidaridad; el líder busca el bien común y se informa de la realidad.

**Reglas aplicables a un producto de software**
- No discriminar por atributos personales en reglas de negocio que asignen salario, acceso o condiciones: mismo puesto, misma regla.
- Definir un protocolo de seguridad para equipos operativos (p. ej. soporte) antes de ponerlos a operar.
- Comunicar decisiones y criterios (p. ej. salariales) de forma transparente al equipo.

**Artefactos sugeridos**
- Análisis de caso: tabla situación → principio de dignidad vulnerado → propuesta.

## 02 - Evolución del factor humano y funciones del departamento (fuente: conocimiento general)
**Conceptos clave**
- Evolución: administración de personal → administración de RR. HH. → gerencia de RR. HH. (años 80) → talento y capital humano → capital intelectual.
- Administración de personal: reactiva («post mortem»), rutinaria y burocrática (pago, disciplina, ausentismo), sin visión estratégica, imagen de «policía». Gerencia de RR. HH.: estratégica, planifica, selecciona, capacita, motiva, atiende clima, comunicación y participación.
- 7 funciones: empleo (planificar, reclutar, seleccionar, incorporar); administración de personal (contratos, nómina, vacaciones, permisos, control horario); relaciones laborales (conflictos, negociación, igualdad, seguridad); retribución (salarios, incentivos, evaluación del desempeño); clima laboral (encuestas de satisfacción); disciplinaria (amonestaciones, sanciones, despidos); desarrollo (formación continua, plan de carrera, análisis de resultados).
- Un software de RR. HH. automatiza el «papeleo» y la gestión de candidatos. Clima positivo aumenta productividad.

**Reglas aplicables a un producto de software**
- Si el producto gestiona personal, cubrir como módulos las 7 funciones o declarar explícitamente cuáles quedan fuera del alcance.
- Automatizar la gestión administrativa (contratos, nómina, vacaciones, permisos, control horario) y la gestión de candidatos.
- Incluir medición periódica de clima laboral mediante encuestas.

**Artefactos sugeridos**
- Tabla de las 7 funciones con lo que incluye cada una; diagnóstico de etapa evolutiva de una empresa.

## 03 - Integración de personal, planeación, reclutamiento y selección (fuente: conocimiento general)
**Conceptos clave**
- Proceso: planeación → perfil (diseño y descripción del puesto) → reclutar → seleccionar → inducción; después evaluación y capacitación.
- Reclutamiento = atraer (fuentes internas/externas, en línea) → grupo de candidatos. Selección = elegir (pruebas y entrevista, comparación con el perfil) → persona seleccionada.
- Hard skills: técnicas y medibles (programar, configurar redes). Soft skills: interpersonales (comunicación, liderazgo, trabajo en equipo).
- Entrevista STAR: Situación, Tarea, Acción, Resultado.
- 5 C del riesgo de talento (KPMG, contexto COVID-19): capacidades de la fuerza de trabajo, costo, conectividad, capacidad requerida, cumplimiento.

**Reglas aplicables a un producto de software**
- Modelar el flujo de contratación con estados ordenados: planeación → perfil → reclutamiento → selección → inducción.
- Distinguir en el modelo de datos el grupo de candidatos (reclutamiento) del candidato elegido (selección), y comparar candidatos contra el perfil del puesto.
- Registrar en el perfil del puesto hard skills y soft skills por separado.

**Artefactos sugeridos**
- Diagrama del proceso de integración; perfil de puesto con hard/soft skills; pregunta de entrevista STAR; tabla de las 5 C.

## 04 - Contratación, leyes laborales e inducción (fuente: conocimiento general)
**Conceptos clave**
- Contrato de trabajo: puesto, salario, jornada; cumple el Código de Trabajo. Tipos: tiempo indefinido, plazo fijo, tiempo parcial (Decreto 89-2019, Convenio 175 de la OIT).
- Políticas de personal: reglas internas que complementan la ley sin contradecirla; se comunican en la inducción.
- Prestaciones Guatemala (verificar vigencia): aguinaldo = 1 salario (diciembre-enero); bono 14 = 1 salario (julio); vacaciones 15 días hábiles tras 1 año continuo; IGSS laboral 4.83 % y patronal 10.67 %; indemnización = 1 mes por año si despido injustificado; jornada diurna 8 h diarias / 48 semanales; horas extra +50 %. Proporcional si no completó el año.
- Ejemplo: salario Q6,000, 3 años → indemnización Q18,000; IGSS laboral Q289.80; patronal Q640.20.
- Inducción: bienvenida (cultura, misión, visión, valores), manual, equipo y herramientas; sirve en remoto; reduce rotación temprana.
- KPIs: rotación = salidas / promedio de empleados × 100; ausentismo = ausencia / programado; tiempo de contratación = días de vacante a incorporación; clima = encuesta.

**Reglas aplicables a un producto de software**
- Parametrizar porcentajes y montos legales (IGSS 4.83 % / 10.67 %, recargo de horas extra 50 %, días de vacaciones) en configuración, no fijos en el código, porque cambian con la ley.
- Calcular aguinaldo y bono 14 como 1 salario mensual, prorrateado si no se completó el periodo.
- Calcular indemnización como salario × años de servicio solo en despido injustificado.
- Validar que la jornada diurna no exceda 8 h diarias / 48 semanales y marcar el excedente como horas extra.
- Implementar los KPIs con las fórmulas exactas del curso (rotación, ausentismo, tiempo de contratación) y probarlos con el caso 100 empleados / 10 salidas = 10 %.

**Artefactos sugeridos**
- Tabla de prestaciones; cálculo de liquidación (aguinaldo, bono 14, indemnización, IGSS); fórmulas de KPIs con pruebas.

## 05 - Liderazgo, motivación y supervisión (fuente: conocimiento general)
**Conceptos clave**
- Gestor planifica y administra; jefe manda por autoridad del cargo; líder influye e inspira. Líder efectivo usa bien recursos; responsable rinde cuentas.
- Estilos: autocrático, democrático, laissez-faire, transformacional, situacional; ninguno es mejor en todos los casos.
- Motivación intrínseca (logro, interés, sentido) vs extrínseca (salario, premios, reconocimiento). Teorías: Maslow (5 necesidades), Herzberg (higiénicos y motivadores), McClelland (logro, poder, afiliación), Vroom (expectativas).
- Supervisión = «mirar desde lo alto»: inspeccionar lo delegado conforme al plan y apoyar; mejora productividad, rentabilidad y desarrollo. Características: sociológica, cooperativa, creadora, técnica y científica, productiva.

**Reglas aplicables a un producto de software**
- Hacer explícitos los criterios de revisión del trabajo (p. ej. de tickets) y dar retroalimentación en privado.
- Incluir mecanismos de reconocimiento de logros además de control.

**Artefactos sugeridos**
- Tabla gestor/jefe/líder y de estilos; análisis de caso con factores higiénicos y motivadores.

## 06 - Desempeño, capacitación y nuevas capacidades digitales (fuente: conocimiento general)
**Conceptos clave**
- Evaluación del desempeño: cumplimiento de objetivos y competencias; base para capacitación, desarrollo y compensación.
- 360°: jefe, pares, subordinados, clientes y autoevaluación; visión completa y menos sesgada.
- Ciclo: evaluar → diagnóstico de necesidades → plan de capacitación → ejecutar (cursos, práctica, mentoría) → plan de carrera; continuo.
- Upskilling = mejorar en el rol actual; reskilling = habilidades para un nuevo rol; responsabilidad compartida empresa-empleado.
- WEF: cuarta revolución industrial (IoT, big data, IA, robótica); hoy 71 % de procesos por personas; en 2025 la tecnología haría 52 % (personas 48 %).
- Habilidades clave: resolución de problemas, creatividad, soft skills, tecnológicas.

**Reglas aplicables a un producto de software**
- Si se evalúa desempeño, admitir las cinco fuentes de la 360° (jefe, pares, subordinados, clientes, autoevaluación).
- Vincular cada brecha detectada a un plan de capacitación y volver a medir tras ejecutarlo.

**Artefactos sugeridos**
- Diagrama del ciclo evaluación → carrera; plan de capacitación; cálculo 100 − 52 = 48 %.

## 07 - Trabajo en equipo, comunicación, poder y autoridad (fuente: conocimiento general)
**Conceptos clave**
- Grupo: comparte información, objetivos y resultados individuales (suma). Equipo: habilidades complementarias, responsabilidad compartida, objetivo común (sinergia).
- Equipo de alto desempeño (confianza, metas claras, apoyo mutuo); autodirigido (decide cómo y quién); empowerment (autoridad, recursos y responsabilidad); líder facilita y quita obstáculos.
- Comunicación formal/informal, vertical (descendente/ascendente)/horizontal; asertiva: claridad y respeto, ni pasiva ni agresiva, escucha activa.
- Autoridad: derecho formal por el cargo, con límite de funciones. Poder: capacidad de influir, puede existir sin cargo; fuentes: legítimo, recompensa, coerción, experto, referente.

**Reglas aplicables a un producto de software**
- Definir para el equipo de desarrollo un objetivo común y responsabilidad compartida sobre el resultado, con reuniones breves de coordinación.
- Delegar al equipo las decisiones sobre cómo organizar el trabajo (empowerment).

**Artefactos sugeridos**
- Tabla grupo vs equipo; análisis de fuentes de poder en un caso.

## 08 - Trabajo bien hecho, cultura organizacional y ética en las decisiones (fuente: conocimiento general)
**Conceptos clave**
- Obra bien hecha: excelencia, sentido, orden y detalle, beneficia a otros; el trabajo es medio de perfeccionamiento, no fin.
- Equilibrio trabajo-familia: planificar, límites de horario, flexibilidad y remoto bien gestionado, productividad personal.
- Cultura: misión, visión, valores («ADN»); la crea el fundador; se transmite con inducción, ejemplo, historias y reconocimientos.
- Decisión: problema → alternativas → evaluar (costos, beneficios, valores) → decidir y comunicar → revisar. Contrastar la percepción con datos. Ética = valores antes que intereses económicos particulares.

**Reglas aplicables a un producto de software**
- No lanzar una versión con un defecto de seguridad conocido para cumplir una fecha; evaluar alternativas (retrasar, parchar, negociar plazo).
- Documentar las decisiones relevantes con alternativas, evaluación y revisión posterior de resultados.
- Evitar jornadas nocturnas sostenidas como plan de entrega (riesgo de agotamiento y rotación).

**Artefactos sugeridos**
- Diagrama del proceso de decisión ética; declaración de misión, visión y valores.

## Aplicación al MVP
El curso trata gestión de personas, no ingeniería de software; aplica solo si el MVP gestiona personal o como norma del equipo. Prioridades:
1. No liberar con defectos de seguridad conocidos; registrar la decisión y las alternativas evaluadas (video 08).
2. Si hay nómina o RR. HH.: parametrizar tasas legales de Guatemala (IGSS 4.83 %/10.67 %, horas extra +50 %, 15 días de vacaciones) y verificarlas con la ley vigente (video 04).
3. Calcular aguinaldo, bono 14 e indemnización con las reglas del curso y pruebas con el caso Q6,000 × 3 años = Q18,000 (video 04).
4. Implementar KPIs de personas con las fórmulas exactas: rotación, ausentismo, tiempo de contratación (video 04).
5. Modelar el flujo de contratación planeación → perfil → reclutamiento → selección → inducción, con hard/soft skills en el perfil (video 03).
6. Aplicar reglas sin discriminación: mismo puesto, mismas condiciones salariales (video 01).
7. Ofrecer encuestas de clima laboral y evaluación 360° si el alcance incluye desempeño (videos 02 y 06).
8. Para el equipo del MVP: objetivo común, criterios de revisión explícitos y feedback privado (videos 05 y 07).

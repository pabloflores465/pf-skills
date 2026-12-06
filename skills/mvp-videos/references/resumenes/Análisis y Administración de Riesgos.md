<!-- hash: 1d7926e023c0 -->
# Análisis y Administración de Riesgos (resumen)

## 01 - Introducción: gobernanza como administración de riesgos y CIA
**Conceptos clave**
- Gobernanza = administración de riesgos; todos los sistemas están sujetos a riesgo.
- DBIR (Verizon): incidente = evento que compromete un activo (puede no exponer datos); brecha (breach) = datos efectivamente expuestos.
- Tríada CIA: confidencialidad (solo ve quien debe; cifrado, control de acceso), integridad (datos reales; hashes, firmas, auditoría), disponibilidad (accesible cuando se necesita). Cada control protege al menos un pilar.
- Nueves: 99 % ≈ 3.65 días/año; 99.9 % ≈ 8.76 h; 99.99 % ≈ 52.6 min; 99.999 % ≈ 5.26 min (objetivo clásico).
- 2 días caído al año ≈ 99.5 %.

**Reglas aplicables al producto**
- Mostrar a cada usuario solo los datos requeridos según su sensibilidad, con control de acceso por rol.
- Cifrar los datos sensibles.
- Proteger la integridad con hashes o firmas y registrar en bitácora de auditoría toda modificación de datos críticos.
- Fijar un objetivo de disponibilidad en nueves y traducirlo a minutos de caída permitidos al año.
- Mantener respaldos y un plan de recuperación (ransomware).
- Distinguir en el registro de seguridad entre incidentes y brechas.

**Artefactos sugeridos**
- Tabla de nueves vs caída máxima anual.
- Matriz de controles por pilar CIA.
- Análisis de caso (qué pilar falló y qué control falta).

## 02 - Gobernanza: misión, metas, objetivos y tipos de políticas
**Conceptos clave**
- Misión → meta → objetivos medibles → políticas → estándares.
- RSE mejora el boca a boca (WOM).
- Tipos de políticas: senior (gerencias, responsabilidad legal), regulatory (leyes e industria, obligatoria, con auditores), advisory (recomendación, sin consecuencias), informative (solo informa).
- Las políticas cambian con la empresa; de un estándar extenso se siguen solo los lineamientos que apliquen al giro del negocio.

**Reglas aplicables al producto**
- Definir objetivos medibles derivados de la misión y la meta del producto.
- Clasificar cada política del producto como senior, regulatory, advisory o informative.
- Tratar como obligatorios y auditables los requisitos regulatorios (ej. ley de protección de datos).
- Redactar las reglas obligatorias con «debe»; las recomendaciones («se recomienda contraseñas de 12 caracteres») son advisory y no se imponen.

**Artefactos sugeridos**
- Cadena misión → meta → objetivos.
- Tabla de clasificación de políticas.

## 03 - Estándares, baselines, guías, procedimientos y SLA
**Conceptos clave**
- Jerarquía: política (qué, reglas generales) → estándar (obligatorio, ej. ISO) → baseline (mínimo, prerrequisito) → guía (recomendada, no obligatoria) → procedimiento (pasos, obligatorio; «algoritmo»).
- SLA: acuerdo proveedor de TI–cliente; administra a terceros; define desempeño y tiempos de reacción mínimos.
- Métricas de ejemplo: disponibilidad 99.9 % mensual, respuesta a incidente crítico ≤ 1 h, resolución ≤ 8 h, penalización (crédito) si se incumple.

**Reglas aplicables al producto**
- Firmar con cada proveedor (hosting) un SLA con disponibilidad, tiempo de respuesta, tiempo de resolución y penalización medibles.
- Definir una baseline de configuración mínima para cada servidor.
- Documentar procedimientos paso a paso para operaciones críticas (ej. restaurar el servidor).
- Separar lo obligatorio (estándares, procedimientos) de lo recomendado (guías).

**Artefactos sugeridos**
- Tabla de métricas del SLA.
- Procedimiento de restauración.
- Documento de baseline.

## 04 - Estándares internacionales y cumplimiento: HIPAA, PCI DSS, COBIT, GDPR
**Conceptos clave**
- HIPAA (ley de EE. UU.): datos de pacientes; corregir información incorrecta, aislar la arquitectura, capacitar, controlar la divulgación.
- PCI DSS: tarjetas de crédito; mostrar solo los últimos 4 dígitos; proteger datos almacenados y en tránsito.
- COBIT (ISACA): marco de gobierno de TI; califica áreas para decidir qué mejorar.
- GDPR (UE): aplica a cualquier sistema con datos de ciudadanos europeos; avisos de cookies.
- SIEM: monitorea todo y genera reportes para auditoría de los cuatro marcos.

**Reglas aplicables al producto**
- Nunca mostrar el número completo de tarjeta: enmascarar salvo los últimos 4 dígitos.
- Cifrar datos de tarjeta almacenados y en tránsito.
- Aislar en infraestructura independiente los datos de salud; no mezclarlos con datos normales.
- Si hay usuarios europeos, cumplir GDPR, incluido el aviso de cookies.
- Centralizar el monitoreo y los reportes de auditoría (SIEM).

**Artefactos sugeridos**
- Tabla de marcos aplicables por tipo de dato del producto.

## 05 - Seguridad del personal: contratación, acuerdos y despido
**Conceptos clave**
- Contratación: referencias, datos (CV, empleos, DPI), registros (banco, militares, servicio civil), pruebas (drogas, polígrafo, psicométricas).
- Acuerdos y NDA al ingresar y al ser promovido a un puesto más sensible.
- Despido seguro: entrevista de salida, devolución de llaves/badges/material, escolta, cambiar contraseñas y quitar accesos, notificar a compañeros.
- Descripción de puesto sin ambigüedad: tecnologías, experiencia, bases legales, penalidades.

**Reglas aplicables al producto**
- Revocar todos los accesos (usuarios, contraseñas, correo, archivos) de un usuario dado de baja el mismo día, de inmediato.
- Permitir deshabilitar una cuenta en el momento de la notificación, sin dejar sesiones activas.

**Artefactos sugeridos**
- Checklist de despido seguro (offboarding).

## 06 - Roles, separación de funciones y rotación de puestos
**Conceptos clave**
- Owner: dueño, responsable último, clasifica activos y define quién accede.
- Custodian: backups regulares y restauración, permisos y directorios, crear usuarios y asignar/denegar permisos, infraestructura segura.
- User: usuario final que sigue las políticas.
- Separación de funciones: una persona inicia, otra aprueba (control cruzado); evita fraude y puntos únicos de falla.
- Rotación de puestos y vacaciones obligatorias: reducen fraude y dependencia.

**Reglas aplicables al producto**
- Asignar un owner a cada conjunto de datos que defina quién accede.
- Implementar separación de funciones en operaciones críticas: quien crea ≠ quien aprueba ≠ quien paga.
- Impedir que un mismo usuario inicie y apruebe la misma transacción crítica.
- Ejecutar backups regulares y verificar la restauración.
- Gestionar la creación de usuarios y la asignación o denegación de permisos de forma explícita.

**Artefactos sugeridos**
- Matriz de roles owner/custodian/user.
- Flujo de doble control (inicia/aprueba).

## 07 - Conceptos de riesgo: amenaza, vulnerabilidad, activo y protección
**Conceptos clave**
- Activo (recurso, proceso o sistema con valor), amenaza (natural o humana), vulnerabilidad (ausencia o debilidad de protección), protección (reduce el riesgo, no a cero).
- Tangibles (hardware, servidores, UPS, patentes) vs intangibles (código, imagen pública, accesos, privacidad).
- Recurso → proceso → producto → sistema: cada uno es un activo; sin valor no es activo.
- Amenazas humanas: acceso no autorizado, errores, inyección de datos, robos, código malicioso.
- Prioridad de vulnerabilidad = costo del impacto · probabilidad · frecuencia.
- Riesgo = amenaza × vulnerabilidad × valor del activo.

**Reglas aplicables al producto**
- Inventariar los activos del producto (servidores, código, datos, accesos) y su valor.
- Proteger contra inyección de datos y acceso no autorizado.
- Asociar a cada amenaza la protección que la cubre y detectar amenazas sin protección (ej. antivirus no cubre pérdida física: exigir respaldo).

**Artefactos sugeridos**
- Tabla activo / amenaza / vulnerabilidad / protección.
- Score de prioridad de vulnerabilidades.

## 08 - Valoración de activos e identificación y priorización de amenazas
**Conceptos clave**
- Identificación → análisis → protección.
- Valoración: inicial (compra, licencias, desarrollo, mantenimiento, soporte; la más común), organizacional (adquirir o recrear la información), externa pública (patentes, código propietario, reputación).
- Enfoque cuantitativo (software, probabilidades) o cualitativo (estimación).
- Priorizar: top 3–5 activos → amenazas → consecuencias → frecuencia y probabilidad → atender alta prioridad primero, de medianas para arriba; una por una.
- Poco probable y muy costosa: decidir con costo-beneficio.

**Reglas aplicables al producto**
- Mantener fuera de la vista pública el código propietario y la información confidencial.
- Priorizar mitigaciones por severidad, frecuencia y probabilidad, atendiendo primero las altas.
- Limitar el análisis inicial a los 3–5 activos prioritarios.

**Artefactos sugeridos**
- Tabla de valoración de activos.
- Tabla de priorización de amenazas (severidad, frecuencia, probabilidad).

## 09 - Análisis cualitativo vs cuantitativo y tratamiento del riesgo
**Conceptos clave**
- Cualitativo: alto/medio/bajo, rápido, subjetivo; cuantitativo: dinero, requiere datos, permite costo-beneficio.
- SLE = valor del activo × factor de exposición; ALE = SLE × ARO.
- Valor de una protección = ALE antes − ALE después − costo anual; si > 0, conviene.
- Ejemplo: Q100,000 × 0.40 = Q40,000; ALE 20,000 → 4,000; 20,000 − 4,000 − 8,000 = Q8,000 → conviene.
- Tratamiento: reducción (cifrado, antivirus), asignación (seguro), evitación, aceptación. El riesgo residual nunca llega a cero.
- Costos ligados a KPIs; auditorías internas ayudan a descubrir el ALE.

**Reglas aplicables al producto**
- Asignar a cada riesgo registrado una de las cuatro respuestas: reducir, asignar, evitar o aceptar.
- Adoptar una protección solo si ALE antes − ALE después − costo anual > 0.
- Documentar el riesgo residual aceptado.

**Artefactos sugeridos**
- Cálculo SLE / ALE / valor de la protección.
- Matriz de tratamiento del riesgo.

## Aplicación al MVP
1. Aplicar control de acceso por rol y mostrar solo los datos necesarios (confidencialidad).
2. Registrar en bitácora de auditoría toda modificación de datos críticos y proteger la integridad con hashes o firmas.
3. Fijar un objetivo de disponibilidad (ej. 99.9 % ≈ 8.76 h/año) y respaldarlo con backups verificados y plan de recuperación.
4. Separar funciones en operaciones críticas: quien inicia no puede aprobar.
5. Revocar de inmediato todos los accesos y sesiones de un usuario dado de baja.
6. Si se procesan tarjetas, enmascarar todo excepto los últimos 4 dígitos y cifrar en reposo y en tránsito (PCI DSS); si hay usuarios europeos, cumplir GDPR.
7. Mantener un registro de riesgos (activo, amenaza, vulnerabilidad, protección) priorizado por severidad, frecuencia y probabilidad.
8. Justificar cada control con ALE antes − ALE después − costo > 0 y asignar una respuesta (reducir, asignar, evitar, aceptar).
9. Exigir SLA con métricas y penalización a los proveedores de hosting.

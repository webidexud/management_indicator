"""
Seed: carga las 8 áreas y 46 indicadores del Informe Ejecutivo OFEX-IDEXUD.
Se ejecuta en cada arranque; es idempotente (no duplica si ya existen).
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))

from app.db.database import SessionLocal, engine
from app.models.models import Area, Indicador, TipoMedicion

SEED = [
    {
        "nombre": "Área Financiera",
        "color_hex": "#0F6E56",
        "orden": 1,
        "indicadores": [
            {
                "nombre": "% cartera > 90 días",
                "descripcion": "Mide la proporción de la cartera total que lleva más de 90 días sin ser cancelada por las entidades contratantes. Un valor elevado representa un riesgo directo de liquidez para los proyectos en ejecución y puede generar alertas o bloqueos por parte de aseguradoras. La meta es reducir este porcentaje mediante depuración activa y recuperación de cartera vencida.",
                "meta": "Reducción progresiva; depuración mínima del 5% de cartera vencida.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 1,
            },
            {
                "nombre": "% conciliaciones realizadas vs programadas",
                "descripcion": "Indica qué porcentaje de las conciliaciones contables programadas en el período se llevaron a cabo efectivamente. Las conciliaciones son un control interno clave para garantizar la fiabilidad de la información financiera y evitar hallazgos por inconsistencias en saldos.",
                "meta": "100% de las conciliaciones programadas ejecutadas en el período.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 2,
            },
            {
                "nombre": "% informes financieros mensuales enviados oportunamente",
                "descripcion": "Evalúa el cumplimiento en la entrega oportuna de los reportes financieros periódicos a las entidades contratantes. La oportunidad en el envío es un compromiso contractual y normativo; su incumplimiento puede generar observaciones, sanciones o deterioro de la relación institucional.",
                "meta": "100% de los informes enviados dentro del plazo establecido.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 3,
            },
        ],
    },
    {
        "nombre": "Área TI",
        "color_hex": "#534AB7",
        "orden": 2,
        "indicadores": [
            {
                "nombre": "% soluciones tecnológicas en producción vs planificado",
                "descripcion": "Mide el avance real del ecosistema tecnológico frente al plan de desarrollo aprobado. Incluye microservicios, el Sistema de Inventario v4, el Dashboard Gerencial SIEXUD, el SSO (Keycloak), los pipelines CI/CD y demás soluciones comprometidas.",
                "meta": "100% de las soluciones planificadas en producción al cierre del período.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 1,
            },
            {
                "nombre": "Disponibilidad de infraestructura (% uptime mensual)",
                "descripcion": "Registra el porcentaje de tiempo en que la infraestructura tecnológica (servidores, plataformas y servicios críticos) estuvo disponible y operativa durante el mes. Una disponibilidad inferior al umbral impacta la continuidad operativa de todos los procesos misionales.",
                "meta": "Superior al 98% de uptime mensual.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 2,
            },
            {
                "nombre": "N° incidentes críticos abiertos vs cerrados",
                "descripcion": "Controla la cantidad de incidentes de alta severidad que han sido reportados y los que han sido resueltos formalmente. Un incidente crítico sin cerrar representa un riesgo operativo activo. La meta es mantener en cero los incidentes críticos abiertos al cierre de cada período.",
                "meta": "0 incidentes críticos abiertos al cierre del período.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 3,
            },
            {
                "nombre": "% cumplimiento plan de backups automatizados",
                "descripcion": "Evalúa qué porcentaje del plan de respaldo de información (estrategia 3-2-1) fue ejecutado según lo programado. La falta de backups automáticos constituye un riesgo crítico de pérdida de información institucional ante fallos o incidentes de seguridad.",
                "meta": "100% del plan de backups ejecutado y verificado periódicamente.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 4,
            },
            {
                "nombre": "N° cursos LMS implementados y activos",
                "descripcion": "Contabiliza los cursos virtuales desarrollados, cargados y activos en la plataforma LMS. Mide el avance de la oferta académica digital y está ligado a la transferencia tecnológica y al reporte de datos en sistemas universitarios como SNIES.",
                "meta": "Entre 10 y 12 cursos virtuales implementados y activos en el período.",
                "frecuencia": "Por período académico",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 5,
            },
        ],
    },
    {
        "nombre": "Área PMO",
        "color_hex": "#BA7517",
        "orden": 3,
        "indicadores": [
            {
                "nombre": "N° licitaciones presentadas / mes",
                "descripcion": "Registra el número de procesos licitatorios en los que la oficina participó formalmente durante el mes. La participación activa en licitaciones (principalmente SECOP II) es la principal fuente de nuevos proyectos y contratos.",
                "meta": "Mínimo 2 licitaciones presentadas por mes.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 1,
            },
            {
                "nombre": "% uso obligatorio de formatos",
                "descripcion": "Mide la adopción del formato único de seguimiento de proyectos por parte de todos los profesionales y coordinadores obligados a utilizarlo. La estandarización documental es la base del modelo PMO.",
                "meta": "100% de los proyectos activos con formato diligenciado.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 2,
            },
            {
                "nombre": "% proyectos con seguimiento mensual",
                "descripcion": "Indica qué proporción de los proyectos activos cuenta con el reporte de seguimiento mensual obligatorio debidamente diligenciado. Este indicador es el pilar del control PMO y alimenta directamente el Dashboard Gerencial.",
                "meta": "100% de los proyectos activos con seguimiento mensual documentado.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 3,
            },
            {
                "nombre": "N° modificaciones devueltas por incumplimiento",
                "descripcion": "Cuantifica las solicitudes de modificación presupuestal o contractual que fueron rechazadas por no cumplir con los requisitos establecidos. Un número elevado refleja desconocimiento de los procesos o falta de disciplina documental.",
                "meta": "Tendencia decreciente; meta de largo plazo: cero devoluciones.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 4,
            },
            {
                "nombre": "N° visitas institucionales realizadas",
                "descripcion": "Contabiliza las visitas de relacionamiento estratégico realizadas a entidades públicas, privadas o académicas con potencial de contratación. Son la principal herramienta de desarrollo de mercado y de actualización del listado estratégico de entidades.",
                "meta": "Cumplimiento del cronograma de visitas planificadas.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 5,
            },
            {
                "nombre": "% avance implementación PMO",
                "descripcion": "Indicador compuesto que refleja el nivel de madurez alcanzado en la implementación del modelo PMO bajo sus tres pilares: Comercial, Propuestas y Seguimiento. Considera la formalización de resoluciones, adopción de herramientas, formación del equipo y operación del dashboard.",
                "meta": "Avance progresivo hasta alcanzar la implementación completa del modelo.",
                "frecuencia": "Trimestral",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 6,
            },
        ],
    },
    {
        "nombre": "Gestión Legal",
        "color_hex": "#993C1D",
        "orden": 4,
        "indicadores": [
            {
                "nombre": "Tiempo promedio de respuesta jurídica (días hábiles)",
                "descripcion": "Mide el tiempo promedio en días hábiles entre la radicación de una solicitud jurídica y su respuesta formal. Un tiempo elevado genera cuellos de botella en la contratación de equipos de proyectos y puede afectar el cumplimiento de obligaciones contractuales.",
                "meta": "Menos de 3 días hábiles en promedio.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 1,
            },
            {
                "nombre": "% contratos publicados oportunamente en SECOP II",
                "descripcion": "Evalúa el porcentaje de contratos y sus documentos soporte publicados en SECOP II dentro de los plazos legales. Su incumplimiento genera hallazgos disciplinarios y riesgo reputacional ante los entes de control.",
                "meta": "100% de los contratos publicados en término.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 2,
            },
            {
                "nombre": "N° hallazgos cerrados",
                "descripcion": "Contabiliza los hallazgos disciplinarios, fiscales o administrativos identificados por entes de control que han sido formalmente cerrados mediante planes de mejoramiento debidamente ejecutados.",
                "meta": "Cierre de todos los planes de mejoramiento vigentes en el período.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 3,
            },
            {
                "nombre": "% reportes SIVICOF dentro de término",
                "descripcion": "Mide el porcentaje de reportes al Sistema de Vigilancia y Control Fiscal (SIVICOF) enviados dentro del plazo establecido por la Contraloría de Bogotá. Los reportes extemporáneos generan sanciones directas y hallazgos recurrentes.",
                "meta": "100% de los reportes SIVICOF enviados en término. Meta: reducción a 0% extemporáneos.",
                "frecuencia": "Según calendario SIVICOF",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 4,
            },
            {
                "nombre": "N° procesos judiciales con provisión contable adecuada",
                "descripcion": "Registra cuántos procesos judiciales activos con probabilidad de condena cuentan con provisión contable registrada adecuadamente. La ausencia de provisiones representa un riesgo financiero latente.",
                "meta": "100% de los procesos judiciales con probabilidad de condena debidamente provisionados.",
                "frecuencia": "Semestral",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 5,
            },
            {
                "nombre": "Nivel implementación PMO articulado con hallazgos externos",
                "descripcion": "Mide el grado en que las acciones de mejoramiento requeridas por entes de control externo han sido incorporadas al modelo de gestión PMO. Refleja la madurez del control preventivo y la capacidad de cerrar brechas identificadas en auditorías.",
                "meta": "Avance sostenido en la incorporación de acciones PMO vinculadas a hallazgos.",
                "frecuencia": "Trimestral",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 6,
            },
        ],
    },
    {
        "nombre": "Administrativa — Archivo de Gestión",
        "color_hex": "#185FA5",
        "orden": 5,
        "indicadores": [
            {
                "nombre": "N° cajas intervenidas / meta proyectada",
                "descripcion": "Cuantifica el número de cajas documentales físicas que han sido intervenidas (organizadas, foliadas y catalogadas conforme a las TRD) frente a la meta de 139 cajas. Es el principal termómetro del avance en la organización del fondo físico.",
                "meta": "139 cajas intervenidas al cierre del período.",
                "frecuencia": "Semanal / Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 1,
            },
            {
                "nombre": "N° expedientes organizados / meta",
                "descripcion": "Mide la cantidad de expedientes físicos completamente organizados, foliados y listos para registro, frente a la meta de 893 expedientes. Garantiza trazabilidad documental y reduce el riesgo ante entes de control.",
                "meta": "893 expedientes organizados al cierre del período.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 2,
            },
            {
                "nombre": "% aplicación TRD por vigencia",
                "descripcion": "Evalúa en qué medida las Tablas de Retención Documental han sido aplicadas correctamente a los expedientes de cada vigencia, con énfasis en el cierre de vigencias 2016-2019. Requisito de la Ley 594 de 2000.",
                "meta": "100% de aplicación TRD en los expedientes intervenidos.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 3,
            },
            {
                "nombre": "N° folios intervenidos",
                "descripcion": "Registra el volumen total de folios procesados durante las actividades de intervención archivística. Es un indicador de productividad del equipo y permite proyectar el tiempo necesario para completar la intervención del fondo (referencia: 582.472 folios).",
                "meta": "Avance sostenido conforme al plan de trabajo de archivo.",
                "frecuencia": "Semanal / Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 4,
            },
            {
                "nombre": "% expedientes listos para transferencia primaria",
                "descripcion": "Mide qué proporción de los expedientes organizados cumplen todos los requisitos para ser transferidos al Archivo Central de la universidad. Refleja el nivel de cierre del proceso archivístico.",
                "meta": "Avance progresivo; inicio de transferencias primarias de expedientes listos.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 5,
            },
            {
                "nombre": "Tiempo promedio de intervención por caja",
                "descripcion": "Establece el tiempo promedio que el equipo dedica al procesamiento completo de una caja documental. Permite identificar cuellos de botella, ajustar cargas de trabajo y proyectar fechas de cumplimiento.",
                "meta": "Optimización progresiva del tiempo por caja según plan de trabajo.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 6,
            },
            {
                "nombre": "% cumplimiento meta individual del equipo de archivo",
                "descripcion": "Refleja el avance de cada integrante del equipo frente a su cuota individual de cajas y expedientes asignados. Permite identificar rezagos individuales y garantizar distribución equitativa de la carga.",
                "meta": "100% de cumplimiento por cada integrante del equipo.",
                "frecuencia": "Semanal / Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 7,
            },
        ],
    },
    {
        "nombre": "Administrativa — Documental Digital",
        "color_hex": "#0C447C",
        "orden": 6,
        "indicadores": [
            {
                "nombre": "% publicación documental oportuna (contratos y OP)",
                "descripcion": "Mide la proporción de contratos y órdenes de pago publicados digitalmente dentro de los plazos. Incluye la meta de organizar 760 contratos y publicar 1.160, y organizar 7.200 OP y publicar 11.280. Esencial para evitar hallazgos.",
                "meta": "Publicación oportuna del 100% de contratos y OP en proceso.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 1,
            },
            {
                "nombre": "N° OP organizadas vs publicadas",
                "descripcion": "Compara el número de órdenes de pago organizadas digitalmente frente a las efectivamente publicadas. La brecha representa el rezago documental pendiente. Metas: 7.200 organizadas y 11.280 publicadas.",
                "meta": "Cierre progresivo de la brecha entre OP organizadas y publicadas.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 2,
            },
            {
                "nombre": "% reducción de rezago documental",
                "descripcion": "Cuantifica la disminución del inventario de contratos y OP aún no organizados ni publicados respecto al período anterior. Reducir el rezago acumulado es la prioridad estratégica del componente Digital.",
                "meta": "Reducción de al menos el 50% del rezago identificado.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 3,
            },
            {
                "nombre": "N° observaciones generadas durante organización documental",
                "descripcion": "Registra la cantidad de observaciones o inconsistencias identificadas durante la organización y publicación documental (datos faltantes, documentos sin firma, expedientes incompletos). Retroalimenta a Jurídica y Financiera para reducir reprocesos.",
                "meta": "Tendencia decreciente de observaciones por mejora en la calidad documental.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 4,
            },
            {
                "nombre": "% cumplimiento reporte SIVICOF (Documental Digital)",
                "descripcion": "Mide el porcentaje de reportes SIVICOF enviados oportunamente desde el componente administrativo digital. Asegura que la trazabilidad documental soporte los reportes de control fiscal sin inconsistencias.",
                "meta": "100% de los reportes dentro del término establecido.",
                "frecuencia": "Según calendario SIVICOF",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 5,
            },
            {
                "nombre": "Tiempo promedio de publicación en SECOP (días)",
                "descripcion": "Mide el tiempo promedio entre la radicación de un contrato u OP por las áreas productoras y su publicación efectiva en SECOP II. Tiempos elevados pueden deberse a intermitencias de la plataforma, sobrecarga o deficiencias en la documentación.",
                "meta": "Reducción progresiva del tiempo promedio de publicación.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 6,
            },
        ],
    },
    {
        "nombre": "Administrativa — General",
        "color_hex": "#042C53",
        "orden": 7,
        "indicadores": [
            {
                "nombre": "% procesos sin devoluciones",
                "descripcion": "Mide la proporción de trámites administrativos, contractuales y financieros procesados correctamente en el primer intento, sin devoluciones ni correcciones. Un porcentaje alto indica estandarización efectiva y calidad en los procesos.",
                "meta": "Reducción progresiva de devoluciones hasta alcanzar niveles mínimos.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 1,
            },
            {
                "nombre": "Tiempo promedio trámite contractual (días)",
                "descripcion": "Registra el tiempo promedio en días desde el inicio de un proceso de contratación hasta la firma del contrato. La meta de contratar equipos en máximo 15 días es el referente clave. Tiempos elevados impactan la ejecución de proyectos.",
                "meta": "Máximo 15 días para contratación de equipos de proyectos.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 2,
            },
            {
                "nombre": "% actas elaboradas en plazo",
                "descripcion": "Evalúa qué porcentaje de las actas de comité, reunión o entrega fueron elaboradas y comunicadas dentro del plazo establecido. Garantiza trazabilidad de decisiones y compromisos institucionales.",
                "meta": "100% de las actas elaboradas y comunicadas en el plazo definido.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 3,
            },
            {
                "nombre": "% solicitudes atendidas en plazo",
                "descripcion": "Mide la proporción de solicitudes internas y externas (SAR, requerimientos de áreas, PQR) resueltas dentro de los tiempos de respuesta establecidos. Refleja eficiencia operativa y buena gestión de la carga de trabajo.",
                "meta": "100% de las solicitudes atendidas en el plazo definido.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 4,
            },
            {
                "nombre": "Índice de satisfacción interna (escala 1–5)",
                "descripcion": "Captura la percepción de satisfacción de las áreas internas respecto al soporte administrativo recibido. Se mide mediante encuesta periódica en escala de 1 a 5. Un índice alto indica que el área responde eficientemente a las necesidades operativas.",
                "meta": "Índice de satisfacción interna igual o superior a 4.5 sobre 5.",
                "frecuencia": "Trimestral",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 5,
            },
            {
                "nombre": "% expedientes con observaciones (meta ≤ 3%)",
                "descripcion": "Registra la proporción de expedientes contractuales que presentaron observaciones durante su revisión (inconsistencias, documentos faltantes, errores). Reducir este porcentaje al 3% o menos refleja el nivel de estandarización y disciplina documental.",
                "meta": "Máximo 3% de expedientes con observaciones.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 6,
            },
            {
                "nombre": "Tiempo promedio revisión de cuentas (días)",
                "descripcion": "Mide el tiempo promedio para la revisión y validación de cuentas de cobro, facturas y soportes de pago antes del traslado al área financiera. Impacta directamente la cadena de pago a contratistas y proveedores.",
                "meta": "Optimización progresiva conforme a los procedimientos estandarizados.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 7,
            },
        ],
    },
    {
        "nombre": "Dirección",
        "color_hex": "#5F5E5A",
        "orden": 8,
        "indicadores": [
            {
                "nombre": "≥ 90% cumplimiento metas estratégicas",
                "descripcion": "Indicador macro que consolida el porcentaje de metas estratégicas de todas las áreas que han sido cumplidas en el período. Es el indicador de más alto nivel de gobernanza de la Dirección y refleja el desempeño integral de la oficina frente a su plan operativo anual.",
                "meta": "90% o más de las metas estratégicas cumplidas en el período.",
                "frecuencia": "Mensual / Trimestral",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 1,
            },
            {
                "nombre": "≥ 90% procesos ajustados e implementados",
                "descripcion": "Mide qué porcentaje de los procesos identificados como susceptibles de mejora han sido efectivamente ajustados e implementados. Refleja el avance en la transformación operativa y la reducción de reprocesos transversales.",
                "meta": "90% o más de los procesos identificados ajustados e implementados.",
                "frecuencia": "Trimestral",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 2,
            },
            {
                "nombre": "100% respuestas a entes de control en término",
                "descripcion": "Garantiza que el 100% de los requerimientos, derechos de petición y solicitudes de información de entes de control sean respondidos dentro de los plazos legales. El incumplimiento puede generar sanciones y deterioro de la imagen institucional.",
                "meta": "100% de respuestas a entes de control dentro del término legal.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 3,
            },
            {
                "nombre": "Reducción progresiva de cartera vencida (seguimiento Dirección)",
                "descripcion": "Desde la Dirección se hace seguimiento al comportamiento global de la cartera vencida como indicador de sostenibilidad financiera. La tendencia debe ser decreciente período a período, articulada con el Comité de Cartera y el área Financiera.",
                "meta": "Tendencia decreciente sostenida de la cartera vencida.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.porcentaje,
                "orden": 4,
            },
            {
                "nombre": "Tiempo promedio del ciclo contractual optimizado (días)",
                "descripcion": "Evalúa la reducción del tiempo total del ciclo contractual (desde la necesidad identificada hasta la firma) como resultado de las mejoras en PMO, Legal y Administrativa. Refleja el impacto de la estandarización en la eficiencia operativa global.",
                "meta": "Reducción progresiva del tiempo del ciclo contractual.",
                "frecuencia": "Mensual",
                "tipo_medicion": TipoMedicion.numero,
                "orden": 5,
            },
            {
                "nombre": "Nivel de madurez digital institucional (evaluación interna)",
                "descripcion": "Indicador compuesto que evalúa el grado de transformación digital alcanzado: ecosistema tecnológico en producción, adopción de herramientas, digitalización de procesos clave e integración entre sistemas. Se mide mediante evaluación interna periódica.",
                "meta": "Avance sostenido hacia el nivel de madurez digital objetivo definido por la Dirección.",
                "frecuencia": "Semestral",
                "tipo_medicion": TipoMedicion.texto,
                "orden": 6,
            },
        ],
    },
]


def seed():
    db = SessionLocal()
    try:
        existing = db.query(Area).count()
        if existing > 0:
            print("Seed ya aplicado, omitiendo.")
            return
        for area_data in SEED:
            indicadores = area_data.pop("indicadores")
            area = Area(**area_data)
            db.add(area)
            db.flush()
            for ind_data in indicadores:
                ind = Indicador(area_id=area.id, **ind_data)
                db.add(ind)
        db.commit()
        total = db.query(Indicador).count()
        print(f"Seed completado: {db.query(Area).count()} áreas, {total} indicadores.")
    except Exception as e:
        db.rollback()
        print(f"Error en seed: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()

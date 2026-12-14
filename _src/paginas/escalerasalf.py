"""Página de EscalerasALF (ALF-41). Fuentes: el manual, la normativa, docs/comparaciones/ALF-41_comparaciones.md y las
capturas de la interfaz (escalera en U de un edificio de oficinas de 4 pisos, DATOS DE PRUEBA). Preparada el
6-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["escalerasalf"]
    ins = p["instalador"]
    img = "img/escalerasalf/"

    funciones = section(
        sec_head("Qué hace", "La escalera completa, de la geometría al plano",
                 "EscalerasALF revisa la geometría, analiza cada tramo y descanso, diseña el acero con la E.060 y la "
                 "E.020 y te entrega la memoria, el plano con la planilla de acero, el Excel y los metrados.")
        + outs([
            ("GEOMETRÍA", "Arquitectura", "Contrapaso, paso, regla de Blondel, pasos por tramo, ancho, descanso, "
             "altura libre y barandas con los valores usuales de la A.010 y la A.120.",
             ["Uno o dos tramos", "Rectas, en U y en L", "Valores editables"]),
            ("CARGAS", "E.020", "Carga viva de «corredores y escaleras» según el uso y peso propio con la geometría "
             "exacta del escalón.",
             ["Viviendas, oficinas, colegios", "Acabados y baranda", "Por proyección horizontal"]),
            ("ANÁLISIS", "Pórtico plano", "Tramo, descanso y tramos horizontales como una línea continua, con la "
             "carga viva alternada.",
             ["Simple, semiempotrada o empotrada", "Según el tipo de apoyo", "Sin empuje de arco"]),
            ("DISEÑO", "Acero E.060", "Positivo, negativos, temperatura, corte, espesor mínimo y deflexiones con la "
             "inercia efectiva.",
             ["Barras cruzadas en los quiebres", "Anclajes en vigas y cimiento", "Descanso en voladizo"]),
            ("CIMIENTO", "Arranque", "Cimiento de concreto ciclópeo: presión en el suelo, deslizamiento y anclaje "
             "del gancho.",
             ["Capacidad del suelo", "Profundidad de desplante", "Gancho estándar"]),
            ("ENTREGA", "Memoria, plano y metrados", "Memoria en Word y PDF, Excel con fórmulas vivas, plano DXF y "
             "metrados para PresupuestoALF.",
             ["Corte, planta y detalles", "Planilla de acero", "Lo que no cumple, con la razón"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una escalera calculada",
                 "Ejemplos: escalera de vivienda de dos tramos, escalera en U de un edificio de 4 pisos y escalera "
                 "con descanso en voladizo, DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Cifras clave y tabla de escaleras con la garganta, el acero principal, los kilos de acero y el estado.",
             "Resultados"),
            (img + "ui_detalle.jpg", 1500, 844,
             "Corte con el armado, diagramas de momento y corte y todas las verificaciones; en violeta las que "
             "dependen de un valor A CONFIRMAR.",
             "Detalle de una escalera"),
            (img + "ui_escaleras.jpg", 1500, 844,
             "Datos de la escalera: tipo, geometría, apoyos, modelo, materiales y cimiento.",
             "Datos de la escalera"),
            (img + "plano_dxf.jpg", 1500, 938,
             "Plano DXF: corte longitudinal con el armado, planta, detalles de anclaje y planilla de acero.",
             "Plano DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_EscalerasALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra SAP2000, con cálculos a mano y una revisión de especialista",
                 "Cada versión pasa pruebas automáticas con cuentas a mano dentro de las pruebas.")
        + outs([
            ("SAP2000", "Seis modelos", "Momentos, reacciones y flechas iguales a SAP2000 en seis modelos de "
             "escalera (la flecha, a menos de 0,5 %).", [], " out-hl"),
            ("A MANO", "Tres casos", "Un verificador independiente resolvió a mano los tres ejemplos: momentos y "
             "acero dentro del 1 %."),
            ("PRESUPUESTO", "Todo analizado", "La cadena EscalerasALF → PresupuestoALF con tres escaleras: todas las "
             "partidas con su análisis de precio."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_EscalerasALF_1.3.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De los niveles a la memoria en cuatro pasos")
        + steps([
            ("Proyecto", "Nombre y precios referenciales."),
            ("Escaleras", "Tipo, niveles, contrapasos, paso, ancho, garganta, descanso y apoyos."),
            ("Cálculo", "Arquitectura, análisis, acero, deflexiones, anclajes, voladizo y cimiento."),
            ("Exporta", "Memoria Word y PDF, Excel con fórmulas, plano DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La E.060 «Concreto Armado» para el análisis y el diseño, la E.020 «Cargas» para la carga "
         "viva de escaleras y los valores usuales de la A.010 y la A.120 para la geometría. Lo que la norma no precisa "
         "(por ejemplo, el grado de empotramiento en una viga) está marcado A CONFIRMAR y es editable."),
        ("¿Qué escaleras calcula?", "Escaleras de losa de uno y dos tramos: rectas, en U y en L, con el descanso "
         "apoyado en una viga o en voladizo (en U), y con arranque en cimiento, viga o losa."),
        ("¿Por qué sale «CUMPLE CONDICIONADO»?", "Una escalera monolítica rigidiza el edificio ante sismo. El diseño "
         "vale si la escalera se incluye en el modelo sísmico o se aísla con una junta; el programa lo recuerda en "
         "la memoria (E.030-2026)."),
        ("¿Diseña las vigas de apoyo?", "No: verifica el anclaje de las barras en ellas y da las reacciones para "
         "diseñarlas en tu modelo del edificio."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y el plano salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "EscalerasALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/escalerasalf",
        "description": "Escaleras de concreto armado de uno y dos tramos, en U y en L, con la E.060, la E.020 y la "
                       "A.010: análisis, acero, deflexiones, anclajes, memoria, plano DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "escalerasalf",
        "title": "EscalerasALF · Escaleras de concreto armado E.060",
        "og_title": "EscalerasALF · Escaleras de concreto armado (E.060, E.020 y A.010)",
        "desc": "Escaleras de concreto armado de uno y dos tramos, en U y en L, con la E.060, la E.020 y la A.010: "
                "análisis, acero, deflexiones, anclajes, memoria, plano DXF y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "EscalerasALF para Windows",
            "h1": "Tu escalera de concreto armado,",
            "h1em": "diseñada de la geometría al plano",
            "lede": "EscalerasALF revisa la geometría con la A.010, analiza tramos y descansos, diseña el acero con "
                    "la E.060 y la E.020, y te entrega la memoria, el plano con la planilla de acero y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "E.060", "E.020", "A.010"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Resultados de la escalera en U: garganta, acero, kilos y estado.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "Condiciones"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Contra SAP2000 y a mano"),
            ("#ejemplo", "doc", "Memoria y plano", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga EscalerasALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: una escalera de vivienda, una en U de edificio y una con descanso en voladizo.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_EscalerasALF_1.3.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft; SAP2000 es marca de Computers and Structures, Inc. EscalerasALF es "
              "un desarrollo independiente de ALF_BIM y no está afiliado a esas empresas.",
        "jsonld": jsonld,
    }

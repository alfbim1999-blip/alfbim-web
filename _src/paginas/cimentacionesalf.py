"""Página de CimentacionesALF (ALF-35). Fuentes: el manual, la normativa, docs/comparaciones/COMPARACIONES.md y las
capturas de la interfaz (vivienda de Cajamarca y edificio de 8 pisos, DATOS DE PRUEBA). Preparada el 3-dic-2026; no
publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["cimentacionesalf"]
    ins = p["instalador"]
    img = "img/cimentacionesalf/"

    funciones = section(
        sec_head("Qué hace", "La cimentación completa, de las reacciones a la memoria",
                 "CimentacionesALF toma las cargas de tus columnas, dimensiona y verifica cada cimentación con la E.060, "
                 "la E.050 y la E.030-2026, y te entrega la memoria, los planos, el Excel y los metrados.")
        + outs([
            ("CARGAS", "De donde ya las tienes", "Plantilla de Excel, ETABS (modelo abierto o .EDB, sin modificarlo), "
             "NavesALF o EtabsRevitALF.",
             ["CM, CV, sismo y viento por apoyo",
              "Sismo en dos direcciones 100 % + 30 %",
              "Servicio con 0.8 CS (E.030 Art. 29)"]),
            ("ZAPATAS", "Aisladas, también en el lindero", "Carga biaxial con contacto parcial sin tracciones, "
             "punzonamiento con transferencia de momento, corte y flexión.",
             ["Volteo, deslizamiento y levantamiento",
              "Franja central en zapatas rectangulares",
              "Medianera con o sin viga"]),
            ("CONECTADAS", "Combinadas y viga palanca", "Zapatas combinadas rectangulares o trapezoidales y "
             "conectadas con viga de conexión.",
             ["Método rígido o elástico",
              "La viga toma el momento",
              "Armado de zapatas y viga"]),
            ("VIGAS", "Sobre suelo elástico", "Vigas de cimentación por elementos finitos sobre resortes de Winkler "
             "con el balasto del EMS.",
             ["Momentos, cortantes y presiones",
              "Sección T invertida",
              "Estribos con ganchos de 135°"]),
            ("PLATEAS", "Elementos finitos de placa", "Placa gruesa sobre resortes con momentos de Wood-Armer y "
             "vigas en la malla.",
             ["Comparada con SAP2000: < 2.1 %",
              "Presión admisible por el método rígido",
              "Mapa de presiones en la memoria"]),
            ("ENTREGA", "Memoria, planos y metrados", "Memoria en Word y PDF, Excel con fórmulas vivas, planos DXF y "
             "metrados para PresupuestoALF.",
             ["Planta con ejes, cuadro y detalles",
              "Planilla de acero por diámetro",
              "Lo que no cumple, con lo que falta"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una cimentación calculada",
                 "Ejemplos: vivienda de 2 pisos en Cajamarca y edificio de 8 pisos sobre platea, DATOS DE PRUEBA que "
                 "vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 824,
             "Cifras clave y cuadro de cimentaciones con la relación D/C y el estado de cada elemento.",
             "Resultados de la vivienda"),
            (img + "ui_platea.jpg", 1500, 844,
             "Platea que no cumple la presión con sismo: el programa dice cuánto falta y qué haría falta.",
             "Lo que no cumple, explicado"),
            (img + "ui_cargas.jpg", 1500, 824,
             "Cargas en los apoyos traídas de Excel, ETABS, NavesALF o EtabsRevitALF.",
             "Cargas en los apoyos"),
            (img + "planos_dxf.jpg", 1500, 938,
             "Plano DXF: planta con ejes, cuadro de cimentaciones y detalles en planta y corte con el acero.",
             "Planos DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_CimentacionesALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Con SAP2000, cálculos a mano y una revisión independiente",
                 "Cada versión pasa pruebas automáticas con soluciones cerradas de la viga y de la placa.")
        + outs([
            ("SAP2000", "< 2.1 %", "Platea de 9 columnas modelada en SAP2000 con elementos de placa gruesa: los momentos "
             "de diseño de Wood-Armer coinciden a menos de 2.1 %.", [], " out-hl"),
            ("A MANO", "Coincide", "Zapatas resueltas a mano por un verificador independiente: presiones, peralte, "
             "punzonamiento y acero coinciden con el programa."),
            ("PRESUPUESTO", "Todo analizado", "La cadena CimentacionesALF → PresupuestoALF con cinco casos: todas las "
             "partidas con su análisis de precio."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_CimentacionesALF_1.3.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De las reacciones a la memoria en cuatro pasos")
        + steps([
            ("Suelo", "Presión admisible, Df, fricción y balasto del estudio de suelos; zona y perfil de la E.030-2026."),
            ("Cargas", "Importa las reacciones de Excel, ETABS, NavesALF o EtabsRevitALF."),
            ("Elementos y cálculo", "Aisladas, combinadas, conectadas, vigas, plateas o cimientos corridos, con todas "
             "las verificaciones."),
            ("Exporta", "Memoria Word y PDF, Excel con fórmulas, planos DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La E.060 «Concreto Armado», la E.050 «Suelos y Cimentaciones» y la E.030 «Diseño "
         "Sismorresistente» de 2026. Cada regla tiene su artículo y el texto citado en los criterios normativos."),
        ("¿Necesito ETABS?", "No. Puedes escribir las cargas en la plantilla de Excel. ETABS, NavesALF o EtabsRevitALF "
         "solo sirven para traer las reacciones sin copiarlas a mano."),
        ("¿Calcula asentamientos?", "No en esta versión: usa la presión admisible del estudio de mecánica de suelos, "
         "que ya considera el asentamiento tolerable."),
        ("¿Qué pasa si una zapata no cumple?", "El programa lo marca en rojo, dice qué verificación falla, en qué "
         "combinación y por cuánto, y qué haría falta: más área, más peralte o una presión admisible confirmada."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria sale sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "CimentacionesALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/cimentacionesalf",
        "description": "Análisis y diseño de cimentaciones superficiales con la E.060, la E.050 y la E.030-2026: "
                       "zapatas aisladas, combinadas y conectadas, vigas de cimentación, plateas y cimientos corridos, "
                       "memoria, planos DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "cimentacionesalf",
        "title": "CimentacionesALF · Cimentaciones E.060 y E.050",
        "og_title": "CimentacionesALF · Análisis y diseño de cimentaciones superficiales (E.060, E.050 y E.030-2026)",
        "desc": "Análisis y diseño de cimentaciones superficiales con la E.060, la E.050 y la E.030-2026: zapatas, "
                "vigas de cimentación, plateas, memoria, planos DXF y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "CimentacionesALF para Windows",
            "h1": "Tu cimentación,",
            "h1em": "dimensionada y armada",
            "lede": "CimentacionesALF toma las reacciones de tus columnas, diseña zapatas, vigas de cimentación y "
                    "plateas con la E.060, la E.050 y la E.030-2026, y te entrega la memoria, los planos y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "E.060", "E.050", "E.030-2026"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 824,
                    "alt": "Resultados de la vivienda de 2 pisos: cuadro de cimentaciones con D/C y estado.",
                    "cap": "Cuadro de cimentaciones del ejemplo",
                    "legend": ["Relación D/C", "Estado en texto"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "SAP2000, a mano y revisión"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga CimentacionesALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: una vivienda, un almacén y un edificio sobre platea.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_CimentacionesALF_1.3.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft; ETABS, SAP2000 y SAFE son marcas de Computers and Structures, Inc. "
              "CimentacionesALF es un desarrollo independiente de ALF_BIM y no está afiliado a esas empresas.",
        "jsonld": jsonld,
    }

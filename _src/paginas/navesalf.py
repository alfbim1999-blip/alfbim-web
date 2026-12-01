"""Página de NavesALF (ALF-30). Fuentes: VENTA/25_NavesALF/6_INTERNO/FICHA_WEB_NavesALF.md, el manual 1.0 (capturas) y la
memoria de muestra. Publicada el 1-dic-2026."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    pid = "navesalf"
    p = P[pid]
    ins = p["instalador"]
    img = "img/navesalf/"

    funciones = section(
        sec_head("Qué hace", "Coberturas y naves metálicas, de la geometría a la memoria",
                 "Losas deportivas techadas, coliseos, mercados, colegios, almacenes y naves industriales, con las normas E.020, "
                 "E.030 y E.090 del RNE: geometría, cargas, análisis, diseño, memoria, planos y presupuesto.")
        + outs([
            ("GEOMETRÍA", "Paramétrica, con vista 3D", "Cambia una medida y el modelo se rehace.",
             ["Tijeral a dos aguas (Pratt, Howe, Warren), a un agua y curvo",
              "Pórticos de perfiles W",
              "Sobre columnas de concreto o metálicas"]),
            ("CARGAS", "E.020 y E.030", "Con la ficha técnica de la cobertura.",
             ["Viento con el mapa eólico, presión y succión por zonas",
              "Viva de techo, granizo o nieve",
              "Sismo estático y dinámico de la E.030-2026"]),
            ("ANÁLISIS", "3D con P-Δ", "Arriostres que trabajan solo a tracción.",
             ["Combinaciones automáticas",
              "Deflexiones con sus límites",
              "Reacciones para columnas y zapatas"]),
            ("DISEÑO", "E.090 y optimización", "Elige el perfil más liviano que cumple en cada grupo.",
             ["Tijerales, correas (AISI S100) y arriostres",
              "Columnas, placas de apoyo y pernos de anclaje",
              "Demanda/capacidad en colores"]),
            ("SALIDAS", "Memoria, Excel y planos", "En Times New Roman, sin rutas de la PC.",
             ["Memoria en Word y PDF",
              "Excel con fórmulas y planos DXF",
              "Metrados en kg para PresupuestoALF"]),
            ("MODELOS", "A otros programas", "Para revisar o seguir trabajando.",
             ["ETABS por su API",
              "SAP2000",
              "IFC para Revit"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una losa deportiva techada",
                 "El ejemplo que viene con el programa: losa deportiva de 20 × 40 m en Chota con tijeral curvo sobre columnas de concreto.")
        + shots([
            (img + "geometria.jpg", 1500, 824,
             "Geometría paramétrica del tijeral curvo de 20 × 40 m con su vista 3D.",
             "Geometría y vista 3D"),
            (img + "cargas.jpg", 1500, 824,
             "Cobertura y cargas de la E.020: plancha, viva de techo, viento con el mapa eólico y granizo.",
             "Cobertura y cargas"),
            (img + "resultados.jpg", 1500, 824,
             "Resultados del diseño: perfil de cada grupo, demanda/capacidad y deflexiones, con el modelo coloreado.",
             "Resultados del diseño"),
            (img + "salidas.jpg", 1500, 824,
             "Salidas: memoria, Excel, planos DXF, metrados para PresupuestoALF, reacciones y modelos de ETABS, SAP2000 e IFC.",
             "Salidas"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el cálculo es completo; la memoria, el Excel y los planos llevan la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="tutoriales/Muestra_NavesALF.pdf" target="_blank" rel="noopener">'
          'Ver una memoria de muestra (PDF)</a>.</p>',
        "ejemplo")

    pasos = section(
        sec_head("Cómo funciona", "Cuatro pasos")
        + steps([
            ("Geometría", "Elige el tipo de cobertura y escribe la luz, la longitud, los pórticos y la altura."),
            ("Cargas y sismo", "Elige la cobertura y el distrito; el viento y el sismo salen de la norma."),
            ("Calcula y optimiza", "El programa analiza, diseña y elige el perfil más liviano que cumple en cada grupo."),
            ("Exporta", "Memoria, Excel, planos, metrados y los modelos para ETABS, SAP2000 o Revit."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "Las normas E.020 (cargas), E.030-2026 (sismo) y E.090 (estructuras metálicas) del RNE, y AISI S100 para "
         "las correas. Los criterios están en el documento <a href=\"tutoriales/Normativa_NavesALF_1.0.pdf\" target=\"_blank\" "
         "rel=\"noopener\">Normativa (PDF)</a>."),
        ("¿Qué estructuras cubre?", "Tijerales a dos aguas, a un agua y curvos, y pórticos de perfiles W, sobre columnas de concreto o metálicas."),
        ("¿Necesito ETABS?", "No. NavesALF tiene su propio análisis; los modelos para ETABS, SAP2000 e IFC son para revisar o seguir trabajando."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo en pantalla. Con la licencia, que es por computadora, la memoria, el Excel y "
         "los planos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
        ("¿Quién firma la memoria?", "El ingeniero civil colegiado responsable. NavesALF es una herramienta de cálculo."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "NavesALF",
        "applicationCategory": "EngineeringApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/navesalf",
        "description": "Análisis y diseño de coberturas y naves metálicas con las normas E.020, E.030 y E.090: tijerales, correas, "
                       "arriostres, placas y pernos, con memoria, Excel, planos DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": pid,
        "title": "NavesALF · Coberturas y naves metálicas con la E.090",
        "og_title": "NavesALF · Análisis y diseño de coberturas y naves metálicas",
        "desc": "Análisis y diseño de coberturas y naves metálicas con las normas E.020, E.030 y E.090: tijerales, correas, arriostres, "
                "placas y pernos, con memoria en Word y PDF, Excel, planos DXF y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "NavesALF para Windows",
            "h1": "Coberturas y naves metálicas,",
            "h1em": "con la E.090",
            "lede": "NavesALF analiza y diseña losas deportivas techadas, coliseos, mercados y naves industriales: viento con el mapa "
                    "eólico, sismo de la E.030-2026, tijerales y correas optimizados, placas y pernos, y la memoria con sus planos y metrados.",
            "cta2": ("#ejemplo", "Ver el ejemplo"),
            "trial": 'Gratis para calcular · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>' % p["manual"],
            "meta": ["Windows 10 / 11", "E.020 · E.030 · E.090", "AISI S100"],
            "img": {"src": img + "resultados.jpg", "w": 1500, "h": 824,
                    "alt": "Resultados del diseño de una losa deportiva techada con el modelo coloreado por demanda/capacidad.",
                    "cap": "Losa deportiva techada · ejemplo de Chota", "legend": ["Demanda/capacidad", "Perfiles optimizados"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#funciones", "bolt", "Perfiles optimizados", "El más liviano que cumple"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga NavesALF",
        "dl_texto": "Instalador para Windows 10 y 11 de 64 bits. Trae el ejemplo de la losa deportiva de Chota.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_NavesALF_1.0.pdf" target="_blank" rel="noopener">Normativa (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "ETABS y SAP2000 son marcas de Computers and Structures, Inc. Revit es marca de Autodesk, Inc. NavesALF es un desarrollo "
              "independiente de ALF_BIM y no está afiliado a ellas.",
        "jsonld": jsonld,
    }

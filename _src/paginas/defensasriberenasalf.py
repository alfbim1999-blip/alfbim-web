"""Página de DefensasRiberenasALF (ALF-50). Fuentes: el manual, la normativa, docs/comparacion_fase3.md, la revisión de
la fase 4 y las capturas de la interfaz (río Chota, DATOS DE PRUEBA). Preparada el 8-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["defensasriberenasalf"]
    ins = p["instalador"]
    img = "img/defensasriberenasalf/"

    funciones = section(
        sec_head("Qué hace", "La defensa de tu río, del caudal a los planos",
                 "DefensasRiberenasALF calcula el caudal, el perfil del agua y la socavación de un tramo de río, "
                 "diseña diques con enrocado, muros de gaviones y espigones con el manual del MTC, y te entrega la "
                 "memoria de cálculo, los planos, el Excel y los metrados.")
        + outs([
            ("CAUDAL", "Hidrología", "Periodo de retorno por riesgo y vida útil (140 años para defensas) y caudal a "
             "mano o desde HidrologiaVialALF.",
             ["HHD MTC", "HidrologiaVialALF", "T = 140 años"]),
            ("PERFIL", "Hidráulica del tramo", "Paso estándar subcrítico o mixto, como HEC-RAS, sin y con la "
             "defensa, con n compuesto y condición de borde.",
             ["Paso estándar", "Con y sin proyecto", "HEC-RAS"]),
            ("SOCAVACIÓN", "General y local", "Lischtvan-Lebediev por franjas con reparto por conveyance y "
             "Artamonov en la cabeza de los espigones.",
             ["Lischtvan-Lebediev", "Artamonov", "Uña"]),
            ("ENROCADO", "Diques y protección", "D50 por Maynord y U.S. DOT (HEC-11), espesor, filtro o geotextil y "
             "uña enterrada o de lanzamiento.",
             ["Maynord", "HEC-11", "Isbash"]),
            ("GAVIONES", "Muros y colchón", "Volteo, deslizamiento y capacidad de carga con agua, sismo y desembalse; "
             "estabilidad global por Bishop.",
             ["E.050", "Mononobe-Okabe", "Bishop"]),
            ("ENTREGA", "Memoria, planos y metrados", "Word y PDF, Excel con fórmulas vivas, planos DXF con cajetín, "
             "metrados en formato S10 y proyecto de HEC-RAS.",
             ["PresupuestoALF", "DXF", "Excel"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una defensa calculada",
                 "Ejemplos: tramo del río Chota con un dique con enrocado y un muro de gaviones; quebrada de montaña "
                 "con gaviones en las dos márgenes; y río de llanura con espigones. Son DATOS DE PRUEBA que vienen "
                 "con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Cifras clave y perfil longitudinal: agua sin y con la obra, corona y fondo socavado.",
             "Resultados"),
            (img + "ui_detalle.jpg", 1500, 844,
             "Cada tramo sección por sección: nivel, borde libre, corona, socavación y uña, con su estado.",
             "Verificación"),
            (img + "ui_defensas.jpg", 1500, 844,
             "Tramos de defensa: dique con enrocado, muro de gaviones o espigones, en cada margen.",
             "Defensas"),
            (img + "plano_dxf.jpg", 1500, 562,
             "Planos DXF con marco y cajetín: planta, perfil longitudinal y secciones con la defensa.",
             "Planos DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_DefensasRiberenasALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra los ejemplos del HEC-11, a mano y con una revisión de especialista",
                 "Cada versión pasa pruebas automáticas.")
        + outs([
            ("HEC-11", "0,130 m", "El ejemplo 1 del HEC-11 da un D50 de 0,131 m; el programa, 0,130 m. Tirante normal "
             "3,62 frente a 3,60 m.", [], " out-hl"),
            ("A MANO", "± 1,5 %", "Cálculo a mano independiente de los tres ejemplos: hidráulica, socavación, "
             "enrocado y gaviones dentro de ±1,5 %."),
            ("REVISIÓN", "Corregido", "Revisión de especialista: todos los hallazgos altos y medios corregidos y con "
             "prueba."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que las normas no precisan están en <a href="tutoriales/'
          'Normativa_DefensasRiberenasALF_1.2.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De los datos a la memoria en siete pasos")
        + steps([
            ("Proyecto", "Nombre, código, río y ubicación."),
            ("Hidrología", "Periodo de retorno y caudal, a mano o de HidrologiaVialALF."),
            ("Secciones", "Secciones del río, rugosidad, orillas y condición de borde."),
            ("Socavación", "Material del lecho y datos del régimen."),
            ("Defensas", "Diques, gaviones o espigones por margen y progresiva."),
            ("Calcula", "Perfil, socavación, enrocado, gaviones y borde libre."),
            ("Exporta", "Memoria, Excel, planos DXF, metrados y HEC-RAS."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "El Manual de hidrología, hidráulica y drenaje del MTC (2011), los criterios de diseño de "
         "obras hidráulicas de la ANA (2010), el reglamento de fajas marginales de la ANA y la E.050 para los muros. "
         "Lo que no fijan va marcado A CONFIRMAR y es editable."),
        ("¿De dónde sale el caudal?", "Lo escribes a mano del estudio hidrológico o lo toma de un proyecto de "
         "HidrologiaVialALF, eligiendo la cuenca."),
        ("¿Qué defensas diseña?", "Diques con enrocado (con uña enterrada o de lanzamiento), muros de gaviones con "
         "colchón antisocavante y espigones de enrocado. No diseña el talud del dique contra deslizamiento (se "
         "revisa con TaludesALF) ni traza la faja marginal."),
        ("¿Puedo comparar con HEC-RAS?", "Sí: exporta el tramo como proyecto de HEC-RAS, sin y con la obra, con los "
         "caudales de diseño y de socavación, y un CSV con el perfil del programa."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y los planos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "DefensasRiberenasALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/defensasriberenasalf",
        "description": "Defensas ribereñas con el manual del MTC y la ANA: caudal, perfil del agua sin y con la obra, "
                       "socavación, diques con enrocado, muros de gaviones y espigones, memoria, planos DXF, "
                       "metrados y HEC-RAS.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "defensasriberenasalf",
        "title": "DefensasRiberenasALF · Defensas ribereñas con el manual del MTC y la ANA",
        "og_title": "DefensasRiberenasALF · Diques, gaviones y espigones con socavación y enrocado",
        "desc": "Defensas ribereñas con el MTC y la ANA: perfil del río sin y con la obra, socavación de "
                "Lischtvan-Lebediev, enrocado, muros de gaviones y espigones, memoria, planos DXF y metrados. "
                "Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "DefensasRiberenasALF para Windows",
            "h1": "Diques, gaviones y espigones,",
            "h1em": "calculados con el manual del MTC",
            "lede": "DefensasRiberenasALF calcula el caudal, el perfil del río y la socavación, diseña la defensa "
                    "sección por sección y te entrega la memoria, los planos y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "MTC", "ANA", "HEC-11"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Resultados del río Chota: perfil con el agua, la corona y el fondo socavado.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "A CONFIRMAR editable"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "HEC-11, a mano y revisión"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga DefensasRiberenasALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: un dique y gaviones en el río Chota, gaviones en una quebrada y espigones en un río "
                    "de llanura.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_DefensasRiberenasALF_1.2.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft. HEC-RAS es del USACE. DefensasRiberenasALF es un desarrollo "
              "independiente de ALF_BIM y no está afiliado al MTC, a la ANA, al MIDAGRI, a la FHWA ni al USACE.",
        "jsonld": jsonld,
    }

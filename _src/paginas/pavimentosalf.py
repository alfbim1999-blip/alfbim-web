"""Página de PavimentosALF (ALF-28). Fuentes: VENTA/23_PavimentosALF/6_INTERNO/FICHA_WEB_PavimentosALF.md, el manual 1.0
y las capturas del ejemplo de Chota. Publicada el 1-dic-2026."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    pid = "pavimentosalf"
    p = P[pid]
    ins = p["instalador"]
    img = "img/pavimentosalf/"

    funciones = section(
        sec_head("Qué hace", "Del conteo vehicular y las calicatas a los espesores",
                 "PavimentosALF diseña el pavimento de carreteras, caminos vecinales y vías urbanas con el Manual de Suelos y Pavimentos "
                 "del MTC, AASHTO 93 y la Norma CE.010, y compara las alternativas en costo y en valor presente.")
        + outs([
            ("TRÁFICO", "Ejes equivalentes", "Conteo de 7 días por tipo de vehículo, IMDa y proyección.",
             ["Ejes equivalentes para flexible y rígido",
              "Factores de los cuadros del MTC",
              "Rangos de tráfico TNP y TP"]),
            ("SUELOS", "Sectores y CBR de diseño", "Calicatas y sectorización por diferencias acumuladas.",
             ["CBR de diseño por sector",
              "Categoría de sub rasante",
              "Mejoramiento cuando hace falta"]),
            ("ALTERNATIVAS", "Del afirmado al rígido", "Comparadas con los catálogos del MTC.",
             ["Afirmado, bicapa, mortero asfáltico y micropavimento",
              "Carpeta en frío y en caliente",
              "Pavimento rígido con juntas y adoquines"]),
            ("COSTO", "Comparación económica", "Costo inicial, mantenimiento y rehabilitación en valor presente.",
             ["Precios de PresupuestoALF o de un Excel",
              "Tasa social de descuento editable",
              "La decisión queda en el ingeniero"]),
            ("ENLACE", "Con HidrologiaVialALF", "Toma el eje, el perfil y las cunetas del estudio de drenaje.",
             ["Mismo eje y progresivas",
              "Drenaje en el diseño",
              "Metrados para PresupuestoALF"]),
            ("SALIDAS", "Estudio para el expediente", "Memoria, Excel y planos.",
             ["Memoria en Word y PDF",
              "Excel con fórmulas",
              "DXF de secciones típicas"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve el diseño de un camino vecinal",
                 "El ejemplo que viene con el programa: el mismo camino vecinal de Chota de HidrologiaVialALF, con 5 calicatas.")
        + shots([
            (img + "03_trafico.jpg", 1500, 824,
             "Conteo vehicular de 7 días por tipo de vehículo, con el IMDa y los factores de proyección.",
             "Tráfico y ejes equivalentes"),
            (img + "05_sectores.jpg", 1500, 824,
             "Sectorización por diferencias acumuladas y CBR de diseño de cada sector.",
             "Sectores y CBR de diseño"),
            (img + "06_diseno.jpg", 1500, 824,
             "Alternativas de pavimento por sector, con las capas y el estado de cada una.",
             "Alternativas por sector"),
            (img + "11_comparacion.jpg", 1500, 844,
             "Comparación técnica y económica de las alternativas en valor presente.",
             "Comparación técnica y económica"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el cálculo es completo; la memoria, el Excel y los planos llevan la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="tutoriales/Muestra_PavimentosALF.pdf" target="_blank" rel="noopener">'
          'Ver un estudio de muestra (PDF)</a>.</p>',
        "ejemplo")

    pasos = section(
        sec_head("Cómo funciona", "Cuatro pasos, de los datos al estudio")
        + steps([
            ("Tráfico", "Escribe el conteo de 7 días o pégalo desde Excel; el programa calcula el IMDa y los ejes equivalentes."),
            ("Suelos", "Ingresa las calicatas; el programa sectoriza y da el CBR de diseño de cada sector."),
            ("Alternativas", "Elige las alternativas a evaluar; el programa descarta las que no cumplen y explica por qué."),
            ("Comparación y salidas", "Compara en valor presente y exporta la memoria, el Excel, los planos y los metrados."),
        ]),
        "")

    faq_items = [
        ("¿Qué norma usa?", "El Manual de Carreteras: Suelos, Geología, Geotecnia y Pavimentos del MTC, AASHTO 93 y la Norma CE.010 "
         "para vías urbanas. Los criterios están en el documento <a href=\"tutoriales/Normativa_PavimentosALF_1.0.pdf\" "
         "target=\"_blank\" rel=\"noopener\">Normativa (PDF)</a>."),
        ("¿Sirve para vías urbanas?", "Sí, con la Norma CE.010, incluidos el pavimento rígido con juntas y los adoquines."),
        ("¿Necesito HidrologiaVialALF?", "No. Si lo tienes, PavimentosALF toma su eje, su perfil y sus cunetas."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo en pantalla. Con la licencia, que es por computadora, la memoria, el Excel y "
         "los planos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
        ("¿Quién firma el estudio?", "El ingeniero responsable del estudio. PavimentosALF es una herramienta de cálculo."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "PavimentosALF",
        "applicationCategory": "EngineeringApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/pavimentosalf",
        "description": "Diseño de pavimentos para carreteras, caminos vecinales y vías urbanas con el Manual de Suelos y Pavimentos del MTC, "
                       "AASHTO 93 y la CE.010: tráfico, CBR, alternativas y comparación económica, con memoria, Excel y planos.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": pid,
        "title": "PavimentosALF · Diseño de pavimentos con el MTC y AASHTO 93",
        "og_title": "PavimentosALF · Diseño de pavimentos para carreteras y vías urbanas",
        "desc": "Diseño de pavimentos con el Manual de Suelos y Pavimentos del MTC, AASHTO 93 y la CE.010: tráfico, sectores y CBR, "
                "alternativas del afirmado al rígido y comparación en valor presente, con memoria, Excel y planos. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "PavimentosALF para Windows",
            "h1": "El pavimento de tu vía,",
            "h1em": "del conteo a los espesores",
            "lede": "PavimentosALF diseña pavimentos para carreteras, caminos vecinales y vías urbanas con el Manual del MTC, AASHTO 93 y la "
                    "CE.010: ejes equivalentes, CBR de diseño por sector, alternativas del afirmado al rígido y su comparación en valor presente.",
            "cta2": ("#ejemplo", "Ver el ejemplo"),
            "trial": 'Gratis para calcular · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>' % p["manual"],
            "meta": ["Windows 10 / 11", "Manual de Suelos y Pavimentos", "AASHTO 93"],
            "img": {"src": img + "06_diseno.jpg", "w": 1500, "h": 824,
                    "alt": "Alternativas de pavimento por sector del camino vecinal de Chota.",
                    "cap": "Alternativas por sector · ejemplo de Chota", "legend": ["CBR por sector", "Valor presente"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#funciones", "bolt", "Del afirmado al rígido", "Con los catálogos del MTC"),
            ("#ejemplo", "doc", "Estudio para el expediente", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga PavimentosALF",
        "dl_texto": "Instalador para Windows 10 y 11 de 64 bits. Trae el ejemplo del camino vecinal de Chota.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_PavimentosALF_1.0.pdf" target="_blank" rel="noopener">Normativa (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Word y Excel son marcas de Microsoft. PavimentosALF es un desarrollo independiente de ALF_BIM y no está afiliado a ella.",
        "jsonld": jsonld,
    }

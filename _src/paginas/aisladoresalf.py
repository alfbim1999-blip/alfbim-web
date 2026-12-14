"""Página de AisladoresALF (ALF-32). Fuentes: VENTA/27_AisladoresALF/6_INTERNO/FICHA_WEB_AisladoresALF.md, el manual 1.2 (capturas) y la muestra. Preparada el 2-dic-2026, sin publicar."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    pid = "aisladoresalf"
    p = P[pid]
    ins = p["instalador"]
    img = "img/aisladoresalf/"

    funciones = section(
        sec_head("Qué hace", "Aislamiento sísmico en la base, con la E.031",
                 "Para los establecimientos de salud A1 en las zonas 3 y 4, donde el aislamiento es obligatorio, y para cualquier edificio que se quiera aislar.")
        + outs([
            ("AISLADORES", "LRB, HDR, FPS y TFP", "Con un catálogo editable.",
             ["Núcleo de plomo y alto amortiguamiento",
              "Péndulo de fricción simple y triple",
              "Propiedades nominal, superior e inferior (λ)"]),
            ("ESTÁTICO", "Fuerzas equivalentes", "Capítulo 5 de la E.031.",
             ["DM y DTM con torsión",
              "Vb, Vs y distribución vertical",
              "Con los límites superior e inferior"]),
            ("DINÁMICO", "Modal y tiempo-historia", "Con los mínimos del Art. 26.",
             ["Modal espectral con rigidez efectiva",
              "Tiempo-historia no lineal con 7 pares",
              "Derivas de la superestructura"]),
            ("DIMENSIONADO", "Anexo II", "Del aislador elastomérico.",
             ["Pandeo y estabilidad",
              "Deformaciones de corte",
              "Altura de goma y número de capas"]),
            ("ETABS", "Exporta e importa", "Por su API.",
             ["Links Rubber y Friction Isolator",
              "Casos FNA",
              "Superestructura desde ETABS"]),
            ("SALIDAS", "Memoria y planos", "En Times New Roman, sin rutas de la PC.",
             ["Memoria en Word y PDF, Excel con fórmulas",
              "Plano DXF de aisladores y del detalle",
              "Especificación técnica y metrados"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un hospital aislado",
                 "El ejemplo que viene con el programa: hospital de 4 pisos con aisladores LRB en zona 4 (datos de prueba, registros simulados).")
        + shots([
            (img + "resultados.jpg", 1500, 824, "Resultados con los límites superior e inferior: DTM, Vb, Vs y derivas.", "Cálculo y resultados"),
            (img + "aisladores.jpg", 1500, 824, "Propiedades del aislador LRB con sus factores λ.", "Aisladores"),
            (img + "planta.jpg", 1500, 844, "Planta de aisladores con los desplazamientos y las cargas de cada uno.", "Planta de aisladores"),
            (img + "salidas.jpg", 1500, 824, "Salidas: memoria, Excel, plano DXF, especificación técnica, metrados y modelo de ETABS.", "Salidas"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el cálculo es completo; los documentos llevan la marca «VERSIÓN DE EVALUACIÓN». '
          '<a href="tutoriales/Muestra_AisladoresALF.pdf" target="_blank" rel="noopener">Ver una memoria de muestra (PDF)</a>.</p>',
        "ejemplo")

    pasos = section(
        sec_head("Cómo funciona", "Cuatro pasos")
        + steps([
            ("Proyecto y sitio", "Zona, suelo, categoría y espectro de la E.031."),
            ("Estructura", "Genera la superestructura o impórtala de ETABS."),
            ("Aisladores", "Elige el tipo y el aislador; el programa lo dimensiona y verifica."),
            ("Calcula y exporta", "Estático, modal y tiempo-historia; memoria, planos y modelo para ETABS."),
        ]),
        "")

    faq_items = [
        ("¿Qué norma usa?", "La Norma E.031 Aislamiento Sísmico (D.S. 030-2019-VIVIENDA), con la E.030-2026 para la superestructura. Los criterios están en el "
         "documento <a href=\"tutoriales/Normativa_AisladoresALF_1.2.pdf\" target=\"_blank\" rel=\"noopener\">Normativa (PDF)</a>."),
        ("¿Qué aisladores cubre?", "Elastoméricos con núcleo de plomo (LRB), de alto amortiguamiento (HDR) y péndulos de fricción simple (FPS) y triple (TFP)."),
        ("¿Qué debo revisar en mi proyecto?", "Las cargas verticales de los aisladores se calculan por el método rígido: compáralas con las "
         "fuerzas axiales de tu modelo. Las propiedades del catálogo son típicas: usa las del fabricante y sus ensayos de prototipo."),
        ("¿De dónde salen los valores que la norma no fija?", "La página «Criterios y fuentes» del programa los reúne: cada uno con su fuente publicada o, si "
         "ninguna lo fija, con la razón del criterio. Los puedes cambiar y la memoria declara el valor usado."),
        ("¿Trae registros sísmicos?", "No. Un proyecto real usa al menos 7 pares de registros reales consistentes con el sitio; los del ejemplo son simulados."),
        ("¿Necesito ETABS?", "No para calcular. Para exportar o importar el modelo, sí (versión 19 o superior)."),
        ("¿Quién firma la memoria?", "El ingeniero civil colegiado responsable. AisladoresALF es una herramienta de cálculo."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "AisladoresALF",
        "applicationCategory": "EngineeringApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/aisladoresalf",
        "description": "Análisis y diseño de edificaciones con aislamiento sísmico en la base según la Norma E.031.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": pid,
        "title": "AisladoresALF · Aislamiento sísmico con la E.031",
        "og_title": "AisladoresALF · Análisis y diseño de aislamiento sísmico",
        "desc": "Análisis y diseño de edificaciones con aislamiento sísmico en la base según la Norma E.031: aisladores LRB, HDR y de péndulo, "
                "procedimiento estático, modal y tiempo-historia, memoria, planos y exportación a ETABS. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "AisladoresALF para Windows",
            "h1": "Aislamiento sísmico,",
            "h1em": "con la E.031",
            "lede": "AisladoresALF analiza y diseña edificios aislados en la base: aisladores LRB, HDR y de péndulo con sus límites superior e "
                    "inferior, desplazamientos y fuerzas de la E.031, dimensionado del aislador, memoria, planos y modelo para ETABS.",
            "cta2": ("#ejemplo", "Ver el ejemplo"),
            "trial": 'Gratis para calcular · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>' % p["manual"],
            "meta": ["Windows 10 / 11", "E.031 · E.030-2026", "LRB · HDR · FPS"],
            "img": {"src": img + "resultados.jpg", "w": 1500, "h": 824,
                    "alt": "Resultados del cálculo de un hospital aislado de 4 pisos con los límites superior e inferior.",
                    "cap": "Hospital aislado de 4 pisos · ejemplo", "legend": ["Límites superior e inferior", "DTM y fuerzas"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#funciones", "bolt", "E.031 completa", "Estático, modal y tiempo-historia"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga AisladoresALF",
        "dl_texto": "Instalador para Windows 10 y 11 de 64 bits. Trae el ejemplo del hospital aislado de 4 pisos.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_AisladoresALF_1.2.pdf" target="_blank" rel="noopener">Normativa (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "ETABS es marca de Computers and Structures, Inc. AisladoresALF es un desarrollo independiente de ALF_BIM y no está afiliado a ella.",
        "jsonld": jsonld,
    }

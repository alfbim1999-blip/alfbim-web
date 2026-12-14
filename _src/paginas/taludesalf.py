"""Página de TaludesALF (ALF-48). Fuentes: el manual, la normativa, docs/comparacion_fase3.md y las capturas de la
interfaz (corte de carretera de 18 m, DATOS DE PRUEBA). Preparada el 8-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["taludesalf"]
    ins = p["instalador"]
    img = "img/taludesalf/"

    funciones = section(
        sec_head("Qué hace", "La estabilidad de tu talud, del perfil a la memoria",
                 "TaludesALF calcula el factor de seguridad de taludes de suelo y roca en condición estática y "
                 "sísmica, lo verifica con la CE.020, prueba las medidas de estabilización y te entrega la memoria, "
                 "el Excel, el plano y los metrados.")
        + outs([
            ("MÉTODOS", "Equilibrio límite", "Bishop, Janbu simplificado y corregido, Spencer y Morgenstern-Price "
             "con la formulación general GLE.",
             ["Bishop", "Spencer", "M-P"]),
            ("SUPERFICIES", "Búsqueda automática", "Círculos con malla de centros y refinamiento, superficies no "
             "circulares, capa débil por bloques y falla plana en roca.",
             ["Circular", "No circular", "Hoek y Bray"]),
            ("MATERIALES", "Suelo y roca", "Mohr-Coulomb, no drenado con Su creciente y Hoek-Brown generalizado "
             "con GSI, mi y D.",
             ["c' y φ'", "Su", "Hoek-Brown"]),
            ("AGUA Y SISMO", "Cargas reales", "Napa, grieta de tracción con agua, sobrecargas y sismo seudo "
             "estático con Z y S de la E.030-2026.",
             ["Napa", "E.030-2026", "kh = 0,5·Z·S"]),
            ("MEDIDAS", "Estabilización", "Banquetas, subdrenes, muro de pie, anclajes, cuneta y protección, "
             "recalculados en condición estática y sísmica.",
             ["CE.020 7.1.2", "Antes y después", "Metrados"]),
            ("ENTREGA", "Memoria, Excel y plano", "Word y PDF, Excel con fórmulas vivas dovela por dovela, plano "
             "DXF con la superficie crítica y metrados en formato S10.",
             ["PresupuestoALF", "DXF", "Excel"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un talud calculado",
                 "Ejemplos: corte de carretera de 18 m con napa y sismo; terraplén de acceso sobre arcilla blanda; y "
                 "talud en roca con falla plana y anclajes. Son DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 900,
             "FS de diseño de cada caso, todos los métodos y la sección con la superficie crítica.",
             "Resultados"),
            (img + "ui_detalle.jpg", 1500, 900,
             "Verificación con los mínimos de la CE.020: lo que no cumple en rojo, con sus avisos.",
             "Verificación"),
            (img + "ui_medidas.jpg", 1500, 900,
             "Banquetas, subdrenes, muro de pie, anclajes, cuneta y protección superficial.",
             "Medidas"),
            (img + "plano_dxf.jpg", 1500, 656,
             "Plano DXF con marco y cajetín: el talud actual y con medidas, con la superficie crítica.",
             "Plano DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_TaludesALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra los casos publicados, a mano y con una revisión de especialista",
                 "Cada versión pasa pruebas automáticas.")
        + outs([
            ("ACADS", "±0,3 %", "En los problemas de verificación ACADS del manual de Slide2, sobre la misma "
             "superficie, el FS coincide dentro de ±0,3 %.", [], " out-hl"),
            ("HOEK Y BRAY", "Igual", "La falla plana con grieta seca y con agua reproduce la solución cerrada de "
             "Hoek y Bray."),
            ("REVISIÓN", "Corregido", "Cálculo a mano independiente y revisión de especialista: todos los hallazgos "
             "altos y medios corregidos y con prueba."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los supuestos clasificados están en <a href="tutoriales/'
          'Normativa_TaludesALF_1.1.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De los datos a la memoria en ocho pasos")
        + steps([
            ("Proyecto", "Nombre, ubicación y longitud del talud."),
            ("Geometría", "Perfil del terreno y estratos."),
            ("Materiales", "Suelo o roca con los datos del estudio."),
            ("Agua y cargas", "Napa, grieta y sobrecargas."),
            ("Sismo", "Zona y perfil de la E.030-2026."),
            ("Medidas", "Banquetas, drenes, muro, anclajes."),
            ("Calcula", "Superficie crítica por método y caso."),
            ("Exporta", "Memoria, Excel, plano DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La CE.020 Suelos y Taludes (FS 1,50 estático y 1,25 sísmico, sismo de 475 años), la "
         "E.050 Suelos y Cimentaciones, la E.030-2026 para Z y S, y los taludes referenciales del Manual de "
         "Carreteras del MTC (2014). Los supuestos que no salen de la norma se marcan como criterio, referencia o "
         "dato del proyecto."),
        ("¿De dónde salen los parámetros del suelo?", "Del estudio de mecánica de suelos: el programa no los "
         "inventa. Acepta c' y φ', resistencia no drenada Su o los parámetros de Hoek-Brown de la roca."),
        ("¿Calcula deformaciones?", "No: calcula factores de seguridad por equilibrio límite. No hace análisis de "
         "Newmark, elementos finitos, flujo de agua ni licuación."),
        ("¿Diseña el muro y los anclajes?", "Modela su efecto en la estabilidad y los metra. El muro se verifica "
         "con MurosContencionALF y los anclajes con la E.050."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y el plano salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "TaludesALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/taludesalf",
        "description": "Estabilidad de taludes de suelo y roca con la CE.020, la E.050 y la E.030-2026: Bishop, "
                       "Janbu, Spencer y Morgenstern-Price, búsqueda automática, napa, sismo, medidas de "
                       "estabilización, memoria, Excel, plano DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "taludesalf",
        "title": "TaludesALF · Estabilidad de taludes con la CE.020 y la E.030-2026",
        "og_title": "TaludesALF · Bishop, Spencer y Morgenstern-Price con búsqueda automática",
        "desc": "Estabilidad de taludes de suelo y roca con la CE.020: Bishop, Janbu, Spencer y Morgenstern-Price, "
                "napa, sismo E.030-2026, medidas de estabilización, memoria, Excel, plano DXF y metrados. Para "
                "Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "TaludesALF para Windows",
            "h1": "La estabilidad de tu talud,",
            "h1em": "verificada con la CE.020",
            "lede": "TaludesALF busca la superficie crítica, calcula el factor de seguridad estático y sísmico, "
                    "prueba las medidas de estabilización y te entrega la memoria, el plano y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "CE.020", "E.050", "E.030-2026"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 900,
                    "alt": "Resultados del corte de carretera: FS por caso y sección con la superficie crítica.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "Supuestos clasificados"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "ACADS, Hoek y Bray y a mano"),
            ("#ejemplo", "doc", "Memoria y plano", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga TaludesALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: un corte de carretera, un terraplén sobre arcilla blanda y un talud en roca.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_TaludesALF_1.1.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft. Slide2 es marca de Rocscience. TaludesALF es un desarrollo "
              "independiente de ALF_BIM y no está afiliado al Ministerio de Vivienda, al MTC ni a Rocscience.",
        "jsonld": jsonld,
    }

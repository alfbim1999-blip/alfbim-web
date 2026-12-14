"""Página de MurosContencionALF (ALF-37). Fuentes: el manual, la normativa, docs/comparaciones/ALF-37_comparaciones.md
y las capturas de la interfaz (muro en voladizo de Chota y muro con contrafuertes, DATOS DE PRUEBA). Preparada el
3-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["muroscontencionalf"]
    ins = p["instalador"]
    img = "img/muroscontencionalf/"

    funciones = section(
        sec_head("Qué hace", "El muro completo, del estudio de suelos a la memoria",
                 "MurosContencionALF calcula los empujes, verifica la estabilidad, diseña el concreto con la E.050, la "
                 "E.060 y la E.030-2026, y te entrega la memoria, el plano, el Excel y los metrados.")
        + outs([
            ("EMPUJES", "Rankine y Coulomb", "Activo o en reposo, relleno en estratos con cohesión, relleno inclinado, "
             "sobrecarga y franjas de carga.",
             ["Ka, Kas y Kp del EMS si los da",
              "Agua detrás y delante",
              "Con drenaje o sin él"]),
            ("SISMO", "Mononobe-Okabe", "kh de la E.030-2026 según la zona y el perfil de suelo, con la inercia del "
             "muro y del suelo.",
             ["Combinaciones de AASHTO",
              "Sismo con napa freática",
              "kh manual si el EMS lo da"]),
            ("ESTABILIDAD", "Volteo, deslizamiento y capacidad", "Capacidad portante de la E.050 con base efectiva, "
             "dentellón y pasivo opcional.",
             ["Presiones bajo la base",
              "Estabilidad global por Bishop",
              "Estática y con sismo"]),
            ("CONCRETO", "Tres tipos de muro", "De gravedad (concreto simple o ciclópeo), en voladizo y con "
             "contrafuertes, según la E.060.",
             ["Pantalla, punta, talón y contrafuertes",
              "Corte de barras y anclaje",
              "Juntas sin tracción en gravedad"]),
            ("TRAMOS", "Muros largos por progresivas", "La altura varía dentro de cada tramo y el programa elige la "
             "sección más económica que cumple.",
             ["Predimensionado automático",
              "Elevación con lloradores",
              "Costo por tramo"]),
            ("ENTREGA", "Memoria, plano y metrados", "Memoria en Word y PDF, Excel con fórmulas vivas, plano DXF y "
             "metrados para PresupuestoALF.",
             ["Sección típica con el acero",
              "Detalle de drenaje",
              "Lo que no cumple, con la razón"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un muro calculado",
                 "Ejemplos: muro en voladizo de 4 m en Chota y muro con contrafuertes de 7 m con sismo y napa, DATOS DE "
                 "PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Cifras clave y tabla de tramos con los factores de seguridad, la relación D/C y el estado.",
             "Resultados por tramo"),
            (img + "ui_detalle.jpg", 1500, 844,
             "Sección con el acero, empuje, presiones bajo la base y todas las verificaciones del tramo.",
             "Detalle de un tramo"),
            (img + "ui_contrafuertes.jpg", 1500, 844,
             "Muro con contrafuertes de 7 m con sismo y napa freática.",
             "Muro con contrafuertes"),
            (img + "plano_dxf.jpg", 1500, 938,
             "Plano DXF: secciones típicas con el acero, elevación por tramos con lloradores y detalle de drenaje.",
             "Plano DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_MurosContencionALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Con ejemplos publicados, cálculos a mano y una revisión independiente",
                 "Cada versión pasa pruebas automáticas con cuentas a mano dentro de las pruebas.")
        + outs([
            ("PUBLICADOS", "≤ 0,5 %", "Muro en T del ejemplo del JRC (Eurocódigo 7) y muro de gravedad con sismo de la "
             "FHWA: empujes, pesos y factores de seguridad coinciden.", [], " out-hl"),
            ("BISHOP", "≤ 0,2 %", "Estabilidad global comparada con una tabla de dovelas independiente."),
            ("PRESUPUESTO", "Todo analizado", "La cadena MurosContencionALF → PresupuestoALF con tres muros: todas las "
             "partidas con su análisis de precio."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_MurosContencionALF_1.3.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "Del estudio de suelos a la memoria en cuatro pasos")
        + steps([
            ("Suelo", "Estratos del relleno y suelo de fundación del estudio de suelos; agua y drenaje."),
            ("Cargas y sismo", "Sobrecargas, franjas de carga y la zona sísmica de la E.030-2026."),
            ("Tramos y cálculo", "Progresivas, alturas y tipo de muro; sección automática o la tuya."),
            ("Exporta", "Memoria Word y PDF, Excel con fórmulas, plano DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La E.050 «Suelos y Cimentaciones», la E.060 «Concreto Armado» y la E.030 «Diseño "
         "Sismorresistente» de 2026. Lo que no fijan para muros (factores de seguridad al volteo y al deslizamiento, "
         "coeficiente sísmico) viene del Manual de Carreteras del MTC y de AASHTO, y está marcado como tal."),
        ("¿Qué datos del suelo necesito?", "Peso unitario, ángulo de fricción y cohesión del relleno y del suelo de "
         "fundación, y la presión admisible. Si el estudio de suelos da Ka, Kas, Kp o tan δ, el programa los usa."),
        ("¿Calcula asentamientos?", "No en esta versión: usa la presión admisible del estudio de mecánica de suelos."),
        ("¿Qué pasa si un tramo no cumple?", "El programa lo marca en rojo y dice qué verificación falla, en qué caso "
         "y por cuánto. Con la sección automática busca una que cumpla."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria sale sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "MurosContencionALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/muroscontencionalf",
        "description": "Análisis y diseño de muros de contención de gravedad, en voladizo y con contrafuertes con la "
                       "E.050, la E.060 y la E.030-2026: empujes, sismo, estabilidad, diseño, estabilidad global, "
                       "memoria, plano DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "muroscontencionalf",
        "title": "MurosContencionALF · Muros de contención E.050 y E.060",
        "og_title": "MurosContencionALF · Análisis y diseño de muros de contención (E.050, E.060 y E.030-2026)",
        "desc": "Análisis y diseño de muros de contención de gravedad, en voladizo y con contrafuertes con la E.050, la "
                "E.060 y la E.030-2026: empujes, sismo, estabilidad, memoria, plano DXF y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "MurosContencionALF para Windows",
            "h1": "Tu muro de contención,",
            "h1em": "estable y armado",
            "lede": "MurosContencionALF calcula los empujes y el sismo, verifica el volteo, el deslizamiento, la "
                    "capacidad portante y la estabilidad global, y diseña el concreto con la E.050, la E.060 y la "
                    "E.030-2026. Te entrega la memoria, el plano y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "E.050", "E.060", "E.030-2026"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Resultados del muro en voladizo: tramos con factores de seguridad, D/C y estado.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Relación D/C", "Estado en texto"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Ejemplos publicados y revisión"),
            ("#ejemplo", "doc", "Memoria y plano", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga MurosContencionALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: un muro en voladizo, uno de gravedad y uno con contrafuertes.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_MurosContencionALF_1.3.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft. MurosContencionALF es un desarrollo independiente de ALF_BIM y no "
              "está afiliado a esa empresa.",
        "jsonld": jsonld,
    }

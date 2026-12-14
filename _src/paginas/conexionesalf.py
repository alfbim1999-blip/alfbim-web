"""Página de ConexionesALF (ALF-36). Fuentes: el manual, la normativa, docs/verificacion y las capturas de la interfaz
(almacén de Chiclayo y losa deportiva de Chota, DATOS DE PRUEBA). Preparada el 4-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["conexionesalf"]
    ins = p["instalador"]
    img = "img/conexionesalf/"

    funciones = section(
        sec_head("Qué hace", "Las uniones de tu nave, de las fuerzas a los detalles",
                 "ConexionesALF toma las fuerzas de NavesALF en todas las combinaciones, diseña y verifica cada unión "
                 "con la E.090 y la AISC 360-16, y te entrega la memoria, los detalles DXF, el Excel y los metrados.")
        + outs([
            ("TUBOS", "Nudos soldados de tijeral", "T, Y, X, K con abertura y con traslape y KT, en tubos "
             "rectangulares y redondos (AISC 360-16 cap. K).",
             ["Filete de cada rama",
              "Límites de aplicación",
              "Un detalle para los nudos iguales"]),
            ("ÁNGULOS", "Cartelas empernadas", "Pernos por barra, espesor de la cartela, Whitmore, bloque de cortante "
             "y pandeo de Thornton.",
             ["Soldadura de la cartela a la brida",
              "Pernos A325 o A307",
              "Distancias de la E.090 10.3"]),
            ("EMPALMES", "Bridas de tubo y de ángulo", "Planchas empernadas con palanqueo o cubrejuntas, con tracción "
             "y compresión.",
             ["Palanqueo de las planchas",
              "Metal base del tubo",
              "Mínimos de la E.090 10.1.6"]),
            ("PÓRTICOS", "Planchas de extremo", "Rodilla y cumbrera de pórticos W (AISC Design Guide 16) con la "
             "columna revisada.",
             ["Rigidizadores si hacen falta",
              "Plancha de refuerzo del alma",
              "Zona del panel"]),
            ("APOYOS", "Tijeral y correas", "Apoyo del tijeral en la columna (articulado o rígido) y clips de correa "
             "con el alma delgada (AISI S100).",
             ["Columna de concreto o metálica",
              "Pernos en la correa",
              "Soldadura del clip"]),
            ("ENTREGA", "Memoria, detalles y metrados", "Memoria en Word y PDF, Excel con fórmulas vivas, detalles DXF "
             "con símbolos AWS y metrados para PresupuestoALF.",
             ["Planchas, pernos y soldadura",
              "Lo que no cumple, explicado",
              "Referencias y criterios, marcados"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ven las uniones calculadas",
                 "Ejemplos: almacén de Chiclayo y losa deportiva de Chota con tijerales de ángulos, DATOS DE PRUEBA que "
                 "vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 824,
             "Cifras clave y cuadro de uniones con la relación D/C y el estado de cada una.",
             "Resultados del almacén"),
            (img + "ui_cartelas.jpg", 1500, 844,
             "Tijeral de ángulos: 38 uniones con cartela, cada una con sus pernos y su espesor.",
             "Cartelas de ángulos"),
            (img + "ui_proyecto.jpg", 1500, 824,
             "La nave de NavesALF con la sección final de cada grupo.",
             "Proyecto y nave"),
            (img + "detalles_dxf.jpg", 1500, 744,
             "Detalles DXF: plancha de extremo con rigidizadores, cumbrera y clip, con símbolos de soldadura AWS.",
             "Detalles DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_ConexionesALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Con cálculos a mano, una revisión independiente y la cadena completa",
                 "Cada versión pasa pruebas automáticas con casos de pernos, soldaduras, tubos y planchas.")
        + outs([
            ("A MANO", "≤ 0,3 %", "Once uniones resueltas a mano por un verificador independiente: las diferencias "
             "con el programa son de 0,3 % o menos.", [], " out-hl"),
            ("REVISIÓN", "Atendida", "Un especialista independiente revisó los criterios; todos sus hallazgos se "
             "corrigieron y tienen prueba."),
            ("CADENA", "Todo analizado", "NavesALF → ConexionesALF → PresupuestoALF con cuatro naves: todas las "
             "partidas de conexiones con su análisis de precio."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y las referencias de pago están en <a href="tutoriales/'
          'Normativa_ConexionesALF_1.2.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De la nave a los detalles en cuatro pasos")
        + steps([
            ("Nave", "Vincula el proyecto de NavesALF; el programa toma las secciones finales y todas las "
             "combinaciones."),
            ("Uniones a mano", "Agrega las que no vienen de la nave, en el programa o desde Excel."),
            ("Cálculo", "Cada unión con todas sus verificaciones y requisitos; los nudos iguales con un solo detalle."),
            ("Exporta", "Memoria Word y PDF, Excel con fórmulas, detalles DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La E.090 «Estructuras Metálicas». Donde la E.090 no trata el caso (nudos de tubos, "
         "planchas de extremo, clips de correas) usa la AISC 360-16, sus guías de diseño y la AISI S100; esas reglas "
         "están marcadas REFERENCIA."),
        ("¿Necesito NavesALF?", "Para las uniones de una nave necesitas su proyecto (.alfnv), pero no tener NavesALF "
         "instalado. También puedes escribir las uniones a mano o traerlas de una plantilla de Excel."),
        ("¿Qué pasa si una unión no cumple?", "El programa la marca en rojo y dice qué verificación falla y por "
         "cuánto. En nudos de tubos muy delgados avisa que conviene subir el espesor o usar cartelas."),
        ("¿Hace placas base?", "No: las placas base y los anclajes los calcula NavesALF. ConexionesALF hace las "
         "uniones entre elementos de acero."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, los documentos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "ConexionesALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/conexionesalf",
        "description": "Diseño y verificación de uniones de acero de naves y coberturas con la E.090 y la AISC 360-16: "
                       "nudos de tubos, cartelas, empalmes, planchas de extremo y clips, memoria, detalles DXF y "
                       "metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "conexionesalf",
        "title": "ConexionesALF · Uniones de acero E.090",
        "og_title": "ConexionesALF · Diseño de uniones de acero de naves (E.090 y AISC 360-16)",
        "desc": "Diseño y verificación de uniones de acero de naves con la E.090 y la AISC 360-16: nudos de tubos, "
                "cartelas, empalmes, planchas de extremo y clips, memoria, detalles DXF y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "ConexionesALF para Windows",
            "h1": "Las uniones de tu nave,",
            "h1em": "diseñadas y detalladas",
            "lede": "ConexionesALF toma las fuerzas de NavesALF, diseña nudos de tijeral, cartelas, empalmes, planchas "
                    "de extremo y clips con la E.090 y la AISC 360-16, y te entrega la memoria, los detalles y los "
                    "metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "E.090", "AISC 360-16", "NavesALF"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 824,
                    "alt": "Resultados del almacén de Chiclayo: cuadro de uniones con D/C y estado.",
                    "cap": "Cuadro de uniones del ejemplo",
                    "legend": ["Relación D/C", "Estado en texto"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "A mano, revisión y cadena"),
            ("#ejemplo", "doc", "Memoria y detalles", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga ConexionesALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: uniones a mano, un almacén con pórticos W y una losa deportiva con tijerales de ángulos.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_ConexionesALF_1.2.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft; AutoCAD es marca de Autodesk, Inc. ConexionesALF es un desarrollo "
              "independiente de ALF_BIM y no está afiliado a esas empresas.",
        "jsonld": jsonld,
    }

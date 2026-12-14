"""Página de AlbanileriaALF (ALF-34). Fuentes: el manual, la normativa, docs/Comparacion_ETABS.md y las capturas de la
interfaz (ejemplo de Chiclayo, DATOS DE PRUEBA). Preparada el 3-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["albanileriaalf"]
    ins = p["instalador"]
    img = "img/albanileriaalf/"

    funciones = section(
        sec_head("Qué hace", "La estructura de albañilería confinada, del plano a la memoria",
                 "AlbanileriaALF lee la planta de tu DXF, analiza el edificio con la E.030-2026 y verifica cada muro con la "
                 "E.070: te entrega la memoria, los planos, el Excel y los metrados.")
        + outs([
            ("PLANTA", "Desde tu DXF", "Reconoce los muros por capas, toma el espesor del dibujo o de un texto y marca los dudosos "
             "para que los confirmes.",
             ["Vanos que parten el muro en paños",
              "Unidades de la Tabla 9 de la E.070",
              "Pisos típicos en un clic"]),
            ("SISMO", "E.030-2026", "Sismo estático con R0 = 3, reparto por rigideces con alas, torsión real y accidental, y derivas.",
             ["Sismo moderado = 0.5 × severo",
              "Pórtico plano equivalente de comprobación",
              "Modelo de ETABS para comparar"]),
            ("MUROS", "E.070 muro a muro", "Agrietamiento, resistencia global, densidad, esfuerzo axial y confinamiento obligatorio.",
             ["Vm con α = Ve·L/Me",
              "ΣVm con muros de 1.20 m o más",
              "Refuerzo horizontal cuando hace falta"]),
            ("CONFINAMIENTO", "Columnas y soleras", "Acero, sección y estribos de cada columna con su δ, y la columna común de "
             "esquinas y T.",
             ["Tabla 11 de la E.070",
              "Estribos con la zona confinada",
              "Cuadros listos para el plano"]),
            ("CIMIENTOS", "Cimiento corrido y tabiques", "Ancho por gravedad, verificación con sismo y tabiques ante cargas "
             "perpendiculares.",
             ["Relleno y falso piso incluidos",
              "Tabla 12 de la E.070",
              "Avisos cuando hace falta una viga de cimentación"]),
            ("ENTREGA", "Memoria, planos y metrados", "Memoria en Word y PDF, Excel con fórmulas vivas, planos DXF y metrados para "
             "PresupuestoALF.",
             ["Times New Roman, sin rutas",
              "Cada verificación con su estado en texto",
              "Puntos «A CONFIRMAR» señalados"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un edificio de 4 pisos",
                 "Ejemplo: multifamiliar de 4 pisos en Chiclayo (zona 4, suelo S3), DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 824,
             "Resumen del cálculo y tabla de verificaciones con la demanda, la capacidad y el estado de cada una.",
             "Verificaciones E.070"),
            (img + "ui_muros.jpg", 1500, 824,
             "Muros y vanos del piso: eje, espesor, unidad, portante, confinado y vanos.",
             "Muros y vanos"),
            (img + "ui_planta.jpg", 1500, 844,
             "Planta con los centros de masas y de rigidez, cortantes por piso y columnas de confinamiento.",
             "Planta, cortantes y columnas"),
            (img + "planos_dxf.jpg", 1500, 938,
             "Planos DXF: plantas por piso, cuadros de columnas, soleras y cimientos, y detalles.",
             "Planos DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la marca '
          '«VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra (PDF)</a>.</p>'
        % "tutoriales/Muestra_Memoria_AlbanileriaALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Con un cálculo a mano, una revisión independiente y ETABS",
                 "Cada versión pasa pruebas automáticas con las fórmulas de la E.070 resueltas a mano.")
        + outs([
            ("A MANO", "Coincide", "Vivienda de 2 pisos en Chota calculada a mano por separado: el análisis sísmico y el reparto "
             "coinciden con el programa.", [], " out-hl"),
            ("ETABS", "ΣV por piso < 2 %", "Multifamiliar de 4 pisos modelado en ETABS con muros shell: la cortante de cada piso "
             "coincide a menos de 2 % y la de cada muro, en 12 % en promedio."),
            ("REVISIÓN", "27 hallazgos", "Una revisión independiente de especialista: todos los hallazgos de severidad alta y media "
             "están corregidos y probados."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/Normativa_AlbanileriaALF_1.1.pdf" '
          'target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "Del plano a la memoria en cuatro pasos")
        + steps([
            ("Proyecto y sitio", "Zona, suelo y categoría de la E.030-2026, concretos y capacidad del suelo."),
            ("Pisos y muros", "Importa la planta del DXF o escríbela: alturas, losas, muros, unidades y vanos."),
            ("Calcula", "Análisis sísmico y todas las verificaciones de la E.070 con su estado en texto."),
            ("Exporta", "Memoria Word y PDF, Excel con fórmulas, planos DXF, metrados para PresupuestoALF y modelo de ETABS."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La E.070 «Albañilería» (D.S. N.° 011-2006-VIVIENDA) y la E.030 «Diseño Sismorresistente» de 2026. "
         "Cada regla tiene su artículo y el texto citado en los criterios normativos."),
        ("¿Necesito ETABS?", "No. El programa hace todo el análisis; ETABS solo se usa, si lo tienes, para comparar las cortantes "
         "de cada muro con un modelo de elementos finitos."),
        ("¿Sirve para albañilería armada?", "Esta versión es para albañilería confinada. La armada (Art. 28) viene en la versión 1.1."),
        ("¿Qué pasa con lo que la norma no precisa?", "El programa lo marca «A CONFIRMAR», usa un criterio explicado y lo anota en "
         "la memoria."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por computadora, la "
         "memoria sale sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "AlbanileriaALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/albanileriaalf",
        "description": "Análisis y diseño de edificaciones de albañilería confinada con la E.070 y la E.030-2026: planta desde "
                       "DXF, sismo, verificación de muros, columnas, soleras, cimientos, memoria, planos DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "albanileriaalf",
        "title": "AlbanileriaALF · Albañilería confinada E.070",
        "og_title": "AlbanileriaALF · Análisis y diseño de albañilería confinada (E.070 y E.030-2026)",
        "desc": "Análisis y diseño de edificaciones de albañilería confinada con la E.070 y la E.030-2026: planta desde DXF, "
                "verificación de muros, columnas, soleras, cimientos, memoria, planos DXF y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "AlbanileriaALF para Windows",
            "h1": "Tu edificio de albañilería,",
            "h1em": "verificado muro por muro",
            "lede": "AlbanileriaALF lee la planta de tu DXF, hace el análisis sísmico con la E.030-2026, verifica cada muro con la "
                    "E.070, diseña columnas, soleras y cimientos, y te entrega la memoria, los planos y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>' % p["manual"],
            "meta": ["Windows 10 / 11", "E.070", "E.030-2026"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 824,
                    "alt": "Resultados del multifamiliar de 4 pisos de Chiclayo: cumple, con la tabla de verificaciones E.070.",
                    "cap": "Verificaciones del ejemplo de 4 pisos",
                    "legend": ["Demanda y capacidad", "Estado en texto"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "A mano, revisión y ETABS"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga AlbanileriaALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae dos edificios de ejemplo.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_AlbanileriaALF_1.1.pdf" target="_blank" rel="noopener">'
                    'Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft; ETABS es marca de Computers and Structures, Inc. AlbanileriaALF es un "
              "desarrollo independiente de ALF_BIM y no está afiliado a esas empresas.",
        "jsonld": jsonld,
    }

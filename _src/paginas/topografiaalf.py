"""Página de TopografiaALF (ALF-43). Fuentes: el manual, la normativa, docs/COMPARACION_FASE3.md y las capturas de
la interfaz (camino vecinal de 2 km en Chota, DATOS DE PRUEBA). Preparada el 6-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["topografiaalf"]
    ins = p["instalador"]
    img = "img/topografiaalf/"

    funciones = section(
        sec_head("Qué hace", "Del levantamiento al expediente: superficie, eje, perfil, secciones y volúmenes",
                 "TopografiaALF arma la superficie con tus puntos, diseña el eje y la rasante, calcula las secciones "
                 "y el movimiento de tierras, verifica la DG-2018 y te entrega la memoria, los planos, el Excel y "
                 "los metrados.")
        + outs([
            ("LEVANTAMIENTO", "Tus datos, como vengan", "Puntos CSV o TXT, libreta de estación total, DXF con cotas, "
             "nube LAS o un modelo de elevación para el estudio preliminar.",
             ["Curvatura y refracción", "Factor combinado UTM", "Líneas de quiebre"]),
            ("SUPERFICIE", "TIN y curvas de nivel", "Triangulación restringida a las líneas de quiebre, curvas "
             "maestras e intermedias y cotas en cualquier punto.",
             ["Recorte del borde", "Equidistancia libre", "Planta en UTM"]),
            ("EJE", "Curvas y clotoides", "Curvas circulares y espiral-círculo-espiral, estacado y replanteo; o el "
             "trazo de Google Earth convertido en PI y radios.",
             ["DG-2018 302", "Sobreancho y peralte", "Replanteo polar"]),
            ("RASANTE", "Curvas verticales", "PIV con curvas parabólicas o una rasante preliminar ajustada al terreno "
             "con la pendiente máxima de la norma.",
             ["Visibilidad de parada", "K y longitud mínima", "Perfil con guitarra"]),
            ("VOLÚMENES", "Movimiento de tierras", "Áreas extremas (EG-2013) y prismoidal, diagrama de masas, "
             "compensación, préstamo, eliminación y transporte.",
             ["Taludes Tablas 304.10 y 304.11", "Acarreo libre 120 m", "Factores editables"]),
            ("TAMBIÉN", "Conducciones y plataformas", "Zanja de una línea de conducción con su cama y relleno, y "
             "plataformas con la cota que compensa y sus taludes.",
             ["SaneamientoRuralALF", "HidrologiaVialALF", "PresupuestoALF"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un camino procesado",
                 "Ejemplos: camino vecinal de 2 km en Chota, línea de conducción y plataforma de vivienda, DATOS DE "
                 "PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Cifras clave, planta con curvas de nivel y el eje, y perfil longitudinal con la rasante.",
             "Resultados"),
            (img + "ui_detalle.jpg", 1500, 844,
             "Verificación con la DG-2018: lo que no cumple en rojo, lo que hay que revisar en ámbar y lo que "
             "depende de un valor A CONFIRMAR en violeta.",
             "Verificación DG-2018"),
            (img + "ui_eje.jpg", 1500, 844,
             "Vértices del eje con su radio y su clotoide, o el trazo de un KML convertido en PI.",
             "Eje"),
            (img + "plano_dxf.jpg", 1500, 938,
             "Planos DXF con marco y cajetín: planta topográfica, perfil longitudinal y secciones transversales.",
             "Planos DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_TopografiaALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra soluciones exactas, otra malla independiente, a mano y con una revisión de "
                 "especialista", "Cada versión pasa pruebas automáticas con soluciones exactas dentro de las pruebas.")
        + outs([
            ("GEOMETRÍA", "Exacta", "Clotoide contra la integral de Fresnel (0,000 mm), curvas de nivel contra una "
             "referencia independiente (0,0000 %), plataforma y zanja exactas.", [], " out-hl"),
            ("VOLÚMENES", "±1,3 %", "Movimiento de tierras del camino de Chota contra una malla fina independiente: "
             "corte +0,4 % y relleno +1,3 %."),
            ("PRESUPUESTO", "Todo analizado", "La cadena TopografiaALF → PresupuestoALF con tres casos: explanación, "
             "terraplén, transporte, zanja y el resto de partidas con su análisis de precio."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_TopografiaALF_1.2.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "Del levantamiento a la memoria en seis pasos")
        + steps([
            ("Proyecto", "Camino, línea de conducción o plataforma, y la zona UTM."),
            ("Levantamiento", "Importa los puntos, la libreta, el DXF, la nube LAS o un MDE."),
            ("Eje", "PI con radios y clotoides, o el trazo de Google Earth."),
            ("Rasante", "PIV con curvas verticales, o la preliminar automática."),
            ("Sección", "Calzada, bermas, cuneta, taludes y criterios de la DG-2018."),
            ("Exporta", "Memoria, Excel con fórmulas, planos DXF, KML y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "El Manual de Carreteras «Diseño Geométrico» DG-2018 para el eje, la rasante y la "
         "sección, y la EG-2013 para medir los volúmenes y el transporte. Lo que la norma solo da en figuras (el "
         "peralte para un radio dado) o no fija (los factores de esponjamiento) va marcado A CONFIRMAR y es "
         "editable."),
        ("¿Qué datos de campo lee?", "Puntos en CSV o TXT con el orden de columnas que elijas, la libreta de la "
         "estación total, dibujos DXF con puntos, polilíneas 3D y textos de cota, y nubes LAS. Para un estudio "
         "preliminar, un modelo digital de elevación."),
        ("¿Sirve para saneamiento?", "Sí: calcula el perfil y la zanja de una línea de conducción y exporta las "
         "cotas para SaneamientoRuralALF; también plataformas con sus taludes."),
        ("¿Se conecta con los otros programas?", "Exporta el eje y la rasante para HidrologiaVialALF y "
         "PavimentosALF, las cotas para SaneamientoRuralALF y los metrados para PresupuestoALF."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y los planos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "TopografiaALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/topografiaalf",
        "description": "Procesamiento topográfico con la DG-2018 y la EG-2013: superficie TIN y curvas de nivel, eje "
                       "con curvas y clotoides, rasante, secciones, volúmenes, diagrama de masas, replanteo, "
                       "memoria, planos DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "topografiaalf",
        "title": "TopografiaALF · Topografía y movimiento de tierras DG-2018",
        "og_title": "TopografiaALF · Superficie, eje, rasante, secciones y volúmenes (DG-2018 y EG-2013)",
        "desc": "Procesamiento topográfico con la DG-2018 y la EG-2013: TIN y curvas de nivel, eje con clotoides, "
                "rasante, secciones, volúmenes, diagrama de masas, replanteo, memoria, planos DXF y metrados. Para "
                "Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "TopografiaALF para Windows",
            "h1": "Tu levantamiento,",
            "h1em": "convertido en expediente",
            "lede": "TopografiaALF arma la superficie y las curvas de nivel, diseña el eje y la rasante con la "
                    "DG-2018, calcula las secciones y el movimiento de tierras y te entrega la memoria, los planos y "
                    "los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "DG-2018", "EG-2013", "UTM WGS84"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Resultados del camino de Chota: planta con curvas de nivel, perfil y volúmenes.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "A CONFIRMAR en violeta"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Soluciones exactas, malla independiente y a mano"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel, DXF y KML"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga TopografiaALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: un camino vecinal, una línea de conducción y una plataforma de vivienda.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_TopografiaALF_1.2.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft; Google Earth es marca de Google LLC. TopografiaALF es un "
              "desarrollo independiente de ALF_BIM y no está afiliado a esas empresas ni al MTC.",
        "jsonld": jsonld,
    }

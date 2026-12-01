"""Página de HidrologiaVialALF (ALF-12). Fuentes: VENTA/22_HidrologiaVialALF/6_INTERNO/FICHA_WEB_HidrologiaVialALF.md,
el manual 1.1 y las capturas del ejemplo de Chota. Publicada el 1-dic-2026."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    pid = "hidrologiavialalf"
    p = P[pid]
    ins = p["instalador"]
    img = "img/hidrologiavialalf/"

    funciones = section(
        sec_head("Qué hace", "De la lluvia del SENAMHI a las cunetas y alcantarillas",
                 "HidrologiaVialALF sigue el Manual de Hidrología, Hidráulica y Drenaje del MTC: analiza la lluvia, delimita las "
                 "cuencas que cruzan el eje, calcula los caudales y dimensiona las obras de drenaje de carreteras y caminos vecinales.")
        + outs([
            ("LLUVIA", "Frecuencias y curvas IDF", "Importa la serie del SENAMHI y completa los datos faltantes.",
             ["6 distribuciones con Kolmogorov-Smirnov y chi cuadrado",
              "Curvas IDF de Dyck-Peschke o IILA-SENAMHI-UNI",
              "Periodos de retorno por tipo de obra y vida útil"]),
            ("CUENCAS", "Delimitación automática", "Desde el modelo de elevación y el eje de la vía.",
             ["Modelo SRTM, ALOS o GeoTIFF",
              "Eje en KML, KMZ, DXF o CSV",
              "Área, longitud, pendiente y cobertura de cada cuenca"]),
            ("CAUDALES", "Caudales de diseño", "Tiempo de concentración por varios métodos y el caudal de cada obra.",
             ["Racional, Témez y SCS",
              "Racional modificado para cuencas medianas",
              "Exporta a HEC-HMS"]),
            ("OBRAS", "Cunetas, alcantarillas y badenes", "Con la ubicación de las alcantarillas de alivio.",
             ["Alcantarillas por el método FHWA (como HY-8)",
              "Badenes y zanjas de coronación",
              "Aviso de pontón cuando no cabe una alcantarilla"]),
            ("RASANTE", "Del diseño geométrico", "Lee la rasante en CSV o Excel.",
             ["Largo de cada alcantarilla según su relleno",
              "Material y cauce por quebrada",
              "Fondo del badén"]),
            ("SALIDAS", "Estudio para el expediente", "Memoria, Excel y planos.",
             ["Memoria en Word y PDF",
              "Metrados para PresupuestoALF",
              "DXF de secciones, KML y shapefile"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un camino vecinal de 5 km",
                 "El ejemplo que viene con el programa: un camino vecinal de 5 km al oeste de Chota (Cajamarca), armado con datos públicos.")
        + shots([
            (img + "11_cuencas_delimitadas.jpg", 1500, 844,
             "Cuencas delimitadas automáticamente a lo largo del eje del camino, con su área, pendiente, cobertura y número de curva.",
             "Cuencas delimitadas desde el modelo de elevación"),
            (img + "05_idf.jpg", 1500, 824,
             "Tabla de intensidades y curvas IDF para periodos de retorno de 2 a 500 años.",
             "Curvas intensidad-duración-frecuencia"),
            (img + "07_caudales.jpg", 1500, 824,
             "Tiempos de concentración por varios métodos y caudales de diseño de cada cuenca.",
             "Tiempo de concentración y caudales"),
            (img + "12_obras.jpg", 1500, 844,
             "Obras de drenaje: cuneta, alcantarillas de paso y de alivio, badenes y zanjas de coronación, con el cuadro de obras de arte.",
             "Obras de drenaje"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el cálculo es completo; la memoria, el Excel y los planos llevan la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="tutoriales/Muestra_HidrologiaVialALF.pdf" target="_blank" rel="noopener">'
          'Ver un estudio de muestra (PDF)</a>.</p>',
        "ejemplo")

    pasos = section(
        sec_head("Cómo funciona", "Cuatro pasos, de los datos al estudio")
        + steps([
            ("Proyecto y eje", "Carga el eje de la vía y el modelo de elevación, o abre el ejemplo de Chota."),
            ("Lluvia", "Importa la serie del SENAMHI; el programa elige la distribución y arma las curvas IDF."),
            ("Cuencas y caudales", "Delimita las cuencas que cruzan el eje y calcula el caudal de diseño de cada obra."),
            ("Obras y salidas", "Dimensiona cunetas, alcantarillas y badenes, y exporta la memoria, el Excel, los metrados y los planos."),
        ]),
        "")

    faq_items = [
        ("¿Qué norma usa?", "El Manual de Hidrología, Hidráulica y Drenaje del MTC. Cada criterio está con su referencia en el documento "
         "<a href=\"tutoriales/Normativa_HidrologiaVialALF_1.1.pdf\" target=\"_blank\" rel=\"noopener\">Normativa (PDF)</a>."),
        ("¿De dónde saca la lluvia?", "De la serie de precipitación máxima en 24 horas del SENAMHI que tú importas (Excel o CSV)."),
        ("¿Necesito ArcGIS o Civil 3D?", "No. La delimitación de cuencas se hace dentro del programa con el modelo de elevación."),
        ("¿Se enlaza con otros programas?", "Sí: los metrados van a PresupuestoALF y el eje, el perfil y las cunetas a PavimentosALF."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo en pantalla. Con la licencia, que es por computadora, la memoria, el Excel y "
         "los planos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
        ("¿Quién firma el estudio?", "El ingeniero responsable del estudio. HidrologiaVialALF es una herramienta de cálculo."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "HidrologiaVialALF",
        "applicationCategory": "EngineeringApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/hidrologiavialalf",
        "description": "Estudio de hidrología y drenaje para carreteras y caminos vecinales con el Manual del MTC: lluvia, curvas IDF, "
                       "cuencas, caudales, cunetas, alcantarillas y badenes, con memoria, Excel, metrados y planos.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": pid,
        "title": "HidrologiaVialALF · Hidrología y drenaje para carreteras",
        "og_title": "HidrologiaVialALF · Estudio de hidrología y drenaje con el Manual del MTC",
        "desc": "Estudio de hidrología y drenaje para carreteras y caminos vecinales con el Manual del MTC: lluvia del SENAMHI, curvas IDF, "
                "cuencas automáticas, caudales, cunetas, alcantarillas y badenes, con memoria, Excel, metrados y planos. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "HidrologiaVialALF para Windows",
            "h1": "Hidrología y drenaje de tu vía,",
            "h1em": "con el Manual del MTC",
            "lede": "HidrologiaVialALF lleva la lluvia del SENAMHI a las cunetas, alcantarillas y badenes de carreteras y caminos vecinales: "
                    "curvas IDF, cuencas delimitadas desde el modelo de elevación, caudales de diseño y la memoria del estudio con sus metrados.",
            "cta2": ("#ejemplo", "Ver el ejemplo"),
            "trial": 'Gratis para calcular · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>' % p["manual"],
            "meta": ["Windows 10 / 11", "Manual de Hidrología del MTC", "SENAMHI"],
            "img": {"src": img + "11_cuencas_delimitadas.jpg", "w": 1500, "h": 844,
                    "alt": "Cuencas delimitadas a lo largo del eje de un camino vecinal de Chota.",
                    "cap": "Cuencas del ejemplo de Chota", "legend": ["Curvas IDF", "Alcantarillas FHWA"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#funciones", "bolt", "Cuencas automáticas", "Desde SRTM, ALOS o GeoTIFF"),
            ("#ejemplo", "doc", "Estudio para el expediente", "Word, PDF, Excel, DXF y KML"),
        ],
        "secciones": [funciones, ejemplo, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga HidrologiaVialALF",
        "dl_texto": "Instalador para Windows 10 y 11 de 64 bits. Trae el ejemplo del camino vecinal de Chota.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_HidrologiaVialALF_1.1.pdf" target="_blank" rel="noopener">Normativa (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "HEC-HMS es software del U.S. Army Corps of Engineers; HY-8 es de la FHWA. Word y Excel son marcas de Microsoft. "
              "HidrologiaVialALF es un desarrollo independiente de ALF_BIM y no está afiliado a ellos.",
        "jsonld": jsonld,
    }

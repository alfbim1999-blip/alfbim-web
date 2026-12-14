"""Página de DrenajePluvialALF (ALF-52). Fuentes: el manual, la normativa, docs/comparacion_swmm.json y las capturas
de la interfaz (habilitación urbana de Chota, DATOS DE PRUEBA). Preparada el 9-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["drenajepluvialalf"]
    ins = p["instalador"]
    img = "img/drenajepluvialalf/"

    funciones = section(
        sec_head("Qué hace", "El drenaje de la calle, de la lluvia a la memoria",
                 "DrenajePluvialALF toma la curva IDF, calcula los caudales por el método racional, verifica cunetas "
                 "y sumideros con HEC-22, diseña los colectores con la CE.040 y te entrega la memoria, los planos, "
                 "el Excel, la red para SWMM y los metrados.")
        + outs([
            ("LLUVIA", "Curva IDF", "Importa el proyecto de HidrologiaVialALF, una tabla del estudio hidrológico o "
             "la ecuación I = K·T^m/D^n.", ["HidrologiaVialALF", "Tr 2 a 10 años", "Tr ≥ 25 años"]),
            ("ESCORRENTÍA", "Método racional", "Subcuencas con el C de la Tabla 1.a según el período de retorno, "
             "tiempo de concentración y aviso sobre 0,5 y 3 km².", ["CE.040 Tabla 1.a", "Kirpich, FAA, Kerby",
                                                                    "tc ≥ 10 min"]),
            ("CALLES", "Cunetas e inundación", "Cuneta triangular o compuesta, ancho de inundación admisible y "
             "drenaje mayor contra el sardinel.", ["HEC-22", "CE.040 15.4", "CE.010"]),
            ("SUMIDEROS", "Eficiencia de captación", "Rejilla, ventana o mixto, en pendiente o en punto bajo, con "
             "colmatación y depresión local; lo que pasa sigue al siguiente.", ["HEC-22", "CE.040 20.1",
                                                                              "Punto bajo"]),
            ("COLECTORES", "Manning y buzones", "Diámetro y pendiente con D ≥ 450 mm, y/D ≤ 0,80 y V ≥ 0,90 m/s; "
             "buzones, caídas, separación y descarga.", ["CE.040 18", "Perfil", "SWMM"]),
            ("ENTREGA", "Memoria, planos y metrados", "Word y PDF, Excel con fórmulas vivas, planos DXF con perfiles "
             "y metrados en formato S10.", ["PresupuestoALF", "EPA SWMM", "DXF"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una habilitación calculada",
                 "Ejemplos: habilitación urbana en Chota, avenida en Cajamarca con punto bajo y red de prueba "
                 "comparada con SWMM, DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Caudal a la descarga, captación, inundación máxima, planta y perfil del colector principal.",
             "Resultados"),
            (img + "ui_detalle.jpg", 1500, 844,
             "Sumideros, colectores y buzones con su estado: lo que no cumple en rojo.",
             "Verificación"),
            (img + "ui_superficie.jpg", 1500, 844,
             "Calles, subcuencas con sus coberturas y sumideros encadenados.",
             "Calles y sumideros"),
            (img + "plano_dxf.jpg", 1500, 656,
             "Planos DXF con marco y cajetín: planta, perfiles longitudinales y detalles típicos.",
             "Planos DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_DrenajePluvialALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra SWMM, HEC-22, a mano y con una revisión de especialista",
                 "Cada versión pasa pruebas automáticas con los ejemplos resueltos de HEC-22.")
        + outs([
            ("EPA SWMM 5.2", "< 0,2 %", "Las tres redes de ejemplo resueltas también con SWMM en onda cinemática: "
             "caudales, tirantes y velocidades.", [], " out-hl"),
            ("HEC-22", "Igual", "Cunetas, rejillas y ventanas en pendiente y en punto bajo contra los ejemplos "
             "resueltos del manual de la FHWA."),
            ("REVISIÓN", "Revisado", "Cálculo a mano independiente de los ejemplos y revisión de especialista "
             "frente a la CE.040."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_DrenajePluvialALF_1.2.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De la lluvia a la memoria en seis pasos")
        + steps([
            ("Proyecto", "Nombre, ubicación y períodos de retorno."),
            ("Lluvia", "IDF de HidrologiaVialALF, tabla o ecuación."),
            ("Calles", "Cunetas, subcuencas y sumideros."),
            ("Colectores", "Buzones y tramos; D y S los elige el programa."),
            ("Calcula", "Caudales, captación, inundación y Manning."),
            ("Exporta", "Memoria, Excel, planos DXF, SWMM y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La Norma CE.040 Drenaje Pluvial del RNE (RM 126-2021-VIVIENDA), que reemplazó a la "
         "OS.060, y la CE.010 para la calle. Sumideros y cunetas con el manual HEC-22 de la FHWA. Lo que la norma no "
         "fija va marcado A CONFIRMAR y es editable."),
        ("¿Sirve para cuencas grandes?", "El método racional se usa hasta 3 km². Para cuencas mayores o con "
         "almacenamiento, exporta la red a SWMM y calcula con hidrogramas."),
        ("¿Reemplaza a SWMM?", "Diseña en régimen permanente con el método racional y exporta el archivo .inp para "
         "que revises la red con onda dinámica en SWMM."),
        ("¿Se conecta con los otros programas?", "Toma la curva IDF de HidrologiaVialALF y exporta los metrados "
         "para PresupuestoALF."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y los planos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "DrenajePluvialALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/drenajepluvialalf",
        "description": "Drenaje pluvial urbano con la Norma CE.040 del RNE: curva IDF, método racional, cunetas y "
                       "sumideros HEC-22, colectores por Manning, buzones, memoria, planos DXF, SWMM y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "drenajepluvialalf",
        "title": "DrenajePluvialALF · Drenaje pluvial urbano con la CE.040",
        "og_title": "DrenajePluvialALF · Cunetas, sumideros y colectores pluviales con el RNE",
        "desc": "Drenaje pluvial urbano con la Norma CE.040: curva IDF, método racional, cunetas y sumideros HEC-22, "
                "colectores por Manning, buzones, memoria, planos DXF, SWMM y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "DrenajePluvialALF para Windows",
            "h1": "El drenaje pluvial de tus calles,",
            "h1em": "calculado con la CE.040",
            "lede": "DrenajePluvialALF calcula los caudales por el método racional, verifica cunetas y sumideros con "
                    "HEC-22, diseña los colectores y te entrega la memoria, los planos, la red para SWMM y los "
                    "metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "CE.040", "HEC-22", "SWMM"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Resultados de la habilitación de Chota: caudal, captación, planta y perfil.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "A CONFIRMAR editable"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "SWMM, HEC-22 y a mano"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel, DXF e INP"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga DrenajePluvialALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: una habilitación urbana, una avenida con punto bajo y una red de prueba.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_DrenajePluvialALF_1.2.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft. EPA SWMM es un programa de la EPA de los Estados Unidos; HEC-22 "
              "es un manual de la FHWA. DrenajePluvialALF es un desarrollo independiente de ALF_BIM y no está "
              "afiliado a esas entidades ni al Ministerio de Vivienda.",
        "jsonld": jsonld,
    }

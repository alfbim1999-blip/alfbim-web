"""Página de PuentesALF (ALF-33). Fuentes: VENTA/28_PuentesALF/6_INTERNO/FICHA_WEB_PuentesALF.md, el manual 1.0 (capturas) y la muestra. Preparada el 2-dic-2026, sin publicar."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    pid = "puentesalf"
    p = P[pid]
    ins = p["instalador"]
    img = "img/puentesalf/"

    funciones = section(
        sec_head("Qué hace", "Puentes de concreto, del ancho de calzada a los planos",
                 "Puente losa y puente de vigas T con losa, de uno o varios tramos, con el Manual de Puentes del MTC (2018).")
        + outs([
            ("CARGAS", "HL-93 y más", "Con el Manual de Puentes.",
             ["Camión, tándem y carril; presencia múltiple e IM",
              "Frenado, viento, temperatura y peatonal",
              "Sismo con el espectro del Manual"]),
            ("ANÁLISIS", "Líneas de influencia", "Envolventes del tren de cargas móvil.",
             ["Parrilla 3D propia",
              "Factor de distribución de cada viga",
              "Resistencia, Servicio, Evento Extremo y Fatiga"]),
            ("SUPERESTRUCTURA", "Losa, vigas y diafragmas", "Flexión, corte y fisuración.",
             ["Losa por franjas",
              "Vigas T interiores y exteriores",
              "Diafragmas"]),
            ("APOYOS", "Elastómero", "Método A o B.",
             ["Deformación, rotación y estabilidad",
              "Desplazamiento sísmico",
              "Ancho de asiento N"]),
            ("SUBESTRUCTURA", "Estribos y pilares", "Con Mononobe-Okabe.",
             ["Estabilidad y presiones",
              "Pantalla y zapata",
              "Pilares de varios tramos"]),
            ("SALIDAS", "Memoria, Excel y planos", "En Times New Roman, sin rutas de la PC.",
             ["Memoria en Word y PDF",
              "Planos DXF: planta, elevación, sección, armados y estribo",
              "Metrados para PresupuestoALF y modelo de SAP2000"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un puente viga-losa de 20 m",
                 "Los ejemplos que vienen con el programa (datos de prueba): puente losa de 8 m en Chota, viga-losa de 20 m y dos tramos de 15 m.")
        + shots([
            (img + "diseno.jpg", 1500, 844, "Diseño de losa, vigas interiores y exteriores, y estabilidad del estribo con cada combinación.", "Diseño y estribos"),
            (img + "geometria.jpg", 1500, 824, "Geometría y materiales del puente viga-losa de 20 m.", "Geometría"),
            (img + "resultados.jpg", 1500, 824, "Envolventes del tren de cargas HL-93 por líneas de influencia.", "Envolventes"),
            (img + "losa.jpg", 1500, 844, "Puente losa de 8 m en Chota.", "Puente losa"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el cálculo es completo; la memoria lleva la marca «VERSIÓN DE EVALUACIÓN». '
          '<a href="tutoriales/Muestra_PuentesALF.pdf" target="_blank" rel="noopener">Ver una memoria de muestra (PDF)</a>.</p>',
        "ejemplo")

    pasos = section(
        sec_head("Cómo funciona", "Cuatro pasos")
        + steps([
            ("Geometría", "Tipo de puente, luces, calzada, veredas, barreras y vigas."),
            ("Sitio y cargas", "Región, sismo, suelo y nivel de aguas."),
            ("Apoyos y subestructura", "Apoyos de elastómero, estribos y pilares."),
            ("Calcula y exporta", "Memoria, Excel, planos DXF, metrados y SAP2000."),
        ]),
        "")

    faq_items = [
        ("¿Qué norma usa?", "El Manual de Puentes del MTC (2018), basado en AASHTO LRFD. Los criterios están en el documento "
         "<a href=\"tutoriales/Normativa_PuentesALF_1.0.pdf\" target=\"_blank\" rel=\"noopener\">Normativa (PDF)</a>."),
        ("¿Qué puentes cubre?", "Puente losa y puente de vigas T de concreto armado con losa, de uno o varios tramos. Los puentes presforzados quedan para una "
         "versión futura."),
        ("¿Qué límites tiene?", "La colisión sobre la barrera vale solo con los datos reales de la barrera. En el pilar faltan Resistencia III/V, el corte del "
         "fuste y el confinamiento. Los pernos de anclaje sísmico de los apoyos no se diseñan: la memoria dice «NO VERIFICADO» si hacen falta."),
        ("¿Calcula la socavación?", "No. El nivel de aguas y la socavación se ingresan como datos; puedes sacarlos con HidrologiaVialALF."),
        ("¿Necesito SAP2000?", "No. PuentesALF tiene su propio análisis; el modelo de SAP2000 es para revisar."),
        ("¿Quién firma la memoria?", "El ingeniero civil colegiado responsable. PuentesALF es una herramienta de cálculo."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "PuentesALF",
        "applicationCategory": "EngineeringApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/puentesalf",
        "description": "Análisis y diseño de puentes losa y de vigas T de concreto armado según el Manual de Puentes del MTC.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": pid,
        "title": "PuentesALF · Puentes de concreto con el Manual de Puentes del MTC",
        "og_title": "PuentesALF · Análisis y diseño de puentes de concreto",
        "desc": "Análisis y diseño de puentes losa y de vigas T de concreto armado según el Manual de Puentes del MTC (2018): HL-93, losa, vigas, "
                "apoyos, estribos y pilares, con memoria, planos DXF y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "PuentesALF para Windows",
            "h1": "Puentes de concreto,",
            "h1em": "con el Manual del MTC",
            "lede": "PuentesALF analiza y diseña puentes losa y de vigas T: carga HL-93 con líneas de influencia, losa, vigas, diafragmas, "
                    "apoyos de elastómero, estribos y pilares, con la memoria, los planos DXF y los metrados.",
            "cta2": ("#ejemplo", "Ver el ejemplo"),
            "trial": 'Gratis para calcular · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>' % p["manual"],
            "meta": ["Windows 10 / 11", "Manual de Puentes MTC", "HL-93"],
            "img": {"src": img + "diseno.jpg", "w": 1500, "h": 844,
                    "alt": "Diseño de un puente viga-losa de 20 m con la estabilidad del estribo.",
                    "cap": "Puente viga-losa de 20 m · ejemplo", "legend": ["Superestructura", "Estribos"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#funciones", "bolt", "HL-93", "Líneas de influencia y envolventes"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga PuentesALF",
        "dl_texto": "Instalador para Windows 10 y 11 de 64 bits. Trae los tres puentes de ejemplo.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_PuentesALF_1.0.pdf" target="_blank" rel="noopener">Normativa (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "SAP2000 es marca de Computers and Structures, Inc. PuentesALF es un desarrollo independiente de ALF_BIM y no está afiliado a ella.",
        "jsonld": jsonld,
    }

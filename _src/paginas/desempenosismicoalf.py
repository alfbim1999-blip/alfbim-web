"""Página de DesempenoSismicoALF (ALF-31). Fuentes: VENTA/26_DesempenoSismicoALF/6_INTERNO/FICHA_WEB_DesempenoSismicoALF.md, el manual 1.0 (capturas) y la muestra. Preparada el 2-dic-2026, sin publicar."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    pid = "desempenosismicoalf"
    p = P[pid]
    ins = p["instalador"]
    img = "img/desempenosismicoalf/"

    funciones = section(
        sec_head("Qué hace", "Del modelo de ETABS al informe de desempeño",
                 "Evaluación sísmica por desempeño de edificios de concreto armado y albañilería confinada con la E.030-2026: "
                 "pushover con punto de desempeño y tiempo-historia no lineal con las verificaciones de los artículos 46 a 49.")
        + outs([
            ("MODELO", "Importa de ETABS", "Por su API, sin volver a dibujar.",
             ["Pórticos con brazos rígidos y liberaciones",
              "Muros, diafragmas y masas del peso sísmico",
              "Cargas de gravedad"]),
            ("RÓTULAS", "Desde el refuerzo", "Vigas, columnas y muros.",
             ["Curvas del NIST GCR 17-917-45",
              "Albañilería confinada con la E.070",
              "Muros de concreto con flexión y corte"]),
            ("PUSHOVER", "Curva de capacidad", "En X e Y, con P-Δ.",
             ["Punto de desempeño (FEMA 440)",
              "Nivel de cada rótula: OI, SV, PC",
              "Rotación con caída del 30 % (Art. 49.3)"]),
            ("TIEMPO-HISTORIA", "No lineal, E.030 Art. 46–49", "Con los registros que cargues.",
             ["Escalamiento del Art. 47",
              "Histéresis con degradación y estrechamiento",
              "Derivas ≤ 1.25 × Tabla N.° 14"]),
            ("INFORME", "Word y PDF", "En Times New Roman, con figuras y tablas.",
             ["Curvas, rótulas y derivas",
              "Lista de valores A CONFIRMAR",
              "Sin rutas de la PC"]),
            ("VALIDADO", "ETABS y OpenSees", "Motor propio con casos de prueba.",
             ["Pushover igual a OpenSees",
              "Tiempo-historia dentro del 1 %",
              "Revisión independiente de cada versión"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un edificio de 6 pisos",
                 "El ejemplo que viene con el programa: edificio aporticado de 6 pisos (datos de prueba, registros simulados).")
        + shots([
            (img + "pushover.jpg", 1500, 824, "Curva de capacidad en X con el punto de desempeño por el método de coeficientes de FEMA 440.", "Pushover y punto de desempeño"),
            (img + "rotulas.jpg", 1500, 844, "Rótulas en el punto de desempeño con su nivel de desempeño en el modelo.", "Rótulas y niveles"),
            (img + "tiempohistoria.jpg", 1500, 824, "Tiempo-historia no lineal con los pares de registros escalados y las verificaciones del Art. 49.", "Tiempo-historia"),
            (img + "modelo.jpg", 1500, 824, "Modelo importado de ETABS: pórticos, diafragmas y masas.", "Modelo importado"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el cálculo es completo; el informe lleva la marca «VERSIÓN DE EVALUACIÓN». '
          '<a href="tutoriales/Muestra_DesempenoSismicoALF.pdf" target="_blank" rel="noopener">Ver un informe de muestra (PDF)</a>.</p>',
        "ejemplo")

    pasos = section(
        sec_head("Cómo funciona", "Cuatro pasos")
        + steps([
            ("Importa", "Abre el modelo de ETABS o un proyecto .alfds."),
            ("Refuerzo y muros", "Revisa el refuerzo de cada sección y los muros; las rótulas salen solas."),
            ("Analiza", "Pushover en X e Y y, si cargas registros, tiempo-historia no lineal."),
            ("Informe", "Word y PDF con curvas, rótulas, derivas y verificaciones."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La E.030-2026 (artículos 46 a 49), la E.070 para la albañilería, el NIST GCR 17-917-45 para las rótulas de concreto y FEMA 440 "
         "para el punto de desempeño. Los criterios están en el documento <a href=\"tutoriales/Normativa_DesempenoSismicoALF_1.0.pdf\" target=\"_blank\" "
         "rel=\"noopener\">Normativa (PDF)</a>."),
        ("¿Reemplaza al análisis de la E.030?", "No. Es una evaluación complementaria (Art. 46.1). El diseño sigue siendo el de la E.030 con su análisis "
         "modal espectral."),
        ("¿Trae registros sísmicos?", "No. Cargas los registros de tu proyecto; los del ejemplo son simulados y solo sirven para ver el programa."),
        ("¿Qué límites tiene?", "La albañilería confinada usa curvas adaptadas, sin calibrar con ensayos peruanos, y los elementos que quedan elásticos se "
         "listan como «No verificado». El informe marca los valores A CONFIRMAR."),
        ("¿Necesito ETABS?", "Para importar el modelo, sí (versión 19 o superior). El análisis lo hace DesempenoSismicoALF con su propio motor."),
        ("¿Quién firma el informe?", "El ingeniero civil colegiado responsable. DesempenoSismicoALF es una herramienta de cálculo."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "DesempenoSismicoALF",
        "applicationCategory": "EngineeringApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/desempenosismicoalf",
        "description": "Evaluación sísmica por desempeño con la E.030-2026: pushover con punto de desempeño y tiempo-historia no lineal.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": pid,
        "title": "DesempenoSismicoALF · Pushover y tiempo-historia con la E.030-2026",
        "og_title": "DesempenoSismicoALF · Evaluación sísmica por desempeño",
        "desc": "Evaluación sísmica por desempeño de edificios de concreto armado y albañilería confinada con la E.030-2026: pushover con punto de "
                "desempeño (FEMA 440) y tiempo-historia no lineal, desde el modelo de ETABS. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "DesempenoSismicoALF para Windows",
            "h1": "Desempeño sísmico,",
            "h1em": "con la E.030-2026",
            "lede": "DesempenoSismicoALF importa tu modelo de ETABS, arma las rótulas desde el refuerzo y hace el pushover con el punto de "
                    "desempeño y el tiempo-historia no lineal con las verificaciones de los artículos 46 a 49, hasta el informe.",
            "cta2": ("#ejemplo", "Ver el ejemplo"),
            "trial": 'Gratis para calcular · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>' % p["manual"],
            "meta": ["Windows 10 / 11", "E.030-2026 · E.070", "FEMA 440 · NIST GCR"],
            "img": {"src": img + "pushover.jpg", "w": 1500, "h": 824,
                    "alt": "Curva de capacidad de un edificio de 6 pisos con su punto de desempeño.",
                    "cap": "Edificio de 6 pisos · ejemplo", "legend": ["Curva de capacidad", "Punto de desempeño"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#funciones", "bolt", "Pushover y tiempo-historia", "E.030-2026 Art. 46–49"),
            ("#ejemplo", "doc", "Informe", "Word y PDF"),
        ],
        "secciones": [funciones, ejemplo, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga DesempenoSismicoALF",
        "dl_texto": "Instalador para Windows 10 y 11 de 64 bits. Trae el ejemplo del edificio de 6 pisos.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_DesempenoSismicoALF_1.0.pdf" target="_blank" rel="noopener">Normativa (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "ETABS es marca de Computers and Structures, Inc. DesempenoSismicoALF es un desarrollo independiente de ALF_BIM y no está afiliado a ella.",
        "jsonld": jsonld,
    }

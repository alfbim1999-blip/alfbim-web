"""Página de TallerALF (ALF-40). Fuentes: el manual, la normativa, docs/ALF-40_TallerALF_casos_de_prueba.md,
docs/revision/ y las capturas de la interfaz (almacén de Chiclayo, DATOS DE PRUEBA). Preparada el 6-dic-2026; no
publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["talleralf"]
    ins = p["instalador"]
    img = "img/talleralf/"

    funciones = section(
        sec_head("Qué hace", "Del modelo calculado al taller",
                 "TallerALF toma la nave, el techo o el entrepiso que ya diseñaste y entrega los planos de taller, las "
                 "marcas, el corte, las listas y el plan de montaje que pide la E.090 en su capítulo 13.")
        + outs([
            ("DESPIECE", "Cada pieza con sus medidas", "Barras con largo de corte, ingletes, destajes y agujeros con "
             "cara y gramil; planchas con su contorno.",
             ["Cartelas, empalmes y presillas",
              "Rigidizadores y clips",
              "Bridas curvas con radio u ordenadas"]),
            ("MARCAS", "Piezas y ensambles iguales", "Una marca por pieza igual y una marca de montaje por "
             "ensamble igual, con volteo y espejo.",
             ["a1, p3, w1 en las piezas",
              "T1, C1, V2 en los ensambles",
              "Cantidades por marca"]),
            ("REVISIÓN", "Lo que no se puede fabricar", "Revisa borde, paso, sitio de la tuerca y filetes de lo que "
             "recibe (E.090 cap. 10) y lo avisa.",
             ["«NO FABRICABLE ASÍ» en la pieza",
              "Corte térmico si no se puede cizallar",
              "Vuelve al programa de origen"]),
            ("CORTE", "Barras y planchas", "Corte óptimo de barras de 6, 9 y 12 m y anidado de planchas en hojas "
             "comerciales.",
             ["Desperdicio y retazos",
              "Ancho de sierra y roladora",
              "CSV para la máquina"]),
            ("LISTAS", "Compras y montaje", "Materiales a comprar, pernos con el extra de obra, soldadura, pintura y "
             "plan de montaje por ejes.",
             ["Pieza más pesada e izaje",
              "Arriostramiento provisional",
              "Tolerancias y anclajes"]),
            ("ENTREGA", "Láminas A3", "Planos de montaje, ensambles, piezas y corte en DXF y PDF, Excel y metrados "
             "para PresupuestoALF.",
             ["Cajetín con tus datos",
              "Símbolos de soldadura",
              "Times New Roman y coma decimal"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una nave despiezada",
                 "Ejemplo: almacén de pórticos W en Chiclayo, DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Cifras clave: acero del despiece y a comprar, marcas, pernos y pieza más pesada; comparación con el "
             "metrado de NavesALF.",
             "Despiece y corte"),
            (img + "ui_corte.jpg", 1500, 844,
             "Barras a comprar por perfil con su desperdicio y el mínimo teórico.",
             "Corte de barras"),
            (img + "lamina_ensamble.jpg", 1500, 1061,
             "Ensamble de una columna: piezas, ubicación de las piezas adheridas, pernos y soldaduras.",
             "Lámina de ensamble"),
            (img + "lamina_montaje.jpg", 1500, 1061,
             "Planta de montaje con marcas, secuencia, izaje, tolerancias y plantilla de anclajes.",
             "Lámina de montaje"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; los planos y listas '
          'llevan la marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver los planos de '
          'muestra (PDF)</a>.</p>' % "tutoriales/Muestra_Planos_TallerALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra los metrados, a mano y con un especialista en fabricación",
                 "Cada versión pasa pruebas automáticas con cuentas a mano de corte, kg y marcas.")
        + outs([
            ("METRADOS", "−2,2 a +0,2 %", "Los perfiles del despiece contra el metrado de NavesALF en un techo de "
             "tijerales y un almacén de pórticos; vigas del entrepiso −0,4 % contra LosaceroALF.", [], " out-hl"),
            ("A MANO", "Corte, kg y marcas", "Un verificador independiente resolvió a mano el corte de barras, los kg "
             "y dos marcas completas."),
            ("TALLER", "37 observaciones", "Un especialista en fabricación y montaje revisó los planos: todas sus "
             "observaciones están atendidas."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_TallerALF_1.2.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "Del modelo al taller en cinco pasos")
        + steps([
            ("Entrada", "El .alfcx de ConexionesALF, el .alfnv de NavesALF o el .alfls de LosaceroALF."),
            ("Cajetín", "Proyecto, cliente, lugar y proyectista para cada lámina."),
            ("Opciones", "Barras y planchas del mercado, sierra, retazos, pintura e izaje."),
            ("Despiece", "Marcas, corte, listas, avisos y plan de montaje."),
            ("Exporta", "Láminas DXF y PDF, Excel, metrados y CSV para CNC."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La E.090 «Estructuras Metálicas», capítulo 13 (fabricación y montaje) y las tablas de "
         "agujeros, bordes y filetes del capítulo 10. Lo que no fija (símbolos de soldadura, práctica de montaje, "
         "tolerancias de laminación) viene de AISC 303, AWS y ASTM A6 y está marcado REFERENCIA."),
        ("¿Diseña las uniones?", "No: las diseña ConexionesALF. TallerALF las dibuja y revisa que se puedan fabricar; "
         "si algo no cumple, lo avisa para corregirlo en ConexionesALF."),
        ("¿Sirve sin ConexionesALF?", "Sí, con el .alfnv de NavesALF salen las barras, el corte y el montaje; las "
         "planchas, pernos y soldaduras de las uniones vienen del .alfcx."),
        ("¿Trabaja con máquinas CNC?", "Entrega CSV con los largos, cortes y agujeros de las barras y el anidado de "
         "las planchas. No genera archivos DSTV/NC1."),
        ("¿Qué incluye la versión gratuita?", "Todo el despiece y todas las salidas. Con la licencia, que es por "
         "computadora, los planos y listas salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "TallerALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/talleralf",
        "description": "Planos de taller, marcado de piezas, corte de barras y planchas, listas de materiales, pernos y "
                       "soldadura y plan de montaje de estructuras de acero según la E.090.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "talleralf",
        "title": "TallerALF · Planos de taller y corte de estructuras de acero E.090",
        "og_title": "TallerALF · Planos de taller, marcado, corte y montaje (E.090)",
        "desc": "Planos de taller, marcado de piezas, corte óptimo de barras y planchas, listas y plan de montaje de "
                "estructuras de acero desde NavesALF, ConexionesALF y LosaceroALF. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "TallerALF para Windows",
            "h1": "Tu estructura de acero,",
            "h1em": "lista para el taller",
            "lede": "TallerALF convierte la nave, el techo o el entrepiso que ya calculaste en planos de taller por "
                    "marca, corte óptimo de barras y planchas, listas de compra, pernos y soldadura, y un plan de "
                    "montaje, según la E.090.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "E.090 cap. 13", "DXF y PDF", "CNC"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Despiece del almacén: acero, compra, marcas, pernos y pieza más pesada.",
                    "cap": "Despiece del ejemplo",
                    "legend": ["Comparación con el metrado", "Avisos para el taller"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Metrados, a mano y en taller"),
            ("#ejemplo", "doc", "Planos y listas", "DXF, PDF, Excel y CSV"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga TallerALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python, AutoCAD ni permisos de administrador. Trae "
                    "tres ejemplos: un techo de tijerales, un almacén de pórticos W y un mezzanine.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_TallerALF_1.2.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel es marca de Microsoft; AutoCAD es marca de Autodesk. TallerALF es un desarrollo independiente de "
              "ALF_BIM y no está afiliado a esas empresas.",
        "jsonld": jsonld,
    }

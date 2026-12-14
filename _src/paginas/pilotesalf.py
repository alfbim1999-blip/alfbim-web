"""Página de PilotesALF (ALF-42). Fuentes: el manual, la normativa, docs/comparacion/COMPARACION_FHWA.md y las capturas
de la interfaz (edificio de 6 pisos sobre arcilla blanda con cabezales de 4 pilotes, DATOS DE PRUEBA). Preparada el
6-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["pilotesalf"]
    ins = p["instalador"]
    img = "img/pilotesalf/"

    funciones = section(
        sec_head("Qué hace", "La cimentación profunda completa, del perfil del suelo al plano",
                 "PilotesALF calcula la capacidad de los pilotes perforados e hincados, revisa el grupo, el "
                 "asentamiento y la carga lateral, diseña el pilote y el cabezal con la E.060 y te entrega la "
                 "memoria, el plano, el Excel y los metrados.")
        + outs([
            ("AXIAL", "Capacidad E.050", "Fricción α, β y por N60, punta en arena, arcilla o roca, el estrato débil "
             "bajo la punta, la socavación y la napa.",
             ["Perforados e hincados", "Compresión y tracción", "Métodos FHWA editables"]),
            ("FRICCIÓN NEGATIVA", "Plano neutro", "Arrastre del relleno o de la arcilla que se consolida, con el "
             "chequeo estructural y geotécnico.",
             ["Largo plazo", "Plano neutro", "Con aviso si falta φ'"]),
            ("GRUPO", "Reparto y eficiencia", "Reacción de cada pilote con los momentos de la columna, eficiencia de "
             "grupo y falla en bloque, con y sin sismo.",
             ["Cabezal rígido", "Tracción por sismo", "Separación mínima"]),
            ("ASENTAMIENTO", "Aislado y grupo", "Vesic para el pilote aislado y zapata equivalente para el grupo; "
             "rige el mayor.",
             ["Reparto de la carga", "Límite editable", "Por apoyo"]),
            ("LATERAL", "Curvas p-y", "Matlock, Reese y API, estáticas o cíclicas, con multiplicadores de grupo: "
             "desplazamiento, momento y corte en profundidad.",
             ["Cabeza libre o empotrada", "Diagramas", "Empotramiento"]),
            ("DISEÑO", "Pilote y cabezal", "Flexocompresión con el diagrama de interacción, espiral y zona confinada; "
             "cabezal por flexión, corte, punzonamiento y anclajes.",
             ["E.060", "Zonas 3 y 4", "Memoria, Excel, DXF y metrados"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una cimentación calculada",
                 "Ejemplos: estribo de puente sobre pilares perforados, edificio sobre arcilla blanda con cabezales "
                 "de 4 pilotes y nave con pilotes hincados, DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 900,
             "Cifras clave y tabla de apoyos con la capacidad, la reacción máxima, el asentamiento y el estado.",
             "Resultados"),
            (img + "ui_detalle.jpg", 1500, 900,
             "Perfil con la capacidad, planta del grupo, análisis lateral, diagrama de interacción y las "
             "verificaciones; en violeta las que dependen de un valor A CONFIRMAR.",
             "Detalle de un apoyo"),
            (img + "ui_suelo.jpg", 1500, 900,
             "Perfil del suelo por estratos, con la napa, la socavación y los estratos que se consolidan.",
             "Perfil del suelo"),
            (img + "plano_dxf.jpg", 1500, 938,
             "Plano DXF: planta del grupo, corte del cabezal, elevación y sección del pilote y lista de armados.",
             "Plano DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_PilotesALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra los ejemplos de la FHWA, SAP2000, a mano y con una revisión de especialista",
                 "Cada versión pasa pruebas automáticas con cuentas a mano dentro de las pruebas.")
        + outs([
            ("FHWA", "24 cifras", "Ejemplos resueltos de la GEC 10: coeficientes, fricción unitaria y punta a menos "
             "de 1 %; momento lateral a ±0,5 %.", [], " out-hl"),
            ("SAP2000", "Pilote sobre resortes", "La misma deflexión y el mismo momento que SAP2000 con cabeza "
             "libre y empotrada."),
            ("PRESUPUESTO", "Todo analizado", "La cadena PilotesALF → PresupuestoALF con tres casos: perforación, "
             "hincado, descabezado y el resto de partidas con su análisis de precio."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_PilotesALF_1.3.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "Del estudio de suelos a la memoria en cinco pasos")
        + steps([
            ("Proyecto", "Factores de seguridad, límites, zona sísmica y precios."),
            ("Suelo", "Estratos del EMS, napa y socavación."),
            ("Pilote", "Perforado o hincado, sección, longitud y materiales."),
            ("Apoyos", "Grupo, cabezal y cargas, o tráelas de Excel, CimentacionesALF, PuentesALF o ETABS."),
            ("Exporta", "Memoria Word y PDF, Excel con fórmulas, plano DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La E.050 «Suelos y Cimentaciones» para la capacidad, el grupo y el asentamiento, la E.060 "
         "«Concreto Armado» para el pilote y el cabezal, y la E.030-2026 para el sismo. La E.050 pide métodos "
         "estáticos sin fijar cuál: el programa usa los de la FHWA, marcados A CONFIRMAR y editables."),
        ("¿Qué pilotes calcula?", "Pilotes verticales perforados (vaciados en sitio) e hincados, circulares o "
         "cuadrados, aislados o en grupo bajo un cabezal rígido."),
        ("¿De dónde salen los datos del suelo?", "Del estudio de mecánica de suelos (EMS). El programa no inventa "
         "parámetros: solo estima φ' a partir de N60 cuando falta, y lo avisa."),
        ("¿Puedo traer las cargas de otro programa?", "Sí: de un Excel con la plantilla, de CimentacionesALF, de "
         "PuentesALF (estribos y pilares) o de ETABS."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y el plano salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "PilotesALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/pilotesalf",
        "description": "Pilotes perforados e hincados y cabezales con la E.050, la E.060 y la E.030-2026: capacidad "
                       "axial, fricción negativa, grupo, asentamiento, carga lateral p-y, memoria, plano DXF y "
                       "metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "pilotesalf",
        "title": "PilotesALF · Pilotes y cabezales E.050 y E.060",
        "og_title": "PilotesALF · Pilotes perforados e hincados y cabezales (E.050, E.060 y E.030-2026)",
        "desc": "Pilotes perforados e hincados y cabezales con la E.050, la E.060 y la E.030-2026: capacidad axial, "
                "fricción negativa, grupo, asentamiento, carga lateral p-y, memoria, plano DXF y metrados. Para "
                "Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "PilotesALF para Windows",
            "h1": "Tus pilotes y cabezales,",
            "h1em": "del estudio de suelos al plano",
            "lede": "PilotesALF calcula la capacidad axial con la E.050, la fricción negativa, el grupo, el "
                    "asentamiento y la carga lateral, diseña el pilote y el cabezal con la E.060 y te entrega la "
                    "memoria, el plano y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "E.050", "E.060", "E.030-2026"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 900,
                    "alt": "Resultados del edificio sobre arcilla blanda: capacidad, reacción, asentamiento y estado.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "A CONFIRMAR en violeta"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Contra FHWA, SAP2000 y a mano"),
            ("#ejemplo", "doc", "Memoria y plano", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga PilotesALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: un estribo de puente, un edificio sobre arcilla blanda y una nave con pilotes hincados.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_PilotesALF_1.3.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft; SAP2000 es marca de Computers and Structures, Inc.; ETABS es marca "
              "de Computers and Structures, Inc. PilotesALF es un desarrollo independiente de ALF_BIM y no está "
              "afiliado a esas empresas ni a la FHWA.",
        "jsonld": jsonld,
    }

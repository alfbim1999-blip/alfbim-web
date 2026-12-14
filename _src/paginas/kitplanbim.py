"""Página de KitPlanBIM (ALF-24). Fuentes: el manual, la normativa, ALF-24_KitPlanBIM_estado.md y las capturas de la
interfaz (colegio PRONIED, DATOS DE PRUEBA). Preparada el 6-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["kitplanbim"]
    ins = p["instalador"]
    img = "img/kitplanbim/"

    funciones = section(
        sec_head("Qué hace", "El plan BIM de tu inversión, con los formatos del MEF",
                 "KitPlanBIM arma la documentación de gestión de la información que piden la Guía Nacional BIM 2023 "
                 "y las notas técnicas del Plan BIM Perú, a partir de unas pocas respuestas.")
        + outs([
            ("ASISTENTE", "Del proyecto al plan", "Con el tipo de inversión, la tipología, la etapa, la Entidad y el "
             "plazo propone especialidades, usos BIM, hitos, niveles de información y nomenclatura.",
             ["Educación, salud, saneamiento, vías…",
              "Expediente técnico, obra o funcionamiento",
              "Todo se ajusta después"]),
            ("BEP", "Plan de ejecución BIM", "Formato N.° 05 completo en Word y PDF, con sus anexos.",
             ["Matriz de responsabilidades (F07)",
              "MIDP (F08) y TIDP (F09)",
              "Capacidades (F06) y riesgos"]),
            ("EIR", "Requisitos de información", "Formato N.° 04 para la Entidad que convoca, con la matriz por "
             "definir para el postor.",
             ["Funciones R/A/C/I por subactividad",
              "Información de referencia",
              "Métodos de levantamiento"]),
            ("NOMBRES", "Tabla 28 sin errores", "Generador de nombres y validador de listas o carpetas completas, "
             "con informe en Excel.",
             ["7 campos requeridos y 3 opcionales",
              "Estados y revisiones de la GNB",
              "Códigos de este BEP"]),
            ("ECD", "Entorno común de datos", "Plantilla de carpetas por estado con accesos, seguridad y flujo de "
             "aprobación.",
             ["Trabajo, compartido, publicado y archivo",
              "No más de tres niveles",
              "Lista de verificación del anexo K"]),
            ("CHECKER", "Reglas para CheckerALF", "Perfil con los autores, volúmenes, niveles, tipos y disciplinas "
             "del plan para revisar los modelos.",
             ["Nomenclatura del modelo",
              "Georreferencia",
              "Datos para BCF"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un plan BIM armado",
                 "Ejemplo: colegio del PRONIED en elaboración del expediente técnico, DATOS DE PRUEBA que vienen con "
                 "el programa.")
        + shots([
            (img + "ui_inicio.jpg", 1500, 844, "Asistente: responde y el programa propone el plan completo.",
             "Asistente"),
            (img + "ui_hitos.jpg", 1500, 844, "Hitos de entrega con su semana y el estado con que se entregan.",
             "Hitos y entregas"),
            (img + "ui_nomenclatura.jpg", 1500, 844, "Validador de nombres según la Tabla 28 de la GNB.",
             "Nomenclatura"),
            (img + "ui_salidas.jpg", 1500, 844, "BEP, EIR, Excel de matrices, perfil de CheckerALF y carpetas del ECD.",
             "Documentos"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; los documentos '
          'llevan la marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver el BEP de '
          'muestra (PDF)</a>.</p>' % "tutoriales/Muestra_BEP_KitPlanBIM.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra la guía, en tres casos y con un especialista BIM",
                 "Cada versión pasa pruebas automáticas y la cadena completa hasta CheckerALF.")
        + outs([
            ("CASOS", "586 contenedores", "Colegio, hospital en obra y agua potable rural: todos los nombres del MIDP "
             "cumplen la Tabla 28.", [], " out-hl"),
            ("COBERTURA", "Requisito por requisito", "Una revisión independiente comparó cada sección de los "
             "Formatos 04 a 09 con lo que genera el programa."),
            ("ESPECIALISTA", "Dos rondas de revisión", "Un especialista BIM revisó los documentos: todos sus "
             "hallazgos altos y medios están atendidos."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y lo que la norma deja a la Entidad están en <a href="tutoriales/'
          'Normativa_KitPlanBIM_1.2.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "Del proyecto al plan BIM en cinco pasos")
        + steps([
            ("Asistente", "Tipo de inversión, tipología, etapa, Entidad, equipo y plazo."),
            ("Equipo", "Roles de la GNB en cada parte y software de cada especialidad."),
            ("Información", "Usos BIM, hitos y niveles LOD/LOI por elemento."),
            ("Nombres y ECD", "Volúmenes, niveles, validador y carpetas."),
            ("Documentos", "BEP, EIR, Excel, perfil de CheckerALF y plan .alfbep."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La Guía Nacional BIM 2023 (RD N.° 0003-2023-EF/63.01) con sus Formatos N.° 01 a 09, la "
         "guía técnica BIM (RD N.° 0005-2023-EF/63.01), la nota técnica de recursos tecnológicos (RD N.° "
         "0007-2025-EF/63.01) y las guías de la RD N.° 0019-2025-EF/63.01."),
        ("¿Sirve para la Entidad o para el consultor?", "Para los dos: la Entidad arma el EIR para su convocatoria y "
         "el consultor o contratista arma el BEP con el que responde."),
        ("¿Fija los niveles LOD y LOI?", "Propone niveles por tipología y etapa, porque ninguna norma los fija. Van "
         "marcados como dato del proyecto para que la Entidad los apruebe."),
        ("¿Se conecta con mi plataforma ECD?", "No: crea la plantilla de carpetas, los accesos y el flujo de "
         "aprobación, que se cargan en la plataforma que use la Entidad."),
        ("¿Hay licencia institucional?", "Sí: S/ 999 al año por Entidad, hasta 10 equipos, con una clave por equipo a nombre de la Entidad. "
         "Para más equipos, cotiza por WhatsApp."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "KitPlanBIM",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/kitplanbim",
        "description": "Plan de ejecución BIM, requisitos de información, matriz de responsabilidades, nomenclatura con "
                       "validador y entorno común de datos según el Plan BIM Perú.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "kitplanbim",
        "title": "KitPlanBIM · Plan de ejecución BIM según el Plan BIM Perú",
        "og_title": "KitPlanBIM · BEP, EIR, nomenclatura y ECD con los formatos del MEF",
        "desc": "Plan de ejecución BIM, requisitos de información, matriz de responsabilidades, MIDP, nomenclatura "
                "con validador y entorno común de datos para inversiones públicas. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "KitPlanBIM para Windows",
            "h1": "Tu plan BIM,",
            "h1em": "con los formatos del MEF",
            "lede": "KitPlanBIM arma el BEP, el EIR, la matriz de responsabilidades, el MIDP, la nomenclatura y el "
                    "entorno común de datos de una inversión pública, según la Guía Nacional BIM 2023.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "GNB 2023", "Word, PDF y Excel", "CheckerALF"],
            "img": {"src": img + "ui_inicio.jpg", "w": 1500, "h": 844,
                    "alt": "Asistente de KitPlanBIM con el colegio de ejemplo.",
                    "cap": "Asistente del ejemplo",
                    "legend": ["Propuesta por tipología y etapa", "Todo se ajusta después"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Tres casos y un especialista BIM"),
            ("#ejemplo", "doc", "BEP y EIR", "Word, PDF y Excel"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga KitPlanBIM gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: un colegio, un hospital en obra y un sistema de agua potable rural.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_KitPlanBIM_1.2.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Word y Excel son marcas de Microsoft; Revit y Civil 3D son marcas de Autodesk. KitPlanBIM es un "
              "desarrollo independiente de ALF_BIM y no está afiliado a esas empresas ni al MEF.",
        "jsonld": jsonld,
    }

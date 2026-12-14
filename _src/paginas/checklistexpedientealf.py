"""Página de ChecklistExpedienteALF (ALF-51). Fuentes: el manual, la normativa, docs/comparacion_fase3.md, la revisión
de la fase 4 y las capturas de la interfaz (ejemplos, DATOS DE PRUEBA). Preparada el 8-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["checklistexpedientealf"]
    ins = p["instalador"]
    img = "img/checklistexpedientealf/"

    funciones = section(
        sec_head("Qué hace", "Tu expediente técnico, revisado antes de entregarlo",
                 "ChecklistExpedienteALF lee la carpeta del expediente técnico de obra, la compara con el contenido "
                 "mínimo que piden la Ley 32069, su reglamento e Invierte.pe, cruza las cifras del presupuesto y te "
                 "entrega un informe de observaciones y una lista de verificación.")
        + outs([
            ("NORMA", "76 exigencias con su fuente", "Contenido mínimo del reglamento (def. 31 del Anexo I), "
             "bases estándar, articulado del reglamento, Invierte.pe y especialidades de la GE.020.",
             ["Ley 32069", "D.S. 009-2025-EF", "Invierte.pe"]),
            ("A TU OBRA", "Según el tipo de obra", "Tipo de inversión, especialidad, sistema de entrega (incluido "
             "diseño y construcción), modalidad de pago, monto y especialidades de edificación.",
             ["PI e IOARR", "DyC", "GE.020"]),
            ("CARPETA", "Lee lo que entregas", "Word, Excel, PDF (con firma digital), DXF y los archivos de más de "
             "30 programas ALF, que marca como cálculo sin documento.",
             ["Word y PDF", "Excel", "Programas ALF"]),
            ("CRUCES", "Las cifras cuadran", "Pie del presupuesto, parcial = metrado × precio, análisis de precios "
             "por partida, fórmula polinómica, calendario y cuantía.",
             ["Presupuesto", "APU", "Polinómica"]),
            ("PLAZOS", "Viabilidad y vigencia", "Variación de costo o plazo frente a la viabilidad, antigüedad del "
             "presupuesto y tope del expediente en diseño y construcción.",
             ["Variación 30 %", "Vigencia", "Supervisión"]),
            ("ENTREGA", "Informe y lista", "Informe de observaciones en Word y PDF y lista de verificación en Excel "
             "con los estados editables y el resumen con fórmulas.",
             ["Word", "PDF", "Excel"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un expediente revisado",
                 "Ejemplos: aula escolar, defensa ribereña del río Chota (con los entregables reales de "
                 "DefensasRiberenasALF y PresupuestoALF) y camino vecinal en diseño y construcción. Son DATOS DE "
                 "PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Completitud, estado de cada exigencia y la observación con su fuente.",
             "Resultados"),
            (img + "ui_expediente.jpg", 1500, 844,
             "Inventario de la carpeta: documentos, hojas, firmas y programas ALF reconocidos.",
             "Expediente"),
            (img + "ui_clasificacion.jpg", 1500, 844,
             "Tipo de inversión, especialidad, sistema de entrega y monto: definen qué se exige.",
             "Clasificación"),
            (img + "ui_salidas.jpg", 1500, 844,
             "Informe de observaciones en Word y PDF y lista de verificación en Excel.",
             "Salidas"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; el informe lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver un informe de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Informe_ChecklistExpedienteALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra las listas oficiales, a mano y con una revisión de especialista",
                 "Cada versión pasa pruebas automáticas.")
        + outs([
            ("LISTAS", "62 de 62", "Cada elemento de las listas oficiales de contenido (reglamento, GE.020, bases "
             "estándar, Invierte.pe y guía de actuaciones preparatorias) tiene su exigencia.", [], " out-hl"),
            ("FALTAS", "Todas", "Los tres ejemplos se armaron con faltas y errores sembrados; el programa los "
             "detecta todos."),
            ("REVISIÓN", "Corregido", "Cálculo a mano de los cruces y revisión de especialista: los hallazgos altos "
             "y medios corregidos y con prueba."),
        ], cls="outs outs-3")
        + '<p class="fine">Las fuentes y los puntos que las normas no precisan están en <a href="tutoriales/'
          'Normativa_ChecklistExpedienteALF_1.1.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De la carpeta al informe en cinco pasos")
        + steps([
            ("Proyecto", "Nombre, CUI, entidad, ubicación y jefe del proyecto."),
            ("Clasifica", "Tipo de inversión, especialidad, sistema de entrega, modalidad y monto."),
            ("Carpeta", "Elige la carpeta del expediente; el programa la lee."),
            ("Revisa", "Estado de cada exigencia y cruces; corrige a mano lo que haga falta."),
            ("Exporta", "Informe de observaciones en Word y PDF y lista en Excel."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La Ley 32069 y su reglamento (D.S. 009-2025-EF con sus modificaciones), las bases "
         "estándar de licitación pública de obras, el reglamento y la directiva de Invierte.pe y la GE.020 del RNE. "
         "Lo que no se pudo confirmar con el texto de la norma va marcado A CONFIRMAR."),
        ("¿Revisa si el diseño está bien?", "No. Revisa que cada documento exigido esté y que las cifras del "
         "presupuesto cuadren. El diseño lo revisa cada especialista o los programas de cálculo ALF."),
        ("¿Cómo encuentra los documentos?", "Por el nombre del archivo, los títulos del Word, las hojas del Excel y "
         "el índice del PDF. Si algo solo aparece en el texto, lo deja en «Revisar» para que lo confirmes."),
        ("¿Sirve para diseño y construcción?", "Sí: con ese sistema de entrega revisa el estudio definitivo de "
         "ingeniería y el tope del expediente frente al componente de la viabilidad."),
        ("¿Qué incluye la versión gratuita?", "Toda la revisión y todas las salidas. Con la licencia, que es por "
         "computadora, el informe y la lista salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "ChecklistExpedienteALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/checklistexpedientealf",
        "description": "Revisión del contenido mínimo del expediente técnico de obra con la Ley 32069, su reglamento "
                       "e Invierte.pe: lista de verificación por tipo de obra y especialidad, cruces del presupuesto "
                       "e informe de observaciones en Word, PDF y Excel.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "checklistexpedientealf",
        "title": "ChecklistExpedienteALF · Revisión del expediente técnico con la Ley 32069",
        "og_title": "ChecklistExpedienteALF · Contenido mínimo del expediente técnico de obra",
        "desc": "Revisa el expediente técnico de obra con la Ley 32069, su reglamento e Invierte.pe: 76 exigencias "
                "por tipo de obra, cruces del presupuesto e informe de observaciones en Word, PDF y Excel. "
                "Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "ChecklistExpedienteALF para Windows",
            "h1": "Tu expediente técnico,",
            "h1em": "revisado con la Ley 32069",
            "lede": "ChecklistExpedienteALF lee la carpeta del expediente, te dice qué falta y qué no cuadra según "
                    "el tipo de obra, y te entrega el informe de observaciones.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "Ley 32069", "Invierte.pe", "GE.020"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Resultados de la revisión de un expediente de ejemplo: completitud y observaciones.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "A CONFIRMAR editable"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Listas oficiales, a mano y revisión"),
            ("#ejemplo", "doc", "Informe y lista", "Word, PDF y Excel"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga ChecklistExpedienteALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "expedientes de ejemplo: un aula escolar, una defensa ribereña y un camino vecinal.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_ChecklistExpedienteALF_1.1.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft. ChecklistExpedienteALF es un desarrollo independiente de ALF_BIM "
              "y no está afiliado al MEF, al OECE ni al Ministerio de Vivienda.",
        "jsonld": jsonld,
    }

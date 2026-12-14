"""Página de CoordinacionMEPALF (ALF-20). Fuentes: el manual, la normativa, ALF-20_CoordinacionMEPALF_estado.md y el
reporte de muestra (escena DATOS DE PRUEBA). Preparada el 6-dic-2026; no publicada. Las capturas de la ventana en Revit
faltan: se agregan cuando Anderson corra la prueba en Revit (por ahora se muestran páginas del reporte)."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["coordinacionmepalf"]
    ins = p["instalador"]
    img = "img/coordinacionmepalf/"

    funciones = section(
        sec_head("Qué hace", "Coordina las especialidades sin salir de Revit",
                 "CoordinacionMEPALF busca los cruces entre estructuras, arquitectura e instalaciones, verifica los "
                 "pases con la Norma E.060 y deja el reporte y el BCF listos para la reunión de coordinación.")
        + outs([
            ("INTERFERENCIAS", "Duras, blandas y duplicados", "Entre el modelo abierto y sus vínculos, con reglas "
             "por par de categorías.",
             ["Tolerancia y holgura por par",
              "Tramos de una misma red no se cruzan",
              "Elementos repetidos entre especialidades"]),
            ("PASES", "Verificados con la E.060", "Vigas, losas, muros y columnas: tamaño, ubicación, separación y "
             "recubrimiento.",
             ["Cumple, Revisar o No cumple",
              "Con el artículo de cada criterio",
              "Colocados como familias"]),
            ("REPORTES", "Excel, PDF y BCF 2.1", "Hojas de interferencias, pases, resueltas y reglas; fichas con "
             "captura; temas BCF para cualquier visor.",
             ["Responsable sugerido",
              "Nivel y ejes de cada cruce",
              "Prioridad según el pase"]),
            ("SEGUIMIENTO", "Corrida tras corrida", "Compara con la anterior y conserva los Id, estados y "
             "comentarios.",
             ["Nuevas, abiertas y resueltas",
              "Reabre lo que vuelve a aparecer",
              "No da por resuelto un vínculo sin cargar"]),
        ], cls="outs outs-2"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve el reporte de coordinación",
                 "Escena de prueba con interferencias conocidas (DATOS DE PRUEBA).")
        + shots([
            (img + "reporte_1.jpg", 1500, 1060, "Resumen por tipo, especialidad y estado de los pases.", "Resumen"),
            (img + "reporte_2.jpg", 1500, 1060, "Ficha de cada interferencia con su regla, medida y sugerencia.",
             "Interferencias"),
            (img + "reporte_3.jpg", 1500, 1060, "Verificación de pases con los criterios de la E.060.", "Pases"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem"><a href="%s" target="_blank" rel="noopener">Ver el reporte de '
          'muestra (PDF)</a>.</p>' % "tutoriales/Muestra_Reporte_CoordinacionMEPALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Con interferencias conocidas y un especialista",
                 "Cada versión pasa pruebas automáticas y la cadena completa hasta el BCF.")
        + outs([
            ("CASOS", "12 de 12", "La escena de prueba tiene 12 interferencias conocidas: las detecta todas, sin "
             "falsos positivos.", [], " out-hl"),
            ("CÁLCULO A MANO", "Revisión independiente", "Penetraciones, holguras y criterios de pase recalculados "
             "a mano."),
            ("ESPECIALISTA", "Revisión de un especialista", "Todos sus hallazgos altos y medios están atendidos."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y lo que la norma no fija están en <a href="tutoriales/'
          'Normativa_CoordinacionMEPALF_1.0.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De los modelos al acta de coordinación en cuatro pasos")
        + steps([
            ("Vincular", "Abra el modelo de coordinación con los vínculos de cada especialidad."),
            ("Detectar", "Elija las reglas y pulse Detectar: lee, cruza y verifica los pases."),
            ("Resolver", "Vaya a cada cruce, coloque los pases que cumplen o desvíe la instalación."),
            ("Reportar", "Excel, PDF y BCF; la próxima corrida muestra lo que se resolvió."),
        ]),
        "")

    faq_items = [
        ("¿Qué versiones de Revit soporta?", "Revit 2023, 2024, 2025, 2026 y 2027."),
        ("¿Qué normas usa?", "La Norma E.060 Concreto Armado para los pases, la guía técnica BIM (RD N.° "
         "0005-2023-EF/63.01) y la Guía Nacional BIM para la detección y el BCF."),
        ("¿Las tolerancias son de norma?", "No: ninguna norma peruana las fija. El programa trae una propuesta que se "
         "ajusta en la ventana o se carga del BEP."),
        ("¿Funciona con modelos vinculados?", "Sí: lee los vínculos cargados. Una interferencia de un vínculo que no "
         "se cargó queda abierta, no se da por resuelta."),
        ("¿Reemplaza al estructural?", "No: los criterios que no fija la norma salen como «Revisar» para que el "
         "proyectista los apruebe."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "CoordinacionMEPALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/coordinacionmepalf",
        "description": "Complemento de Revit para detectar interferencias entre especialidades y verificar pases con la "
                       "Norma E.060, con reportes Excel, PDF y BCF.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "coordinacionmepalf",
        "title": "CoordinacionMEPALF · Interferencias y pases E.060 en Revit",
        "og_title": "CoordinacionMEPALF · coordinación de especialidades en Revit con la E.060",
        "desc": "Detección de interferencias entre estructuras, arquitectura e instalaciones, pases verificados con la "
                "Norma E.060, reportes Excel y PDF, BCF 2.1 y seguimiento entre corridas. Complemento de Revit.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "CoordinacionMEPALF para Revit",
            "h1": "Cero cruces en obra,",
            "h1em": "pases verificados con la E.060",
            "lede": "CoordinacionMEPALF encuentra las interferencias entre especialidades dentro de Revit, verifica "
                    "cada pase con la Norma E.060 y te deja el reporte y el BCF para la reunión de coordinación.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Prueba gratis 14 días · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Revit 2023–2027", "E.060", "Excel, PDF y BCF", "Vínculos"],
            "img": {"src": img + "reporte_2.jpg", "w": 1500, "h": 1060,
                    "alt": "Ficha de interferencias del reporte de muestra.",
                    "cap": "Reporte de muestra",
                    "legend": ["Regla, medida y ubicación", "Responsable y sugerencia"]},
        },
        "tiles": [
            ("#descargar", "down", "Prueba gratis", "Complemento para Revit 2023 a 2027"),
            ("#validacion", "check", "Validado", "12 de 12 interferencias conocidas"),
            ("#ejemplo", "doc", "Reportes", "Excel, PDF y BCF 2.1"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga CoordinacionMEPALF",
        "dl_texto": "Instalador para Windows 10 y 11; se instala por usuario, sin permisos de administrador, en las "
                    "versiones de Revit que tengas.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_CoordinacionMEPALF_1.0.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Revit 2023–2027 · Windows 10 / 11",
        "tm": "Revit es marca de Autodesk; Excel es marca de Microsoft. CoordinacionMEPALF es un desarrollo "
              "independiente de ALF_BIM y no está afiliado a esas empresas.",
        "jsonld": jsonld,
    }

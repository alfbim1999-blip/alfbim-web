"""Página de S10aExcelALF (ALF-29). Fuentes: VENTA/24_S10aExcelALF/6_INTERNO/FICHA_WEB_S10aExcelALF.md, el manual 1.0.0 y las
capturas de un expediente público. Publicada el 1-dic-2026."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    pid = "s10aexcelalf"
    p = P[pid]
    ins = p["instalador"]
    img = "img/s10aexcelalf/"

    funciones = section(
        sec_head("Qué hace", "Del PDF del S10 a un Excel que recalcula todo",
                 "Arrastra los reportes del S10 en PDF y obtén un Excel donde un cambio de precio, rendimiento o metrado recalcula el "
                 "presupuesto completo con el mismo redondeo del S10, cuadrado al céntimo.")
        + outs([
            ("LECTURA", "Reconoce cada reporte", "Presupuesto, análisis de precios unitarios, insumos, fórmula polinómica y gastos generales.",
             ["Une varios PDF por código de partida e insumo",
              "PDF escaneados con OCR en español, sin internet",
              "Celdas dudosas marcadas"]),
            ("EXCEL", "Fórmulas vivas", "Cuadrilla × jornada ÷ rendimiento, % de herramientas y subpartidas.",
             ["Insumos con precio editable",
              "Presupuesto con su pie: GG, utilidad e IGV",
              "Times New Roman, A4 y fórmulas protegidas"]),
            ("CONTROL", "Cuadrado al céntimo", "Partida por partida, APU por APU y en el total.",
             ["Igual, redondeo o diferencia real",
              "Lo que no se pudo leer, señalado",
              "Informe de control en PDF"]),
            ("REVISIÓN", "Observaciones del expediente", "Antes de que las encuentre otro.",
             ["APU sin uso y partidas sin APU",
              "Insumos con dos precios y rendimientos fuera de rango",
              "Fórmula que no suma 1.000 (D.S. 011-79-VC)"]),
            ("COMPARAR", "Dos presupuestos", "Expediente frente a reformulado o dos postores.",
             ["Partidas nuevas, quitadas o cambiadas",
              "Insumos con otro precio",
              "Excel y PDF del comparativo"]),
            ("ENLACE", "Con toda la línea", "Exporta a los programas de costos y obra.",
             ["PresupuestoALF, CronogramaALF y ValorizacionesALF",
              "LiquidacionALF",
              "De vuelta al S10 (.xls)"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se lee un expediente real",
                 "Ejemplo con el expediente público de un sistema de riego: 194 partidas, 194 análisis de precios unitarios y 201 insumos.")
        + shots([
            (img + "03_lectura.jpg", 1500, 824,
             "Páginas leídas: qué reporte se reconoció en cada página del PDF y los avisos de la lectura.",
             "Lectura del PDF"),
            (img + "20_apu_detalle.jpg", 1500, 844,
             "Análisis de precios unitarios leído del PDF, con su cuadrilla, cantidad y parcial.",
             "Análisis de precios unitarios"),
            (img + "21_control_todo.jpg", 1500, 844,
             "Control de calidad de la lectura: el presupuesto, los análisis y el pie cuadran al céntimo con el PDF.",
             "Control al céntimo"),
            (img + "22_comparar.jpg", 1500, 844,
             "Comparación entre el expediente y un presupuesto reformulado, partida por partida.",
             "Comparar dos presupuestos"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, la lectura, el control y la comparación son completos; el Excel y los '
          'informes llevan la marca «VERSIÓN DE EVALUACIÓN». <a href="tutoriales/Muestra_S10aExcelALF.pdf" target="_blank" '
          'rel="noopener">Ver un informe de control de muestra (PDF)</a>.</p>',
        "ejemplo")

    pasos = section(
        sec_head("Cómo funciona", "Tres pasos")
        + steps([
            ("Arrastra los PDF", "Los reportes del S10 del expediente, en uno o en varios archivos, digitales o escaneados."),
            ("Revisa el control", "El programa compara lo leído con el PDF y marca cualquier diferencia o celda dudosa."),
            ("Exporta", "Excel con fórmulas vivas, informe de control y el formato de los demás programas ALF_BIM."),
        ]),
        "")

    faq_items = [
        ("¿Necesito tener el S10?", "No. S10aExcelALF lee los reportes en PDF que se exportan del S10 o que vienen en el expediente."),
        ("¿Lee expedientes escaneados?", "Sí, con OCR en español que funciona sin internet. Las celdas de las que no está seguro quedan marcadas."),
        ("¿El Excel recalcula igual que el S10?", "Sí: usa el mismo redondeo, y el control muestra partida por partida si todo cuadra al céntimo con el PDF."),
        ("¿Qué incluye la versión gratuita?", "La lectura, el control y la comparación. Con la licencia, que es por computadora, el Excel y los "
         "informes salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "S10aExcelALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/s10aexcelalf",
        "description": "Convierte los reportes del S10 en PDF a un Excel con fórmulas vivas, cuadrado al céntimo: presupuesto, análisis "
                       "de precios unitarios, insumos y fórmula polinómica, con control de lectura y comparación de presupuestos.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": pid,
        "title": "S10aExcelALF · Del PDF del S10 a Excel con fórmulas",
        "og_title": "S10aExcelALF · Del PDF del S10 a un Excel con fórmulas vivas",
        "desc": "Convierte los reportes del S10 en PDF a un Excel con fórmulas vivas, cuadrado al céntimo: presupuesto, APU, insumos y "
                "fórmula polinómica, con OCR, control de lectura y comparación de presupuestos. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "S10aExcelALF para Windows",
            "h1": "Del PDF del S10 a Excel,",
            "h1em": "cuadrado al céntimo",
            "lede": "S10aExcelALF lee los reportes del S10 en PDF, incluso escaneados, y arma un Excel con fórmulas vivas: cambia un precio, "
                    "un rendimiento o un metrado y todo el presupuesto se recalcula con el redondeo del S10.",
            "cta2": ("#ejemplo", "Ver el ejemplo"),
            "trial": 'Gratis para leer y controlar · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>' % p["manual"],
            "meta": ["Windows 10 / 11", "Reportes del S10", "OCR sin internet"],
            "img": {"src": img + "21_control_todo.jpg", "w": 1500, "h": 844,
                    "alt": "Control de calidad de la lectura de un expediente: todo cuadra al céntimo con el PDF.",
                    "cap": "Control de la lectura", "legend": ["APU con fórmulas", "Comparar presupuestos"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#funciones", "check", "Cuadrado al céntimo", "Partida por partida"),
            ("#funciones", "doc", "Excel con fórmulas vivas", "Times New Roman, A4"),
        ],
        "secciones": [funciones, ejemplo, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga S10aExcelALF",
        "dl_texto": "Instalador para Windows 10 y 11 de 64 bits. Lee PDF digitales y escaneados, sin internet.",
        "dl_extra": "",
        "plataforma": "Windows 10 / 11",
        "tm": "S10 es marca de S10 Costos y Presupuestos. Excel es marca de Microsoft. S10aExcelALF es un desarrollo independiente de "
              "ALF_BIM y no está afiliado a ellos.",
        "jsonld": jsonld,
    }

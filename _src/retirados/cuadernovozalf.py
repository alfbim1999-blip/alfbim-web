"""Página de CuadernoVozALF (ALF-26). Fuentes: VENTA/21_CuadernoVozALF/6_INTERNO/FICHA_WEB_CuadernoVozALF.md, el manual 0.1 y
las capturas del programa de escritorio. Publicada el 1-dic-2026 con el programa para Windows; la app de Android sigue en
prueba y no se ofrece todavía."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    pid = "cuadernovozalf"
    p = P[pid]
    ins = p["instalador"]
    img = "img/cuadernovozalf/"

    funciones = section(
        sec_head("Qué hace", "Del dictado en la obra al borrador del asiento",
                 "Dicta lo que pasó en la obra y CuadernoVozALF prepara el borrador del asiento, el parte diario y el panel fotográfico, "
                 "sin internet. El ingeniero revisa y firma; el registro oficial sigue siendo el cuaderno de obra.")
        + outs([
            ("VOZ", "Transcribe sin internet", "Importa notas de voz, audios sueltos o el chat exportado de WhatsApp.",
             ["Transcripción en la PC, sin enviar audios a internet",
              "Notas escritas también",
              "Fotos con hora y GPS"]),
            ("ASIENTOS", "Borradores numerados", "Numera después del último asiento de la obra.",
             ["Tipo de asiento del cuaderno",
              "Lo que falta, marcado para completar",
              "Copiar al cuaderno digital y registrar su N.°"]),
            ("RECONOCE", "Lo que importa en obra", "Del texto dictado saca los datos del día.",
             ["Consultas, respuestas e inicio y fin de causales",
              "Lluvia, paralizaciones y adicionales",
              "Personal, equipos y avance por partida"]),
            ("ALERTAS", "Con su base legal", "Para no perder plazos.",
             ["Plazo para pedir la ampliación",
              "Consultas sin respuesta",
              "Causal abierta y días sin notas"]),
            ("DOCUMENTOS", "Parte diario y panel", "En Word, PDF y Excel, en Times New Roman.",
             ["Parte diario por día",
              "Panel fotográfico",
              "Excel de todos los días"]),
            ("ENLACE", "Con PlazosALF e InformeMensualALF", "Los asientos y el parte pasan a los otros programas de obra.",
             ["Trámites y plazos en PlazosALF",
              "Ocurrencias en el informe mensual",
              "Liquidación al final de la obra"]),
        ], cls="outs outs-3")
        + '<p class="fine">La app para Android, que graba y redacta en la obra en modo avión, está en prueba y se publicará más adelante. '
          'Hoy se descarga el programa para Windows.</p>',
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una semana de obra",
                 "El ejemplo que viene con el programa: el mejoramiento de un local comunal, con notas de voz, asientos y alertas.")
        + shots([
            (img + "02_dia.jpg", 1366, 728,
             "Notas del día: transcripción, texto revisado y datos extraídos (tipo, personal y equipos).",
             "Notas del día"),
            (img + "03_asientos.jpg", 1366, 728,
             "Borradores de asientos numerados después del último asiento del cuaderno, con su tipo y estado.",
             "Borradores de asientos"),
            (img + "04_parte.jpg", 1366, 728,
             "Parte diario de obra con personal, equipos, clima, avance y ocurrencias del día.",
             "Parte diario"),
            (img + "06_alertas.jpg", 1366, 728,
             "Alertas con su base legal: causal con horas perdidas por lluvia y días sin notas.",
             "Alertas"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, dictar, transcribir y redactar es gratis; los documentos llevan la marca '
          '«VERSIÓN DE EVALUACIÓN». <a href="tutoriales/Muestra_Asientos_CuadernoVozALF.pdf" target="_blank" rel="noopener">'
          'Ver asientos de muestra (PDF)</a>.</p>',
        "ejemplo")

    pasos = section(
        sec_head("Cómo funciona", "Tres pasos")
        + steps([
            ("Dicta o importa", "Graba notas de voz en la obra o importa los audios y fotos del día."),
            ("Revisa", "El programa transcribe y propone el asiento; corriges lo que haga falta y completas lo marcado."),
            ("Copia y exporta", "Copia el asiento al cuaderno de obra, registra su número y exporta el parte y el panel."),
        ]),
        "")

    faq_items = [
        ("¿Reemplaza al cuaderno de obra?", "No. CuadernoVozALF prepara borradores: el ingeniero los revisa y los firma, y el registro "
         "oficial es el cuaderno de obra (Pladicop)."),
        ("¿Necesita internet?", "No. La transcripción se hace en la PC; los audios no se envían a internet."),
        ("¿Hay app para el celular?", "La app para Android está en prueba y se publicará más adelante. Mientras tanto, graba notas de voz "
         "con tu celular e impórtalas en el programa, también desde el chat exportado de WhatsApp."),
        ("¿Qué norma usa para las alertas?", "La Ley N.° 32069, su Reglamento y la directiva del cuaderno de obra. La base legal de cada "
         "alerta está en el documento <a href=\"tutoriales/Normativa_CuadernoVozALF_0.1.pdf\" target=\"_blank\" rel=\"noopener\">"
         "Normativa (PDF)</a>."),
        ("¿Qué incluye la versión gratuita?", "Dictar, transcribir y redactar. Con la licencia, que es por computadora, los documentos salen "
         "sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "CuadernoVozALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/cuadernovozalf",
        "description": "Cuaderno de obra por voz, sin internet: transcribe lo dictado en la obra y prepara el borrador del asiento, el "
                       "parte diario y el panel fotográfico, con alertas de plazos.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": pid,
        "title": "CuadernoVozALF · El cuaderno de obra por voz",
        "og_title": "CuadernoVozALF · Asientos, parte diario y panel fotográfico por voz",
        "desc": "Dicta en la obra y CuadernoVozALF prepara el borrador del asiento, el parte diario y el panel fotográfico, sin internet, "
                "con alertas de plazos de la Ley 32069. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "CuadernoVozALF para Windows",
            "h1": "El cuaderno de obra,",
            "h1em": "por voz y sin internet",
            "lede": "Dicta lo que pasó en la obra y CuadernoVozALF prepara el borrador del asiento, el parte diario y el panel fotográfico, "
                    "con alertas de los plazos que no se pueden perder. Tú revisas y firmas.",
            "cta2": ("#ejemplo", "Ver el ejemplo"),
            "trial": 'Gratis para dictar y redactar · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>' % p["manual"],
            "meta": ["Windows 10 / 11", "Ley 32069", "Sin internet"],
            "img": {"src": img + "03_asientos.jpg", "w": 1366, "h": 728,
                    "alt": "Borradores de asientos de una obra de ejemplo, numerados después del último asiento del cuaderno.",
                    "cap": "Borradores de asientos · obra de ejemplo", "legend": ["Parte diario", "Alertas de plazos"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#funciones", "bolt", "Transcribe sin internet", "Notas de voz y WhatsApp"),
            ("#funciones", "doc", "Parte diario y panel", "Word, PDF y Excel"),
        ],
        "secciones": [funciones, ejemplo, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga CuadernoVozALF",
        "dl_texto": "Instalador para Windows 10 y 11 de 64 bits. Trae una obra de ejemplo.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_CuadernoVozALF_0.1.pdf" target="_blank" rel="noopener">Normativa (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "WhatsApp es marca de Meta. Word y Excel son marcas de Microsoft. CuadernoVozALF es un desarrollo independiente de ALF_BIM "
              "y no está afiliado a ellas.",
        "jsonld": jsonld,
    }

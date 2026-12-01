"""Página de LiquidacionALF (ALF-25). Fuentes: docs/MANUAL.md y docs/NORMATIVA.md de 20_LiquidacionALF y las capturas de
la interfaz (V16 simulada). Publicada el 1-dic-2026."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["liquidacionalf"]
    ins = p["instalador"]
    img = "img/liquidacionalf/"

    funciones = section(
        sec_head("Qué hace", "La liquidación del contrato de obra, con su sustento",
                 "LiquidacionALF arma la liquidación con la Ley N.° 32069 y su Reglamento a partir de los archivos de la obra "
                 "(ValorizacionesALF, PlazosALF, PresupuestoALF y la ficha del proyecto) o de lo que escribas a mano, y entrega el "
                 "cuadro resumen, los cuadros de sustento y el expediente para presentar.")
        + outs([
            ("SALDO", "Cuadro resumen", "Lo que corresponde, lo pagado y el saldo de cada concepto, con el IGV y el saldo final en letras.",
             ["Valorizaciones, adicionales y deductivos",
              "Mayores gastos generales acreditados",
              "Saldo a favor del contratista o de la Entidad"]),
            ("REAJUSTE", "K definitivo", "Reajuste con los índices del INEI del mes de pago y su diferencia con lo pagado.",
             ["Mismo motor que ValorizacionesALF",
              "Deducción por adelantos: Am × (Kr/Ka − 1)",
              "Tope del art. 7-B a la vista"]),
            ("PENALIDADES", "Mora con su fórmula", "0.10 × M ÷ (F × P) con el plazo vigente y el tope del 10 %, y otras penalidades.",
             ["F por tramos de plazo",
              "Días justificados y de subsanación",
              "Monto vigente con o sin IGV"]),
            ("PLAZOS", "Calendario del art. 215", "Presentación, pronunciamiento, observaciones, consentimiento, pago y garantía.",
             ["Contratista, Entidad o cualquiera",
              "Feriados y Semana Santa",
              "Alertas de lo que vence"]),
            ("INTERESES", "Intereses legales", "Tasa de interés legal del BCRP por tramos mensuales, con su fuente.",
             ["A favor de quien sea acreedor",
              "Desde el día siguiente del vencimiento",
              "Detalle por tramo en el Excel"]),
            ("EXPEDIENTE", "Word, PDF y Excel", "Memoria, cuadro resumen, sustento, plazos y base legal citada, con los anexos PDF unidos.",
             ["Excel con fórmulas vivas",
              "Times New Roman, sin rutas",
              "Puntos «A CONFIRMAR» señalados"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una liquidación",
                 "Ejemplo: la vivienda V16 de la prueba integral de ALF_BIM, simulada hasta el final de la obra (120 días, cinco "
                 "valorizaciones, un adicional y una ampliación de 9 días).")
        + shots([
            (img + "ui_resultado.jpg", 1500, 824,
             "Resultado de la liquidación: saldo final, monto vigente, plazo vigente, penalidad por mora y el cuadro resumen.",
             "Cuadro resumen y saldo final"),
            (img + "ui_valorizaciones.jpg", 1500, 824,
             "Valorizaciones con el K pagado y el K definitivo de cada mes.",
             "Valorizaciones y reajustes"),
            (img + "ui_calendario.jpg", 1500, 824,
             "Calendario del procedimiento de liquidación del art. 215 con las fechas y el estado de cada paso.",
             "Calendario de la liquidación"),
            (img + "ui_base_legal.jpg", 1500, 824,
             "Base legal: cada artículo con su texto citado y la regla que aplica el programa.",
             "Base legal citada"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; el expediente y el Excel llevan la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver un expediente de muestra (PDF)</a>.</p>'
        % "tutoriales/Muestra_LiquidacionALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Con liquidaciones reales de Entidades",
                 "LiquidacionALF reproduce las cifras de dos liquidaciones públicas que también valida ValorizacionesALF.")
        + outs([
            ("FONDEPES", "S/ 13,475.18", "Reajuste reconocido del saldo de obra del desembarcadero de Huacho (2025), con la deducción "
             "por el adelanto (S/ 304.13) y su amortización.", [], " out-hl"),
            ("MORA", "S/ 149,961.14", "Penalidad por mora del mismo informe, con el monto vigente que usó la Entidad."),
            ("PRONIED", "S/ 10,279.48", "Reintegro autorizado del cerco de la I.E. N.° 1512 de Sullana, con el tope por atraso del art. 7-B."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/Normativa_LiquidacionALF_1.0.pdf" '
          'target="_blank" rel="noopener">Base legal (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De los archivos de la obra al expediente en cuatro pasos")
        + steps([
            ("Elige la carpeta de la obra", "El programa busca la ficha, el .alfv, el .alfpo y el .alfpre y los lee con sus motores."),
            ("Revisa y completa", "Corrige lo importado o escribe a mano: adelantos, ampliaciones, penalidades e intereses."),
            ("Registra las fechas", "Recepción, presentación, observaciones y respuesta: el calendario del art. 215 se arma solo."),
            ("Exporta", "Excel con fórmulas vivas y expediente en Word y PDF con los anexos unidos."),
        ]),
        "")

    faq_items = [
        ("¿Qué norma usa?", "La Ley N.° 32069 y su Reglamento (D.S. N.° 009-2025-EF, modificado por el D.S. N.° 001-2026-EF) y el D.S. N.° 011-79-VC para el reajuste. Cada regla tiene su artículo y el texto citado en la base legal."),
        ("¿Necesito los otros programas?", "No. Si tienes ValorizacionesALF y PlazosALF, LiquidacionALF lee sus archivos; si no, todo se escribe a mano."),
        ("¿Qué pasa con lo que la norma no precisa?", "El programa lo marca «A CONFIRMAR», usa un criterio explicado, lo deja editable y lo anota en el expediente."),
        ("¿Calcula quién tiene la razón en una controversia?", "No: calcula y documenta. La liquidación la revisan y firman el contratista, el supervisor y la Entidad."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo. Con la licencia, que es por computadora, el expediente y el Excel salen sin la marca «VERSIÓN DE EVALUACIÓN». También viene en el Pack Obra."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "LiquidacionALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/liquidacionalf",
        "description": "Liquidación de contratos de obra pública con la Ley 32069: reajustes con el K definitivo, adelantos, penalidad "
                       "por mora, mayores gastos generales, intereses legales, calendario del art. 215 y expediente en Word, PDF y Excel.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "liquidacionalf",
        "title": "LiquidacionALF · Liquidación de contratos de obra",
        "og_title": "LiquidacionALF · Liquidación de contratos de obra pública (Ley 32069)",
        "desc": "Liquidación de contratos de obra pública con la Ley 32069: reajustes con el K definitivo, adelantos, penalidad por mora, "
                "mayores gastos generales, intereses legales, calendario del art. 215 y expediente en Word, PDF y Excel. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "LiquidacionALF para Windows",
            "h1": "La liquidación de tu obra,",
            "h1em": "con cada cifra sustentada",
            "lede": "LiquidacionALF arma la liquidación del contrato de obra con la Ley N.° 32069: reajustes con el K definitivo, "
                    "deducciones y amortizaciones de adelantos, penalidad por mora, mayores gastos generales, intereses legales, el "
                    "calendario del art. 215 y el expediente para presentar.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>' % p["manual"],
            "meta": ["Windows 10 / 11", "Ley 32069", "D.S. 011-79-VC"],
            "img": {"src": img + "ui_resultado.jpg", "w": 1500, "h": 824,
                    "alt": "Resultado de la liquidación de la V16: saldo de S/ 3,215 a favor del contratista y cuadro resumen.",
                    "cap": "Resultado de la liquidación · ejemplo V16",
                    "legend": ["K definitivo", "Calendario del art. 215"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "FONDEPES y PRONIED"),
            ("#ejemplo", "doc", "Expediente para presentar", "Word, PDF y Excel en Times New Roman"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga LiquidacionALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae una liquidación de ejemplo.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_LiquidacionALF_1.0.pdf" target="_blank" rel="noopener">Base legal (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft. LiquidacionALF es un desarrollo independiente de ALF_BIM y no está afiliado a "
              "Microsoft ni a las Entidades citadas.",
        "jsonld": jsonld,
    }

"""Página de LosaceroALF (ALF-38). Fuentes: el manual, la normativa, docs/comparaciones/ALF-38_comparaciones.md y las
capturas de la interfaz (piso de oficinas de 8 × 10 m y mezzanine en nave, DATOS DE PRUEBA). Preparada el 4-dic-2026;
no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["losaceroalf"]
    ins = p["instalador"]
    img = "img/losaceroalf/"

    funciones = section(
        sec_head("Qué hace", "El entrepiso completo, de la placa a la memoria",
                 "LosaceroALF verifica la placa en el vaciado, la losa compuesta, las vigas con sus conectores y las "
                 "vibraciones con la E.090, la E.060 y la E.020, y te entrega la memoria, el plano, el Excel y los "
                 "metrados.")
        + outs([
            ("PLACA", "Etapa de construcción", "La placa como encofrado con 1, 2 o 3 tramos: flexión, flecha del "
             "concreto fresco y alma de la placa.",
             ["Luz máxima sin apuntalar",
              "Puntales al centro si hacen falta",
              "Calibre automático"]),
            ("LOSA", "Losa compuesta", "Flexión, corte y flecha de la losa sobre la placa, con la malla de "
             "temperatura de la E.060.",
             ["Adherencia m-k con los datos del fabricante",
              "Placas de 38, 60 y 75 mm",
              "Catálogo editable"]),
            ("VIGAS", "Vigas compuestas", "Secundarias y principales: viga sola en el vaciado, ancho efectivo, "
             "flexión plástica o elástica y corte.",
             ["Perfiles W, IPE y armados",
              "El más liviano o el más barato",
              "Opción AISC 360-16"]),
            ("CONECTORES", "Pernos de corte", "Número y separación de los pernos con la reducción por los nervios de "
             "la placa (E.090 9.3.5).",
             ["Interacción parcial",
              "Perno de 1/2\", 5/8\" o 3/4\"",
              "Avisos de perno corto"]),
            ("SERVICIO", "Flechas y vibraciones", "Flechas con la inercia efectiva, contraflecha y vibraciones por "
             "caminar con la Guía de Diseño 11.",
             ["Contraflecha en el plano",
              "Oficinas, viviendas y tiendas",
              "Frecuencia y aceleración"]),
            ("ENTREGA", "Memoria, plano y metrados", "Memoria en Word y PDF, Excel con fórmulas vivas, plano DXF y "
             "metrados para PresupuestoALF.",
             ["Planta de vigas y cuadro de vigas",
              "Corte de losa y detalles",
              "Lo que no cumple, con la razón"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un entrepiso calculado",
                 "Ejemplos: paño de 8 × 10 m de un piso de oficinas y mezzanine de 6 × 9 m en una nave, DATOS DE "
                 "PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 900,
             "Cifras clave y tabla de paños con perfiles, pernos, contraflecha, relación D/C y estado.",
             "Resultados por paño"),
            (img + "ui_detalle.jpg", 1500, 900,
             "Planta del paño, corte de la losa y todas las verificaciones; en violeta las que dependen de una "
             "referencia, un criterio o un dato del proyecto.",
             "Detalle de un paño"),
            (img + "ui_panos.jpg", 1500, 900,
             "Datos del paño: geometría, cargas de la E.020, placa y losa, vigas y vibraciones.",
             "Datos del paño"),
            (img + "plano_dxf.jpg", 1500, 938,
             "Plano DXF: planta de vigas con pernos y contraflechas, corte de losa, detalles y cuadro de vigas.",
             "Plano DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_LosaceroALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra ETABS, con cálculos a mano y una revisión independiente",
                 "Cada versión pasa pruebas automáticas con cuentas a mano dentro de las pruebas.")
        + outs([
            ("ETABS 21", "2 a 4 %", "Diseño de vigas compuestas de ETABS con la AISC 360-16: momentos, resistencias "
             "y flechas coinciden; las demás diferencias son de criterio y están explicadas.", [], " out-hl"),
            ("A MANO", "Tres casos", "Un verificador independiente resolvió a mano los tres ejemplos: coinciden con "
             "el programa."),
            ("PRESUPUESTO", "Todo analizado", "La cadena LosaceroALF → PresupuestoALF con tres entrepisos: todas las "
             "partidas con su análisis de precio."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_LosaceroALF_1.2.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "Del paño a la memoria en cuatro pasos")
        + steps([
            ("Proyecto", "Norma, acero de los perfiles y precios referenciales."),
            ("Paños", "Luces, separación de vigas, uso, placa, losa y perfiles; a mano o desde un DXF."),
            ("Cálculo", "Placa, losa, vigas, conectores y vibraciones de cada paño, con el perfil automático."),
            ("Exporta", "Memoria Word y PDF, Excel con fórmulas, plano DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La E.090 «Estructuras Metálicas» para las vigas compuestas y los conectores, la E.060 "
         "«Concreto Armado» para la losa y la E.020 «Cargas». Lo que no fijan (la placa como encofrado, los límites "
         "de flecha y las vibraciones) viene de la SDI C-2017, la AISC 360-16 y la Guía de Diseño 11 de la AISC, y "
         "está marcado como tal."),
        ("¿Qué placa colaborante puedo usar?", "Trae placas de 38, 60 y 75 mm en calibres 22, 20 y 18 como catálogo "
         "referencial; puedes agregar la de tu fabricante con sus medidas, su Fy y, si las da, sus constantes m-k."),
        ("¿Diseña las conexiones?", "No: las conexiones de las vigas se diseñan con ConexionesALF. La memoria de "
         "LosaceroALF da el corte último Vu de cada viga, que es la reacción para diseñar la conexión."),
        ("¿Qué pasa si un paño no cumple?", "El programa lo marca en rojo y dice qué verificación falla y por cuánto. "
         "Con el perfil automático busca el que cumple; si la placa no alcanza, indica la línea de puntales."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria sale sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "LosaceroALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/losaceroalf",
        "description": "Losa colaborante y vigas compuestas con la E.090, la E.060 y la E.020: placa en "
                       "construcción, losa compuesta, conectores de corte, flechas, vibraciones, memoria, plano DXF "
                       "y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "losaceroalf",
        "title": "LosaceroALF · Losa colaborante y vigas compuestas E.090",
        "og_title": "LosaceroALF · Losa colaborante y vigas compuestas (E.090, E.060 y E.020)",
        "desc": "Losa colaborante (steel deck) y vigas compuestas con la E.090, la E.060 y la E.020: placa en el "
                "vaciado, conectores de corte, flechas, vibraciones, memoria, plano DXF y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "LosaceroALF para Windows",
            "h1": "Tu entrepiso de losa colaborante,",
            "h1em": "verificado de la placa a la viga",
            "lede": "LosaceroALF verifica la placa en el vaciado, la losa compuesta, las vigas secundarias y "
                    "principales con sus pernos de corte, las flechas y las vibraciones con la E.090, la E.060 y la "
                    "E.020. Te entrega la memoria, el plano y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "E.090", "E.060", "E.020"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 900,
                    "alt": "Resultados del piso de oficinas: perfiles, pernos, contraflecha, D/C y estado.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Relación D/C", "Estado en texto"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Contra ETABS y a mano"),
            ("#ejemplo", "doc", "Memoria y plano", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga LosaceroALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: un mezzanine en nave, un piso de oficinas y una ampliación de vivienda.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_LosaceroALF_1.2.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft; ETABS es marca de Computers and Structures, Inc. LosaceroALF es un "
              "desarrollo independiente de ALF_BIM y no está afiliado a esas empresas.",
        "jsonld": jsonld,
    }

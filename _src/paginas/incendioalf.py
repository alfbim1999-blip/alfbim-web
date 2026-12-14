"""Página de IncendioALF (ALF-44). Fuentes: el manual, la normativa, docs/COMPARACION_FASE3.md y las capturas de
la interfaz (centro comercial de 2 niveles con rociadores, DATOS DE PRUEBA). Preparada el 7-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["incendioalf"]
    ins = p["instalador"]
    img = "img/incendioalf/"

    funciones = section(
        sec_head("Qué hace", "Del uso del edificio a la bomba, la reserva y los planos",
                 "IncendioALF te dice qué sistemas exige la norma, calcula la red de montantes y rociadores, elige "
                 "la bomba y la reserva, y te entrega la memoria, el Excel, los planos y los metrados.")
        + outs([
            ("REQUISITOS", "Lo que exige la A.130", "Según el uso, los niveles y las áreas: red húmeda, gabinetes, "
             "rociadores, salidas para bomberos y bomba de 250 gpm, con su artículo.",
             ["Oficinas, salud, comercio", "Hospedaje y vivienda", "IS.010 4.4"]),
            ("MONTANTES", "Gabinetes y salidas de 65 mm", "Clases I, II y III con la presión en la válvula y en el "
             "pitón, la pérdida en la manguera y las válvulas reductoras.",
             ["IS.010 4.2 y 4.3", "A.130 art. 128 a 130", "NFPA 14 adicional"]),
            ("ROCIADORES", "Área de diseño y densidad", "Por riesgo ligero, ordinario o extra, con la cédula de "
             "diámetros, la presión en cada rociador y la sobredescarga.",
             ["q = K·√p", "Ramales y troncal", "Referencia NFPA 13"]),
            ("HIDRÁULICA", "Hazen-Williams en toda la red", "Fricción y accesorios por longitud equivalente; el "
             "escenario que pide más altura gobierna la bomba.",
             ["Motor de RedesInterioresALF", "Diámetros automáticos", "Presiones por nudo"]),
            ("BOMBA", "Curva, potencia y jockey", "Punto nominal, 150 % y válvula cerrada, punto de operación, "
             "succión, presión estática y bomba jockey con su arranque y parada.",
             ["Referencia NFPA 20", "175 psi máximo", "Reductoras sobre 100 psi"]),
            ("TAMBIÉN", "Reserva y siamesa", "Reserva por escenario y duración, entradas de 65 mm de la conexión "
             "para bomberos y la reserva lista para la cisterna de DotacionALF.",
             ["DotacionALF", "PresupuestoALF", "RedesInterioresALF"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un centro comercial calculado",
                 "Ejemplos: oficinas de 8 pisos, centro comercial con rociadores y hospital de 3 pisos, DATOS DE "
                 "PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 900,
             "Cifras clave, escenarios de cálculo, curva de la bomba con los puntos de diseño y de operación, e "
             "isométrico de la red.", "Resultados"),
            (img + "ui_detalle.jpg", 1500, 900,
             "Verificación con la A.130 y la IS.010: lo que no cumple en rojo, lo que hay que revisar en ámbar y lo "
             "que depende de un valor A CONFIRMAR en violeta.", "Verificación"),
            (img + "ui_requisitos.jpg", 1500, 900,
             "Requisitos por uso con el artículo de la norma, que se actualizan al cambiar los datos.", "Requisitos"),
            (img + "plano_dxf.jpg", 1500, 938,
             "Planos DXF con marco y cajetín: isométrico con diámetros y presiones, y detalles típicos.",
             "Planos DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_IncendioALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra soluciones exactas, un solucionador independiente, a mano y con una revisión de "
                 "especialista", "Cada versión pasa pruebas automáticas con soluciones exactas dentro de las pruebas.")
        + outs([
            ("HIDRÁULICA", "±0,17 %", "Caudal contra un solucionador independiente (Hazen-Williams en unidades NFPA) "
             "en los tres ejemplos y sus nueve escenarios; presión crítica a 0,04 m o menos.", [], " out-hl"),
            ("A MANO", "< 0,01 m", "Cálculo a mano independiente de los tres ejemplos y una revisión de especialista "
             "con todos los hallazgos altos y medios corregidos."),
            ("PRESUPUESTO", "Todo analizado", "La cadena IncendioALF → PresupuestoALF → DotacionALF: tuberías, "
             "gabinetes, rociadores, bombas, válvulas y siamesa con su análisis de precio."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_IncendioALF_1.4.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "Del uso del edificio a la memoria en seis pasos")
        + steps([
            ("Edificación", "Uso, niveles y áreas: el programa dice qué exige la norma."),
            ("Edificio", "Pisos, planta, montantes y la cota de la bomba."),
            ("Sistemas", "Montantes con gabinetes y salidas, y rociadores por riesgo."),
            ("Bomba", "Eficiencia, cierre, succión y duraciones de la reserva."),
            ("Calcula", "Escenarios, bomba, jockey, reserva, siamesa y verificación."),
            ("Exporta", "Memoria, Excel con fórmulas, planos DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La A.130 «Requisitos de Seguridad» y la IS.010 «Instalaciones Sanitarias para "
         "Edificaciones» del Reglamento Nacional de Edificaciones. NFPA 13, 14 y 20 se citan solo como referencia: "
         "sus valores van marcados A CONFIRMAR y son editables."),
        ("¿Calcula rociadores?", "Sí: sistemas húmedos por área de diseño y densidad para riesgo ligero, ordinario "
         "y extra, con la presión en cada rociador. No calcula sistemas secos, de diluvio ni de espuma."),
        ("¿Elige la bomba?", "Da el caudal y la altura de la bomba contra incendio, su curva supuesta, la potencia, "
         "la succión y la bomba jockey. La curva definitiva se confirma con el fabricante."),
        ("¿Se conecta con los otros programas?", "Exporta los metrados para PresupuestoALF, que les asigna los "
         "análisis de precios de incendio, y pasa la reserva a la cisterna de DotacionALF."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y los planos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "IncendioALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/incendioalf",
        "description": "Sistemas de agua contra incendio con la A.130 y la IS.010: requisitos por uso, montantes y "
                       "gabinetes, rociadores, cálculo por Hazen-Williams, bomba contra incendio y jockey, reserva, "
                       "conexión para bomberos, memoria, planos DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "incendioalf",
        "title": "IncendioALF · Agua contra incendio A.130 e IS.010",
        "og_title": "IncendioALF · Montantes, rociadores, bomba contra incendio y reserva (A.130 e IS.010)",
        "desc": "Sistemas de agua contra incendio con la A.130 y la IS.010: requisitos por uso, gabinetes, "
                "rociadores, Hazen-Williams, bomba y jockey, reserva, siamesa, memoria, planos DXF y metrados. Para "
                "Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "IncendioALF para Windows",
            "h1": "Tu sistema contra incendio,",
            "h1em": "calculado con la norma peruana",
            "lede": "IncendioALF te dice qué exige la A.130, calcula los gabinetes y los rociadores por "
                    "Hazen-Williams, elige la bomba y la reserva, y te entrega la memoria, los planos y los "
                    "metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "A.130", "IS.010", "NFPA como referencia"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 900,
                    "alt": "Resultados del centro comercial: bomba, reserva, escenarios y curva de la bomba.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "A CONFIRMAR en violeta"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Soluciones exactas, solucionador independiente y a mano"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga IncendioALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: un edificio de oficinas, un centro comercial con rociadores y un hospital.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_IncendioALF_1.4.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft; NFPA es marca de la National Fire Protection Association. "
              "IncendioALF es un desarrollo independiente de ALF_BIM y no está afiliado a esas organizaciones ni "
              "al MVCS.",
        "jsonld": jsonld,
    }

"""Página de GasNaturalALF (ALF-49). Fuentes: el manual, la normativa, docs/revision y las capturas de la interfaz
(edificio de 10 departamentos, DATOS DE PRUEBA). Preparada el 8-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["gasnaturalalf"]
    ins = p["instalador"]
    img = "img/gasnaturalalf/"

    funciones = section(
        sec_head("Qué hace", "Tu instalación de gas, del isométrico a la memoria",
                 "GasNaturalALF dimensiona la red interna de gas natural o GLP, verifica la presión en cada "
                 "artefacto y la ventilación de los ambientes con la EM.040, y te entrega la memoria, el Excel, el "
                 "isométrico y los metrados.")
        + outs([
            ("TUBERÍAS", "Diámetros automáticos", "Pole de la NTP 111.011, Renouard y Mueller; baja y media "
             "presión con caída y velocidad tramo a tramo.",
             ["Pole", "Renouard", "Mueller"]),
            ("RED", "Por tramos en isométrico", "Montantes, derivaciones, accesorios con longitud equivalente y "
             "corrección por desnivel.",
             ["Cobre", "PE-AL-PE", "Acero y PE"]),
            ("PRESIONES", "Cada artefacto verificado", "Etapas separadas por reguladores, pérdida en el medidor y "
             "presión mínima de llegada.",
             ["18–23 mbar", "Media presión", "GLP"]),
            ("EQUIPOS", "Regulación y medición", "Regulador, medidor y gabinete referenciales por caudal; "
             "cilindros de GLP en servicio y de reserva.",
             ["Reguladores", "Medidores", "Cilindros"]),
            ("VENTILACIÓN", "EM.040 capítulo 10", "Espacio confinado o no, aberturas al mismo piso, a otro piso o "
             "al exterior, combinada o mecánica.",
             ["4,8 m³/kW", "Rejillas", "Anexo H"]),
            ("ENTREGA", "Memoria, Excel e isométrico", "Word y PDF, Excel con fórmulas vivas, isométrico DXF con "
             "cuadro de tramos y metrados en formato S10.",
             ["PresupuestoALF", "DXF", "Excel"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una red calculada",
                 "Ejemplos: vivienda unifamiliar con gas natural; edificio de diez departamentos con montante en "
                 "media presión; y restaurante con GLP. Son DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Caudal, potencia, menor presión en artefacto y verificación; tramos con diámetro, caída y velocidad.",
             "Resultados"),
            (img + "ui_detalle.jpg", 1500, 844,
             "Presión de llegada a cada artefacto y regulador, con el isométrico de la red.",
             "Presiones"),
            (img + "ui_red.jpg", 1500, 844,
             "Tramos, materiales, accesorios y reguladores de la red.",
             "Red de tuberías"),
            (img + "plano_dxf.jpg", 1500, 938,
             "Isométrico DXF con cuadro de tramos, marco y cajetín.",
             "Isométrico DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_GasNaturalALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra ejemplos publicados, a mano y con una revisión de especialista",
                 "Cada versión pasa pruebas automáticas.")
        + outs([
            ("PUBLICADOS", "Igual", "Reproduce los ejemplos de Pole de la NTP 111.011, Renouard, la velocidad y "
             "los ejemplos de ventilación del Anexo H de la EM.040.", [], " out-hl"),
            ("A MANO", "±0,04 %", "Un cálculo independiente de los tres ejemplos coincide tramo por tramo en "
             "caudal, caída, presión y velocidad."),
            ("REVISIÓN", "Corregido", "Revisión de especialista: los hallazgos altos y medios corregidos y con "
             "prueba."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los supuestos clasificados están en <a href="tutoriales/'
          'Normativa_GasNaturalALF_1.1.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De los datos a la memoria en seis pasos")
        + steps([
            ("Proyecto y gas", "Gas natural o GLP y criterios."),
            ("Artefactos", "Potencia, tipo y nodo."),
            ("Red", "Tramos, materiales y reguladores."),
            ("Ventilación", "Volumen y método de cada ambiente."),
            ("Calcula", "Diámetros, presiones y velocidades."),
            ("Exporta", "Memoria, Excel, isométrico DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La Norma EM.040 Instalaciones de Gas del RNE (espacios confinados, ventilación, GLP) y "
         "las fórmulas de la NTP 111.011 según fuentes de acceso libre. Los supuestos que no salen de la norma se "
         "marcan como criterio, referencia o dato del proyecto."),
        ("¿Sirve para GLP?", "Sí: red con regulador de primera y segunda etapa, presión máxima de 20 psig en la "
         "línea y cilindros de 10 o 45 kg en servicio y de reserva."),
        ("¿Diseña el conducto de humos?", "No: la evacuación de los productos de la combustión (EM.040 capítulo 11) "
         "queda como aviso. Tampoco diseña la acometida ni la red externa de la concesionaria."),
        ("¿Elige el diámetro solo?", "Sí, si dejas el diámetro vacío; si escribes uno, lo verifica."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y el plano salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "GasNaturalALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/gasnaturalalf",
        "description": "Instalaciones internas de gas natural y GLP con la EM.040: tuberías por Pole, Renouard y "
                       "Mueller, presión en artefactos, reguladores, medidores, ventilación, memoria, Excel, "
                       "isométrico DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "gasnaturalalf",
        "title": "GasNaturalALF · Instalaciones de gas natural y GLP con la EM.040",
        "og_title": "GasNaturalALF · Tuberías de gas por Pole y Renouard con isométrico y memoria",
        "desc": "Instalaciones internas de gas natural y GLP con la EM.040: diámetros por Pole, Renouard y Mueller, "
                "presión en artefactos, reguladores, ventilación, memoria, Excel, isométrico DXF y metrados. Para "
                "Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "GasNaturalALF para Windows",
            "h1": "Tu instalación de gas,",
            "h1em": "verificada con la EM.040",
            "lede": "GasNaturalALF elige los diámetros, verifica la presión en cada artefacto y la ventilación de "
                    "cada ambiente, y te entrega la memoria, el isométrico y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "EM.040", "NTP 111.011", "Gas natural y GLP"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Resultados del edificio multifamiliar: caudal, presiones y tramos.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "Supuestos clasificados"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Ejemplos publicados y a mano"),
            ("#ejemplo", "doc", "Memoria e isométrico", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga GasNaturalALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: una vivienda, un edificio multifamiliar y un restaurante con GLP.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_GasNaturalALF_1.1.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft. GasNaturalALF es un desarrollo independiente de ALF_BIM y no "
              "está afiliado al Ministerio de Vivienda, a Osinergmin ni a las concesionarias de gas.",
        "jsonld": jsonld,
    }

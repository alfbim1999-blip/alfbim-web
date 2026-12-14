"""Página de ReservoriosALF (ALF-39). Fuentes: el manual, la normativa, docs/comparaciones/COMPARACIONES.md y las
capturas de la interfaz (reservorio circular de 20 m³ y rectangular de 50 m³, DATOS DE PRUEBA). Preparada el
6-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["reservoriosalf"]
    ins = p["instalador"]
    img = "img/reservoriosalf/"

    funciones = section(
        sec_head("Qué hace", "El reservorio completo, del volumen a la memoria",
                 "ReservoriosALF calcula la presión del agua y del relleno, el sismo hidrodinámico de Housner con la "
                 "E.030-2026, diseña el concreto con la E.060 y el criterio sanitario del ACI 350, y te entrega la "
                 "memoria, el plano, el Excel y los metrados.")
        + outs([
            ("TANQUES", "Circulares y rectangulares", "Apoyados, semienterrados, cisternas enterradas y la cuba de los "
             "tanques elevados, con cúpula, losa de techo o sin techo.",
             ["Volumen de SaneamientoRuralALF",
              "Cisterna de DotacionALF",
              "Borde libre de la R.M. 192"]),
            ("SISMO", "Housner con la E.030-2026", "Masas impulsiva y convectiva, periodos, cortante y momento en la "
             "base, presión vertical y oleaje.",
             ["Ci y Cc del espectro E.030",
              "Oleaje frente al borde libre",
              "Oleaje restringido por el techo"]),
            ("PAREDES", "Cáscara y placas", "Pared circular sobre la losa y paredes rectangulares como placas, con "
             "tracción anular y flexotracción.",
             ["Base empotrada, articulada o monolítica",
              "Envolvente de las bases",
              "Validado con SAP2000"]),
            ("CONCRETO", "Resistencia y fisuración", "E.060 con el factor de durabilidad sanitaria y el esfuerzo de "
             "servicio del ACI 350.",
             ["Cúpula y viga anillo",
              "Losa de fondo sobre resortes",
              "Losa de techo con tierra"]),
            ("CIMENTACIÓN", "Suelo, volteo y flotación", "Presión en el suelo con sismo, volteo, deslizamiento y "
             "flotación del tanque vacío con napa.",
             ["Subpresión de la napa",
              "Relleno con sismo",
              "Lo que no cumple, con la razón"]),
            ("ENTREGA", "Memoria, plano y metrados", "Memoria en Word y PDF, Excel con las fórmulas de Housner vivas, "
             "plano DXF y metrados para PresupuestoALF.",
             ["Planta, corte y cuadro de armados",
              "Water stop, pasamuros y tapa",
              "Todas las partidas con precio"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un reservorio calculado",
                 "Ejemplos: reservorio circular de 20 m³ con cúpula, rectangular de 50 m³ en zona 3 y cisterna de "
                 "15 m³ con napa, DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 824,
             "Cifras clave, sismo de Housner por dirección y avisos del oleaje.",
             "Resultados del reservorio"),
            (img + "ui_rectangular.jpg", 1500, 844,
             "Corte, envolventes de la pared y presiones del reservorio rectangular.",
             "Reservorio rectangular"),
            (img + "ui_armados.jpg", 1500, 844,
             "Cuadro de armados y todas las verificaciones con su referencia y su relación D/C.",
             "Armados y verificaciones"),
            (img + "plano_dxf.jpg", 1500, 938,
             "Plano DXF: planta, corte A-A, detalles de water stop, pasamuros y tapa sanitaria, y cuadro de armados.",
             "Plano DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_ReservoriosALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Con un ejemplo publicado, SAP2000 y una revisión de especialista",
                 "Cada versión pasa pruebas automáticas con cuentas a mano dentro de las pruebas.")
        + outs([
            ("PUBLICADO", "≤ 0,1 %", "Reservorio circular de 2 500 m³ de una tesis PUCP: masas impulsiva y convectiva, "
             "alturas y periodo convectivo iguales.", [], " out-hl"),
            ("SAP2000", "≤ 2 % a 5 %", "Pared circular, pared rectangular y reservorio completo con el mismo modelo; "
             "las simplificaciones quedan del lado seguro."),
            ("PRESUPUESTO", "Todo analizado", "La cadena SaneamientoRuralALF → ReservoriosALF → PresupuestoALF con "
             "cuatro tanques: todas las partidas con su análisis de precio."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_ReservoriosALF_1.1.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "Del volumen a la memoria en cuatro pasos")
        + steps([
            ("Tanque", "Forma, medidas y techo; el volumen se importa de SaneamientoRuralALF o DotacionALF."),
            ("Materiales y suelo", "Concreto, recubrimientos y los datos del estudio de suelos, con la napa."),
            ("Sismo y cálculo", "Zona y perfil de la E.030-2026; un clic y todo se verifica."),
            ("Exporta", "Memoria Word y PDF, Excel con fórmulas, plano DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La E.060 «Concreto Armado», la E.030 «Diseño Sismorresistente» de 2026, la E.050, la "
         "OS.030 y la R.M. 192-2018-VIVIENDA. El método sísmico de Housner y los criterios sanitarios vienen del "
         "ACI 350 y del ACI 350.3 y están marcados como tales."),
        ("¿Sirve para reservorios rurales?", "Sí: importa el volumen, la forma y la altura de agua del Excel de "
         "SaneamientoRuralALF y revisa el borde libre mínimo de 0,30 m de la R.M. 192."),
        ("¿Y para cisternas de edificios?", "Sí: importa la cisterna de DotacionALF, con el relleno, la tierra sobre "
         "el techo, la napa y la flotación del tanque vacío."),
        ("¿Calcula tanques elevados?", "Calcula la cuba. La estructura de soporte (columnas o fuste) no está en esta "
         "versión."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria sale sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "ReservoriosALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/reservoriosalf",
        "description": "Análisis y diseño de reservorios y tanques de concreto armado con la E.060, la E.030-2026 y el "
                       "ACI 350.3: sismo de Housner, paredes, cúpula, losas, cimentación, memoria, plano DXF y "
                       "metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "reservoriosalf",
        "title": "ReservoriosALF · Reservorios y tanques de concreto armado",
        "og_title": "ReservoriosALF · Análisis y diseño de reservorios y tanques (E.060, E.030-2026, ACI 350.3)",
        "desc": "Análisis y diseño de reservorios y tanques de concreto armado con la E.060, la E.030-2026 y el ACI "
                "350.3: sismo de Housner, paredes, cúpula, cimentación, memoria, plano DXF y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "ReservoriosALF para Windows",
            "h1": "Tu reservorio,",
            "h1em": "sismorresistente y estanco",
            "lede": "ReservoriosALF calcula la presión del agua y del suelo, el sismo hidrodinámico de Housner con la "
                    "E.030-2026, diseña las paredes, la cúpula y las losas con la E.060 y el criterio sanitario del "
                    "ACI 350, y verifica la cimentación. Te entrega la memoria, el plano y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "E.060", "E.030-2026", "ACI 350.3"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 824,
                    "alt": "Resultados del reservorio circular: verificaciones, sismo de Housner y avisos.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Relación D/C", "Oleaje y borde libre"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Tesis publicada y SAP2000"),
            ("#ejemplo", "doc", "Memoria y plano", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga ReservoriosALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: un reservorio circular, uno rectangular y una cisterna enterrada.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_ReservoriosALF_1.1.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft; SAP2000 es marca de Computers and Structures, Inc. ReservoriosALF "
              "es un desarrollo independiente de ALF_BIM y no está afiliado a esas empresas.",
        "jsonld": jsonld,
    }

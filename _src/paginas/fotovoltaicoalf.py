"""Página de FotovoltaicoALF (ALF-45). Fuentes: el manual, la normativa, docs/ALF-45_comparacion_fase3.md y las
capturas de la interfaz (vivienda rural aislada en Chota, DATOS DE PRUEBA). Preparada el 7-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["fotovoltaicoalf"]
    ins = p["instalador"]
    img = "img/fotovoltaicoalf/"

    funciones = section(
        sec_head("Qué hace", "El sistema fotovoltaico completo, de las cargas al expediente",
                 "FotovoltaicoALF dimensiona el generador, las baterías, el regulador, el inversor, los conductores, "
                 "las protecciones, la puesta a tierra y la estructura, verifica la Norma DGE y el CNE-Utilización y "
                 "te entrega la memoria, los planos, el Excel y los metrados.")
        + outs([
            ("AISLADO", "Vivienda, posta o local", "Cuadro de cargas AC y DC con arranque de motores, uso no "
             "simultáneo y días por semana; autonomía de 3 días o más.",
             ["Norma DGE 203-2015", "PWM o MPPT", "Batería con frío"]),
            ("BOMBEO", "Agua potable rural", "Caudal y altura importados de SaneamientoRuralALF, motobomba "
             "corregida por altitud y ventana del variador.",
             ["Hazen-Williams", "Sin baterías", "SaneamientoRuralALF"]),
            ("RED", "Autoconsumo", "Inversor de red, producción mensual y anual, autoconsumo e inyección, con el "
             "aviso del D.L. 1221.",
             ["Relación DC/AC", "Inyección", "Dato del proyecto (distribuidora)"]),
            ("RECURSO", "Sol de tu localidad", "Irradiación de NASA POWER para 32 localidades (o la tuya), sobre el "
             "plano inclinado y con el mes de diseño.",
             ["Inclinación 15° a 20°", "Mes crítico", "Temperatura mínima"]),
            ("INSTALACIÓN", "Conductores y protecciones", "Capacidad y caída de tensión del CNE-U, fusibles gPV, "
             "seccionador, SPD, interruptores y puesta a tierra ≤ 25 Ω.",
             ["CNE-U 350 y 050-102", "In ≤ Iz", "Rótulo 350-004"]),
            ("ESTRUCTURA", "Soporte con viento", "Presión de viento de la E.020 sobre el generador, flecha de la "
             "correa, anclaje y poste.",
             ["E.020", "EM.080", "Suelo, techo o poste"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un sistema calculado",
                 "Ejemplos: vivienda y puesto de salud aislados en Chota, bombeo solar directo y local comunal "
                 "conectado a la red, DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Cifras clave, recurso solar con el mes de diseño y balance de energía de cada mes.",
             "Resultados"),
            (img + "ui_detalle.jpg", 1500, 844,
             "Verificaciones: lo que no cumple en rojo y lo que depende de un criterio, referencia o dato del proyecto en violeta.",
             "Verificaciones"),
            (img + "ui_cargas.jpg", 1500, 844,
             "Cuadro de cargas con tipo AC o DC, arranque, uso simultáneo y días por semana.",
             "Cargas"),
            (img + "plano_dxf.jpg", 1500, 1037,
             "Planos DXF con marco y cajetín: diagrama unifilar con protecciones y puesta a tierra.",
             "Planos DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_FotovoltaicoALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra PVGIS de la Comisión Europea, a mano y con una revisión de especialista",
                 "Cada versión pasa pruebas automáticas.")
        + outs([
            ("RECURSO", "−0,7 %", "Irradiación anual sobre el plano inclinado contra PVGIS para la misma "
             "localidad.", [], " out-hl"),
            ("RED", "−0,5 %", "Producción anual del sistema conectado a la red contra PVGIS PVcalc."),
            ("AISLADO", "0 % de cortes", "El sistema aislado de la vivienda simulado día a día con PVGIS SHScalc: "
             "ningún día sin energía."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_FotovoltaicoALF.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De las cargas a la memoria en seis pasos")
        + steps([
            ("Proyecto", "Aislado, bombeo directo o conectado a la red."),
            ("Ubicación", "Elige la localidad o escribe la irradiación de otra fuente."),
            ("Cargas", "Cuadro de cargas, consumo anual o el bombeo de SaneamientoRuralALF."),
            ("Equipos", "Ficha del módulo y de la batería, y los criterios de diseño."),
            ("Instalación", "Tramos de conductores y estructura de soporte."),
            ("Exporta", "Memoria, Excel con fórmulas, planos DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "La Norma DGE «Especificación Técnica del Sistema Fotovoltaico y sus componentes para "
         "Electrificación Rural» (R.D. 203-2015-MEM/DGE), el CNE-Utilización (Sección 350 y reglas de conductores, "
         "protección y puesta a tierra) y las normas E.020 y EM.080 del RNE. Lo que no fija una norma vigente va "
         "marcado como criterio, referencia o dato del proyecto."),
        ("¿De dónde sale la radiación solar?", "De NASA POWER (climatología 2001-2025, acceso abierto) para 32 "
         "localidades de los 24 departamentos del Perú. También puedes escribir la irradiación del Atlas de Energía Solar del Perú o de "
         "tus mediciones."),
        ("¿Sirve para bombeo de agua?", "Sí: importa el caudal y la altura del proyecto de SaneamientoRuralALF y "
         "calcula la motobomba, el generador y el variador, sin baterías."),
        ("¿Se conecta con los otros programas?", "Toma el bombeo de SaneamientoRuralALF y entrega los metrados para "
         "PresupuestoALF, con todas las partidas con su análisis de precio."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y los planos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "FotovoltaicoALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/fotovoltaicoalf",
        "description": "Sistemas fotovoltaicos aislados, bombeo solar y conexión a la red con la Norma DGE y el "
                       "CNE-Utilización: generador, baterías, regulador, inversor, conductores, protecciones, puesta "
                       "a tierra, estructura, memoria, planos DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "fotovoltaicoalf",
        "title": "FotovoltaicoALF · Sistemas fotovoltaicos rurales con la Norma DGE",
        "og_title": "FotovoltaicoALF · Sistemas aislados, bombeo solar y conexión a la red (Norma DGE y CNE-U)",
        "desc": "Sistemas fotovoltaicos con la Norma DGE y el CNE-Utilización: generador, baterías, regulador, "
                "inversor, conductores, protecciones, puesta a tierra, estructura, memoria, planos DXF y metrados. "
                "Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "FotovoltaicoALF para Windows",
            "h1": "Tu sistema fotovoltaico,",
            "h1em": "calculado y listo para el expediente",
            "lede": "FotovoltaicoALF dimensiona sistemas aislados, de bombeo y conectados a la red con la Norma DGE "
                    "y el CNE-Utilización, y te entrega la memoria, los planos y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "Norma DGE", "CNE-U 350", "E.020"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Resultados de la vivienda de Chota: generador, baterías, energía y verificaciones.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "Criterio o dato en violeta"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "Contra PVGIS, a mano y por un especialista"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga FotovoltaicoALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae cuatro "
                    "ejemplos: vivienda, puesto de salud, bombeo solar y local conectado a la red.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_FotovoltaicoALF.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft. FotovoltaicoALF es un desarrollo independiente de ALF_BIM y no "
              "está afiliado a esas empresas, al MINEM ni a la NASA.",
        "jsonld": jsonld,
    }

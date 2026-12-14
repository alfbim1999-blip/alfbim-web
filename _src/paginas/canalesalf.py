"""Página de CanalesALF (ALF-47). Fuentes: el manual, la normativa, docs/comparacion_fase3.md y las capturas de la
interfaz (canal de riego de Chota, DATOS DE PRUEBA). Preparada el 7-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["canalesalf"]
    ins = p["instalador"]
    img = "img/canalesalf/"

    funciones = section(
        sec_head("Qué hace", "Tu canal de riego, de la cédula de cultivo a los planos",
                 "CanalesALF calcula la demanda de agua, diseña la sección y el perfil del canal y sus obras de arte "
                 "con la ANA y MIDAGRI, y te entrega la memoria de cálculo, los planos, el Excel y los metrados.")
        + outs([
            ("DEMANDA", "Caudal de diseño", "ETo por Penman-Monteith o Hargreaves, Kc por etapas, precipitación "
             "efectiva, eficiencias y módulo de riego del mes crítico.",
             ["FAO-56", "MIDAGRI", "Qd = 1,10 Q"]),
            ("SECCIÓN", "Canal por Manning", "Máxima eficiencia, mínima infiltración o ancho fijo; velocidades, "
             "Froude, borde libre y espesor del revestimiento.",
             ["ANA 2010", "Revestido o en tierra", "Tramos"]),
            ("PERFIL", "Trazo y rasante", "Eje y terreno de TopografiaALF, curvas contra el radio mínimo y caídas "
             "automáticas donde el canal quedaría en relleno.",
             ["TopografiaALF", "Curvas", "Caídas"]),
            ("OBRAS", "Obras de arte", "Caídas, rápidas con poza, tomas laterales, alcantarillas, acueductos, "
             "desarenadores y partidores.",
             ["Rand", "Resalto", "Arkhangelski"]),
            ("ESTRUCTURA", "Concreto armado", "Cajón «U» y marcos con empuje de tierras y agua; el acueducto como "
             "viga; acero y fisuración.",
             ["Motores ALF", "Acero", "Fisuración"]),
            ("ENTREGA", "Memoria, planos y metrados", "Word y PDF, Excel con fórmulas vivas, planos DXF con cajetín "
             "y metrados en formato S10.",
             ["PresupuestoALF", "DXF", "Excel"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve un canal calculado",
                 "Ejemplos: canal de 3 km en Chota con caídas, toma y alcantarilla; rápida con poza disipadora; y "
                 "acueducto sobre una quebrada. Son DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Cifras clave, demanda mensual, planta del eje con las obras y perfil longitudinal.",
             "Resultados"),
            (img + "ui_detalle.jpg", 1500, 844,
             "Tramos, curvas y obras de arte con su estado: lo que no cumple en rojo.",
             "Verificación"),
            (img + "ui_demanda.jpg", 1500, 844,
             "Cédula de cultivo, clima de la estación y caudal de diseño al instante.",
             "Demanda de agua"),
            (img + "plano_dxf.jpg", 1500, 656,
             "Planos DXF con marco y cajetín: planta, perfil con guitarra, secciones típicas y obras de arte.",
             "Planos DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_CanalesALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra los ejemplos publicados, a mano y con una revisión de especialista",
                 "Cada versión pasa pruebas automáticas.")
        + outs([
            ("FAO-56", "5,73 mm/día", "El ejemplo 17 de FAO-56 da una ETo de 5,72 mm/día; el programa, 5,73.",
             [], " out-hl"),
            ("ANA", "Igual", "Caída vertical, rápida con poza, desarenador y partidores de los ejemplos de la ANA: "
             "mismos tirantes, conjugados, umbrales y anchos."),
            ("REVISIÓN", "Corregido", "Cálculo a mano independiente y revisión de especialista: todos los hallazgos "
             "altos y medios corregidos y con prueba."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que las normas no precisan están en <a href="tutoriales/'
          'Normativa_CanalesALF_1.2.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De los datos a la memoria en siete pasos")
        + steps([
            ("Proyecto", "Nombre, ubicación, zona UTM y región."),
            ("Demanda", "Clima de la estación y cédula de cultivo."),
            ("Trazo", "Eje y perfil de TopografiaALF o de un CSV."),
            ("Tramos", "Pendiente, rugosidad, talud y revestimiento."),
            ("Obras", "Caídas, rápidas, tomas, alcantarillas y más."),
            ("Calcula", "Demanda, secciones, perfil, obras y estructura."),
            ("Exporta", "Memoria, Excel, planos DXF y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "Los criterios de diseño de obras hidráulicas de la ANA (2010), los estándares técnicos "
         "de riego de MIDAGRI (2022), FAO-56 para la evapotranspiración y el manual de hidrología, hidráulica y "
         "drenaje del MTC para las alcantarillas. Lo que no fijan va marcado A CONFIRMAR y es editable."),
        ("¿De dónde salen los Kc y el clima?", "El programa trae plantillas de cultivos con los Kc de FAO-56; el "
         "clima es el de la estación de SENAMHI que elijas. Ambos se confirman con el estudio agronómico."),
        ("¿Qué obras de arte diseña?", "Caídas verticales, rápidas con poza disipadora, tomas laterales con "
         "compuerta, alcantarillas, acueductos, desarenadores y partidores, con su estructura de concreto armado. "
         "No diseña bocatomas, sifones ni aforadores."),
        ("¿Se conecta con los otros programas?", "Toma el eje y el perfil del terreno de TopografiaALF y exporta "
         "los metrados para PresupuestoALF."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y los planos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "CanalesALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/canalesalf",
        "description": "Canales de riego y obras de arte con la ANA y MIDAGRI: demanda de agua por cédula de "
                       "cultivo, sección por Manning, perfil con caídas, rápidas, tomas, alcantarillas, acueductos, "
                       "desarenadores y partidores, memoria, planos DXF y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "canalesalf",
        "title": "CanalesALF · Canales de riego y obras de arte con la ANA y MIDAGRI",
        "og_title": "CanalesALF · Demanda de agua, canal, caídas, rápidas y alcantarillas",
        "desc": "Canales de riego con la ANA y MIDAGRI: demanda por cédula de cultivo (FAO-56), sección por Manning, "
                "perfil con caídas automáticas y obras de arte con su estructura, memoria, planos DXF y metrados. "
                "Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "CanalesALF para Windows",
            "h1": "Tu canal de riego y sus obras de arte,",
            "h1em": "calculados con la ANA",
            "lede": "CanalesALF calcula la demanda de agua de la cédula de cultivo, diseña el canal, su perfil y sus "
                    "obras de arte, y te entrega la memoria, los planos y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "ANA", "MIDAGRI", "FAO-56"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Resultados del canal de Chota: demanda mensual, planta del eje y perfil.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "A CONFIRMAR editable"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "FAO-56, ANA y a mano"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel y DXF"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga CanalesALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: un canal de 3 km con sus obras, una rápida con poza y un acueducto.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_CanalesALF_1.2.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft. CanalesALF es un desarrollo independiente de ALF_BIM y no está "
              "afiliado a la ANA, a MIDAGRI, a la FAO ni al MTC.",
        "jsonld": jsonld,
    }

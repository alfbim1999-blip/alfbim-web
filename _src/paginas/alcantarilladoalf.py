"""Página de AlcantarilladoALF (ALF-46). Fuentes: el manual, la normativa, docs/comparacion_epanet.json y las capturas
de la interfaz (habilitación urbana de Chota, DATOS DE PRUEBA). Preparada el 7-dic-2026; no publicada."""
import json


def pagina(g):
    section, sec_head, outs, shots, steps = g["section"], g["sec_head"], g["outs"], g["shots"], g["steps"]
    P = g["P"]
    p = P["alcantarilladoalf"]
    ins = p["instalador"]
    img = "img/alcantarilladoalf/"

    funciones = section(
        sec_head("Qué hace", "Las redes de la habilitación, del trazo a la memoria",
                 "AlcantarilladoALF calcula la población y los caudales, diseña los colectores y la red de agua con "
                 "el RNE y te entrega la memoria de cálculo, los planos, el Excel, la red para EPANET y los metrados.")
        + outs([
            ("POBLACIÓN", "Caudales de diseño", "Proyección aritmética, geométrica o por lotes; dotación por clima, "
             "k1, k2, k3, retorno e infiltración; incendio según la localidad.",
             ["OS.100", "OS.070 Anexo 1", "Inicio y fin de periodo"]),
            ("DESAGÜE", "Colectores por tensión tractiva", "Diámetro y pendiente con τ ≥ 1 Pa, y/D ≤ 0,75, velocidad "
             "crítica y máxima; cotas al milímetro sin perder la verificación.",
             ["OS.070 4.6", "Manning n = 0,013", "Qmín 1,5 L/s"]),
            ("BUZONES", "Claves, fondos y caídas", "Buzón o buzoneta, claves iguales al subir el diámetro, "
             "dispositivo de caída, empalme por claves a un colector existente.",
             ["OS.070 4.8", "Tabla N.° 1", "Tramos existentes"]),
            ("AGUA", "Mallas como EPANET", "Método del gradiente con Hardy Cross de comprobación; presiones, "
             "velocidades, hidrantes y escenario de incendio.",
             ["OS.050", "Hazen-Williams", "Exporta .inp"]),
            ("PLANTA", "Llegada a la PTAR", "Caudal medio, máximo horario y mínimo cada 5 años, con la carga de "
             "DBO y de sólidos.",
             ["OS.090 4.3", "Año 0 al final", "Singulares"]),
            ("ENTREGA", "Memoria, planos y metrados", "Word y PDF, Excel con fórmulas vivas, planos DXF con perfiles "
             "y guitarra, y metrados en formato S10.",
             ["PresupuestoALF", "TopografiaALF", "EPANET"]),
        ], cls="outs outs-3"),
        "funciones", first=True)

    ejemplo = section(
        sec_head("El resultado", "Así se ve una habilitación calculada",
                 "Ejemplos: habilitación urbana de 240 lotes en Chota, ampliación de alcantarillado en Cajamarca y "
                 "red de agua de tres mallas, DATOS DE PRUEBA que vienen con el programa.")
        + shots([
            (img + "ui_resultados.jpg", 1500, 844,
             "Cifras clave, planta del desagüe y del agua, y perfil del colector principal.",
             "Resultados"),
            (img + "ui_detalle.jpg", 1500, 844,
             "Tramos, buzones, nudos y tuberías con su estado: lo que no cumple en rojo.",
             "Verificación"),
            (img + "ui_desague.jpg", 1500, 844,
             "Buzones y tramos: se escriben, se importan de CSV o DXF y toman las cotas de TopografiaALF.",
             "Red de desagüe"),
            (img + "plano_dxf.jpg", 1500, 656,
             "Planos DXF con marco y cajetín: planta, perfiles longitudinales con guitarra y detalles típicos.",
             "Planos DXF"),
        ], style="margin-top:.5rem")
        + '<p class="fine" style="margin-top:1.2rem">Sin licencia, el programa funciona completo; la memoria lleva la '
          'marca «VERSIÓN DE EVALUACIÓN». <a href="%s" target="_blank" rel="noopener">Ver una memoria de muestra '
          '(PDF)</a>.</p>' % "tutoriales/Muestra_Memoria_AlcantarilladoALF.pdf",
        "ejemplo")

    validacion = section(
        sec_head("Validado", "Contra EPANET, tablas publicadas, a mano y con una revisión de especialista",
                 "Cada versión pasa pruebas automáticas con soluciones exactas.")
        + outs([
            ("EPANET 2.3", "Igual", "Dos redes de 3 y 6 mallas resueltas también con EPANET: caudales a 0,00001 L/s "
             "y presiones a 0,001 m.", [], " out-hl"),
            ("MANNING", "< 0,4 %", "Flujo en sección circular parcialmente llena contra la tabla publicada de q/Q y "
             "v/V para y/D de 0,2 a 0,9."),
            ("REVISIÓN", "Corregido", "Cálculo a mano independiente y revisión de especialista: todos los hallazgos "
             "altos y medios corregidos y con prueba."),
        ], cls="outs outs-3")
        + '<p class="fine">Los criterios y los puntos que la norma no precisa están en <a href="tutoriales/'
          'Normativa_AlcantarilladoALF_1.2.pdf" target="_blank" rel="noopener">Criterios normativos (PDF)</a>.</p>',
        "validacion")

    pasos = section(
        sec_head("Cómo funciona", "De los datos a la memoria en seis pasos")
        + steps([
            ("Proyecto", "Habilitación, ampliación o red de agua; EPS y zona UTM."),
            ("Población", "Método, tasa o lotes, dotación y coeficientes."),
            ("Desagüe", "Buzones y tramos a mano, desde CSV o desde un DXF."),
            ("Agua", "Reservorios, nudos, tuberías e hidrantes."),
            ("Calcula", "Colectores, mallas, incendio y llegada a la planta."),
            ("Exporta", "Memoria, Excel, planos DXF, EPANET y metrados para PresupuestoALF."),
        ]),
        "")

    faq_items = [
        ("¿Qué normas usa?", "Las del Reglamento Nacional de Edificaciones: OS.070 para el alcantarillado, OS.050 "
         "para la red de agua, OS.100 para la población, la dotación y los coeficientes, y OS.090 para los caudales "
         "de llegada a la planta. Lo que la norma no fija va marcado A CONFIRMAR y es editable."),
        ("¿Sirve para zonas rurales?", "No: la OS.070 y la OS.050 son para localidades de más de 2000 habitantes. "
         "Para lo rural está SaneamientoRuralALF."),
        ("¿Reemplaza a EPANET?", "Resuelve la red en régimen permanente con el mismo método y exporta el archivo "
         ".inp para que la abras en EPANET si quieres simular en el tiempo."),
        ("¿Se conecta con los otros programas?", "Toma las cotas del terreno de TopografiaALF y exporta los "
         "metrados para PresupuestoALF."),
        ("¿Qué incluye la versión gratuita?", "Todo el cálculo y todas las salidas. Con la licencia, que es por "
         "computadora, la memoria y los planos salen sin la marca «VERSIÓN DE EVALUACIÓN»."),
    ]

    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "AlcantarilladoALF",
        "applicationCategory": "BusinessApplication", "operatingSystem": "Windows 10, Windows 11",
        "softwareVersion": ins["version"], "url": "https://www.alfbim.com/alcantarilladoalf",
        "description": "Redes urbanas de alcantarillado y agua potable con el RNE (OS.070, OS.050, OS.100): "
                       "colectores por tensión tractiva, buzones, red en mallas, incendio, memoria, planos DXF, "
                       "EPANET y metrados.",
        "offers": {"@type": "Offer", "price": str(p["precio"]["mensual"]), "priceCurrency": "PEN"},
        "author": {"@type": "Person", "name": "Anderson Irigoín Colunche"}}, ensure_ascii=False) + "</script>"

    return {
        "id": "alcantarilladoalf",
        "title": "AlcantarilladoALF · Redes de alcantarillado y agua potable OS.070 y OS.050",
        "og_title": "AlcantarilladoALF · Colectores, buzones y redes de agua en mallas con el RNE",
        "desc": "Redes urbanas de alcantarillado y agua potable con el RNE: población y caudales, colectores por "
                "tensión tractiva, buzones, mallas por el método del gradiente, incendio, memoria, planos DXF, EPANET "
                "y metrados. Para Windows.",
        "nav": [("#funciones", "Funciones"), ("#ejemplo", "Ejemplo"), ("#validacion", "Validación"),
                ("#precios", "Precios"), ("#preguntas", "Preguntas")],
        "hero": {
            "crumb": "AlcantarilladoALF para Windows",
            "h1": "Desagüe y agua de tu habilitación,",
            "h1em": "calculados con el RNE",
            "lede": "AlcantarilladoALF diseña los colectores y los buzones con la OS.070, resuelve la red de agua en "
                    "mallas con la OS.050 y te entrega la memoria, los planos, la red para EPANET y los metrados.",
            "cta2": ("#validacion", "Ver la validación"),
            "trial": 'Gratis con todas las funciones · <a href="%s" target="_blank" rel="noopener">Manual (PDF)</a>'
                     % p["manual"],
            "meta": ["Windows 10 / 11", "OS.070", "OS.050", "EPANET"],
            "img": {"src": img + "ui_resultados.jpg", "w": 1500, "h": 844,
                    "alt": "Resultados de la habilitación de Chota: plantas del desagüe y del agua y perfil.",
                    "cap": "Resultados del ejemplo",
                    "legend": ["Estado en texto", "A CONFIRMAR editable"]},
        },
        "tiles": [
            ("#descargar", "down", "Descargar gratis", "Instalador para Windows 10 y 11"),
            ("#validacion", "check", "Validado", "EPANET, tabla publicada y a mano"),
            ("#ejemplo", "doc", "Memoria y planos", "Word, PDF, Excel, DXF e INP"),
        ],
        "secciones": [funciones, ejemplo, validacion, pasos],
        "faq": faq_items,
        "dl_titulo": "Descarga AlcantarilladoALF gratis",
        "dl_texto": "Instalador para Windows 10 y 11; no necesita Python ni permisos de administrador. Trae tres "
                    "ejemplos: una habilitación urbana, una ampliación de alcantarillado y una red de agua.",
        "dl_extra": '<a class="btn btn-ghost" href="tutoriales/Normativa_AlcantarilladoALF_1.2.pdf" target="_blank" '
                    'rel="noopener">Criterios normativos (PDF)</a>',
        "plataforma": "Windows 10 / 11",
        "tm": "Excel y Word son marcas de Microsoft. EPANET es un programa de la EPA de los Estados Unidos. "
              "AlcantarilladoALF es un desarrollo independiente de ALF_BIM y no está afiliado a esas entidades ni al "
              "Ministerio de Vivienda.",
        "jsonld": jsonld,
    }

#!/usr/bin/env python3
"""Generador de www.alfbim.com.

Uso:  python3 _src/build.py

- Lee _src/config.json (precios, contacto, redes, instaladores).
- Genera las páginas de producto descritas en _src/paginas/*.py con el diseño de _src/base_producto.html.
- Genera index.html (catálogo por especialidad) desde _src/base_index.html.
- Actualiza en las páginas hechas a mano (aceroalf, presupuestoalf, ...) los bloques de precios y descarga.
"""
import math, html, json, re, importlib.util, pathlib, urllib.parse

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SRC = RAIZ / "_src"
CFG = json.loads((SRC / "config.json").read_text(encoding="utf-8"))
P = CFG["productos"]
OTROS = {k: v for k, v in CFG.get("otros_productos", {}).items() if not k.startswith("_")}
E = html.escape

# ---------------------------------------------------------------- utilidades
def wa(msg):
    return "https://wa.me/%s?text=%s" % (CFG["contacto"]["whatsapp"], urllib.parse.quote(msg, safe=""))

def soles(x):
    return ("S/ {:,.0f}".format(x)) if float(x).is_integer() else ("S/ {:,.2f}".format(x))

def usd(x):
    return "≈ US$ %.2f" % (x / CFG["tipo_cambio"])

def mb(b):
    if b < 1024 * 1024:
        return "%d KB" % round(b / 1024)
    return "%.1f MB" % (b / 1048576) if b < 10 * 1048576 else "%d MB" % round(b / 1048576)

def nombre_html(pid):
    """AceroALF -> Acero<em>ALF</em> (para el estilo de marca)."""
    n = P[pid]["nombre"]
    if P[pid].get("marca"):
        return E(n) + ' <em>' + E(P[pid]["marca"]) + '</em>'
    if n.endswith("ALF"):
        return E(n[:-3]) + "<em>ALF</em>"
    return E(n)

def url_descarga(pid):
    ins = P[pid]["instalador"]
    if ins["archivo"].lower().endswith(".exe") and CFG.get("descargas_base_github"):
        return CFG["descargas_base_github"] + ins["archivo"]
    return CFG["descargas_base"] + ins["archivo"]

def pagina(pid):
    return pid + ".html"

ICON = {
    "down": '<path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19h14"/>',
    "table": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 9h16M4 14h16M9 9v11"/>',
    "cube": '<path d="M12 3 4 7.5v9L12 21l8-4.5v-9L12 3Z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    "drop": '<path d="M12 3s6 6.4 6 11a6 6 0 0 1-12 0c0-4.6 6-11 6-11Z"/>',
    "bolt": '<path d="M13 3 5 14h6l-1 7 8-11h-6l1-7Z"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "bell": '<path d="M6 16V11a6 6 0 1 1 12 0v5l2 2H4l2-2Z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/>',
    "pump": '<circle cx="12" cy="12" r="7"/><path d="M12 5v7l4 3"/>',
    "gift": '<rect x="4" y="9" width="16" height="11" rx="1"/><path d="M4 13h16M12 9v11M12 9S10 4 7.5 5.5 9 9 12 9Zm0 0s2-5 4.5-3.5S15 9 12 9Z"/>',
}
def svg(name, size=24):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>' % ICON[name])

ARROW_DOWN = '<span class="ic" aria-hidden="true"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3v9M4.5 8.5 8 12l3.5-3.5"/></svg></span>'
ARROW_OUT = '<span class="ic" aria-hidden="true"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 11 11 5M6 5h5v5"/></svg></span>'

# ---------------------------------------------------------------- bloques de contenido
def sec_head(eyebrow, h2, lede=""):
    s = '<div class="sec-head"><p class="eyebrow">%s</p><h2>%s</h2>' % (eyebrow, h2)
    if lede:
        s += '<p class="lede">%s</p>' % lede
    return s + "</div>"

def outs(items, cls="outs"):
    h = '<div class="%s">' % cls
    for it in items:
        code, h3, p = it[0], it[1], it[2]
        lis = it[3] if len(it) > 3 else []
        extra = it[4] if len(it) > 4 else ""
        h += '<div class="out%s"><span class="code">%s</span><h3>%s</h3><p>%s</p>' % (extra, code, h3, p)
        if lis:
            h += "<ul>" + "".join("<li>%s</li>" % li for li in lis) + "</ul>"
        h += "</div>"
    return h + "</div>"

def shots(items, cls="shots shots-ui", style=""):
    h = '<div class="%s"%s>' % (cls, (' style="%s"' % style) if style else "")
    for it in items:
        src, w, hh, alt, cap = it[:5]
        st = ' style="grid-column:1/-1"' if len(it) > 5 and it[5] == "wide" else ""
        h += ('<figure class="shot"%s><img src="%s" width="%d" height="%d" loading="lazy" alt="%s">'
              '<figcaption>%s</figcaption></figure>') % (st, src, w, hh, E(alt), cap)
    return h + "</div>"

def steps(items):
    return '<div class="steps">' + "".join('<div class="step"><h3>%s</h3><p>%s</p></div>' % s for s in items) + "</div>"

def faq(items):
    return '<div class="faq">' + "".join("<details><summary>%s</summary><p>%s</p></details>" % q for q in items) + "</div>"

def section(inner, id_="", first=False, tono=""):
    return '<section class="block%s"%s><div class="wrap">%s</div></section>' % (
        (" " + tono) if tono else "", (' id="%s"' % id_) if id_ else "", inner)

# ---------------------------------------------------------------- precios
def precio_desde(pid):
    pr = P[pid].get("precio")
    return pr["mensual"] if pr else None

def precios_html(pid):
    p = P[pid]
    pr = p.get("precio")
    if not pr:
        return ""
    nom = p["nombre"]
    planes = []
    m, a = pr["mensual"], pr["anual"]
    if p["tipo"] == "revit":
        m6 = pr["m6"]
        planes.append(dict(n="Mensual", amt=soles(m), per="/ mes", ps=usd(m) + " al mes",
                           promo="Antes, prueba gratis 14 días", feat=False,
                           li=["Todas las funciones de " + nom, "1 PC", "Soporte por correo en 48 h", "Actualizaciones incluidas"],
                           msg="la licencia mensual"))
        planes.append(dict(n="6 meses", amt=soles(m6), per="por 6 meses", ps="Equivale a %s al mes" % soles(round(m6 / 6, 2)),
                           promo="Ahorras %d %% frente al mensual" % round(100 - m6 / (6 * m) * 100), feat=False,
                           li=["Todas las funciones de " + nom, "1 PC", "1 cambio de PC", "Soporte por WhatsApp"],
                           msg="la licencia de 6 meses"))
        planes.append(dict(n="Anual", amt=soles(a), per="/ año", ps="Equivale a %s al mes" % soles(round(a / 12, 2)),
                           promo="Ahorras %d %% frente al mensual" % round(100 - a / (12 * m) * 100), feat=True,
                           li=["Todas las funciones de " + nom, "1 PC · 1 cambio de PC al año", "Soporte por WhatsApp", "Actualizaciones incluidas"],
                           msg="la licencia anual"))
        intro = "Prueba gratis 14 días con todas las funciones. Luego eliges el periodo; todos los planes tienen el programa completo."
    else:
        planes.append(dict(n="Gratis", amt="S/ 0", per="para siempre", ps="Todas las funciones", promo="Las salidas llevan «VERSIÓN DE EVALUACIÓN»",
                           feat=False, li=["Cálculo completo en pantalla", "Ejemplos incluidos", "Sin fecha de vencimiento"], msg=None))
        planes.append(dict(n="Mensual", amt=soles(m), per="/ mes", ps=usd(m) + " al mes" + (
                               " · o %s por 6 meses" % soles(pr["m6"]) if pr.get("m6") else ""), promo="Precio de lanzamiento",
                           feat=False, li=["Salidas sin marca de agua", "1 PC", "Soporte por correo en 48 h", "Actualizaciones incluidas"],
                           msg="la licencia mensual"))
        planes.append(dict(n="Anual", amt=soles(a), per="/ año", ps="Equivale a %s al mes" % soles(round(a / 12, 2)),
                           promo="Ahorras %d %% frente al mensual" % round(100 - a / (12 * m) * 100), feat=True,
                           li=["Salidas sin marca de agua", "1 PC · 1 cambio de PC al año", "Soporte por WhatsApp", "Actualizaciones incluidas"],
                           msg="la licencia anual"))
        intro = "Descárgalo gratis y usa todas las funciones. Con la licencia, las memorias, los PDF y los Excel salen sin marca de agua."
    inst = pr.get("institucional")
    if inst:  # licencia para Entidades (decidido el 7-dic-2026): precio por año hasta N equipos; más equipos, a cotizar
        planes.append(dict(n="Entidad", amt=soles(inst["anual"]), per="/ año", ps="Hasta %d equipos" % inst["equipos"],
                           promo="¿Más de %d equipos? Cotiza por WhatsApp" % inst["equipos"], feat=False,
                           li=["Licencia a nombre de la Entidad", "Hasta %d equipos" % inst["equipos"], "Soporte por WhatsApp",
                               "Actualizaciones incluidas"],
                           msg="la licencia institucional (hasta %d equipos)" % inst["equipos"],
                           cotizar="Hola ALF_BIM, quiero cotizar la licencia institucional de %s para más de %d equipos." % (
                               nom, inst["equipos"])))
    h = ['<section class="block pricing" id="precios"><div class="wrap">',
         sec_head("Precios de lanzamiento", "Todas las funciones en todos los planes", intro + " Pagas con " + CFG["pagos"] + "."),
         '<div class="plans%s">' % (" plans-4" if len(planes) == 4 else "")]
    for pl in planes:
        h.append('<article class="plan%s">' % (" feat" if pl["feat"] else ""))
        if pl["feat"]:
            h.append('<span class="ribbon">Recomendado</span>')
        h.append('<span class="pn">%s</span>' % pl["n"])
        h.append('<div class="price"><span class="amt mono">%s</span><span class="per">%s</span></div>' % (pl["amt"], pl["per"]))
        h.append('<p class="ps">%s</p><p class="promo">%s</p>' % (pl["ps"], pl["promo"]))
        h.append("<ul>" + "".join("<li>%s</li>" % x for x in pl["li"]) + "</ul>")
        clave_plan = {"Mensual": "mensual", "6 meses": "m6", "Anual": "anual"}.get(pl["n"])
        if pl["msg"] and compra_en_linea(pid) and clave_plan:
            # Compra en línea (9-dic-2026): página ventas/comprar.html; hoy solo Yape/BCP directo (Mercado Pago se activa solo
            # cuando el servidor tiene su clave). WhatsApp queda como segunda opción.
            cls = "btn btn-primary" if pl["feat"] else "btn btn-ghost"
            h.append('<a class="%s" href="ventas/comprar.html?programa=%s&amp;plan=%s">Comprar</a>' % (cls, E(pid), clave_plan))
            h.append('<a class="fine" style="display:block;text-align:center;margin-top:.4rem" href="%s" target="_blank" rel="noopener">o por WhatsApp</a>' % (
                E(wa("Hola ALF_BIM, quiero %s de %s." % (pl["msg"], nom)))))
        elif pl["msg"]:
            cls = "btn btn-primary" if pl["feat"] else "btn btn-ghost"
            h.append('<a class="%s" href="%s" target="_blank" rel="noopener">Comprar por WhatsApp%s</a>' % (
                cls, E(wa("Hola ALF_BIM, quiero %s de %s." % (pl["msg"], nom))), ARROW_OUT if pl["feat"] else ""))
            if pl.get("cotizar"):
                h.append('<a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">Cotizar</a>' % E(wa(pl["cotizar"])))
        else:
            h.append('<a class="btn btn-ghost" href="#descargar">Descargar gratis</a>')
        h.append("</article>")
    h.append("</div>")
    h.append(packs_html(pid))
    h.append('<p class="fine">Precios de lanzamiento en soles; se mantienen mientras renueves sin interrupción. Los montos en dólares son referenciales '
             '(S/ %.2f por dólar). La licencia es por computadora: para activarla nos envías el ID de equipo que muestra el programa y te mandamos '
             'la clave apenas se acredite el pago. Revisa la <a href="reembolsos.html">política de reembolso</a> y los '
             '<a href="terminos.html">términos y condiciones</a>.</p>' % CFG["tipo_cambio"])
    h.append("</div></section>")
    return "".join(h)

def compra_en_linea(pid):
    """True si la página de compra está encendida (ventas_en_linea.compra) y el programa se vende en línea."""
    vl = CFG.get("ventas_en_linea") or {}
    return bool(vl.get("compra")) and pid in (vl.get("programas") or [])

def packs_html(pid=None):
    items = []
    for k, pk in CFG["packs"].items():
        inc = pk["incluye"]
        if pid and inc != ["*"] and pid not in inc:
            continue
        if inc == ["*"]:
            ids = [i for i, x in P.items() if x.get("precio")]
        else:
            ids = inc
        separado = sum(P[i]["precio"].get("anual") or P[i]["precio"]["mensual"] * 12 for i in ids if P[i].get("precio"))
        nombres = " · ".join(P[i]["nombre"] for i in ids if P[i].get("precio"))
        items.append(
            '<div class="pack"><div><span class="code">%s</span><h3>%s</h3><div class="pack-price"><b>%s</b><small>/ año</small></div>'
            '<p>%s</p><p class="pack-inc">%s</p></div>'
            '<div class="pack-side"><span class="pack-save">Por separado: %s al año</span>'
            '<a class="btn btn-primary" href="%s" target="_blank" rel="noopener">Quiero el %s%s</a></div></div>' % (
                "PACK", E(pk["nombre"]), soles(pk["anual"]), E(pk["nota"]), E(nombres), soles(separado),
                E(wa("Hola ALF_BIM, quiero el %s (%s al año)." % (pk["nombre"], soles(pk["anual"])))), E(pk["nombre"]), ARROW_OUT))
    if not items:
        return ""
    return '<div class="packs">' + "".join(items) + "</div>"

# ---------------------------------------------------------------- descarga
def descarga_html(pid, titulo, texto, extra_btns=""):
    p = P[pid]
    ins = p["instalador"]
    gratis = p["estado"] == "gratis"
    sha = ('<p class="sha">Versión <span class="ver">%s</span> · <span class="tam">%s</span>%s</p>' % (
        ins["version"], mb(ins["bytes"]), (' · SHA-256 <code id="sha">%s</code>' % ins["sha"]) if ins.get("sha") else ""))
    btns = ['<a class="btn" id="dlBtn" href="%s" download>%s%s</a>' % (
        url_descarga(pid), "Descargar instalador" if ins["archivo"].endswith(".exe") else "Descargar Excel", ARROW_DOWN)]
    if p.get("manual"):
        btns.append('<a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">Manual en PDF</a>' % p["manual"])
    btns.append(extra_btns)
    if not gratis:
        btns.append('<a class="btn btn-ghost" href="#precios">Ver precios</a>')
    else:
        btns.append('<a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">Consultas por WhatsApp</a>' % E(
            wa("Hola ALF_BIM, tengo una consulta sobre %s." % p["nombre"])))
    nota = ""
    if p["tipo"] == "revit":
        nota = ('<p class="dl-note">Al abrir Revit puede aparecer el aviso «Complemento sin firma»: es normal, elige «Cargar siempre». '
                '<a href="instalacion.html#revit">Guía de instalación</a>.</p>')
    return ('<section class="block" id="descargar"><div class="wrap"><div class="endcta"><div>'
            '<h2>%s</h2><p>%s</p>%s%s</div><div class="endcta-side">%s</div></div></div></section>') % (
        titulo, texto, sha, nota, "".join(b for b in btns if b))

# ---------------------------------------------------------------- base de página
BASE = (SRC / "base_producto.html").read_text(encoding="utf-8")
EXTRA_CSS = (SRC / "extra.css").read_text(encoding="utf-8")

def _between(s, a, b, start=0):
    i = s.index(a, start)
    j = s.index(b, i + len(a))
    return s[i:j + len(b)]

FAVICON = re.search(r'<link rel="icon"[^>]+>', BASE).group(0)
STYLES = BASE[BASE.index("<style>"):BASE.rindex("</style>") + len("</style>")]
FOOT_BRAND = re.search(r'<div class="cell"><a class="brand".*?</div>', BASE, re.S).group(0)
FOOT_LEGAL = re.search(r'<nav class="legal".*?</nav>', BASE, re.S).group(0)
FOOT_SOCIAL = re.search(r'<div class="social" data-social>.*?</div>', BASE, re.S).group(0)

def social_html():
    """Íconos de redes ya resueltos con config.json (los vacíos se quitan)."""
    s = FOOT_SOCIAL
    for net, url in CFG["redes"].items():
        pat = r'<a data-net="%s"([^>]*)>(.*?)</a>' % net
        if url:
            s = re.sub(pat, lambda m: '<a data-net="%s" href="%s"%s>%s</a>' % (net, E(url), m.group(1), m.group(2)), s, flags=re.S)
        else:
            s = re.sub(pat, "", s, flags=re.S)
    return s

SCRIPT = """<script>
const mb=document.getElementById('menuBtn'),ln=document.getElementById('links');
mb.addEventListener('click',()=>{const o=ln.classList.toggle('open');mb.setAttribute('aria-expanded',o)});
ln.addEventListener('click',e=>{if(e.target.closest('a')){ln.classList.remove('open');mb.setAttribute('aria-expanded',false)}});
(function(){var top=document.querySelector('header.top');var f=function(){top&&top.classList.toggle('scrolled',window.scrollY>40)};window.addEventListener('scroll',f,{passive:true});f();})();
</script>"""

def _chrome():
    spec = importlib.util.spec_from_file_location("chrome", SRC / "chrome.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

CHROME = _chrome()

def shell(pg, main_html):
    """Página completa con el diseño común (barra global, pie y assets/alf.css)."""
    pid = pg["id"]
    url = "https://www.alfbim.com/" + pid
    sub = ""
    if pg.get("nav"):
        p = pg.get("prod") or P[pid]
        icon = ('<img src="img/iconos/%s.png" alt="" width="30" height="30">' % pid) if (RAIZ / "img" / "iconos" / (pid + ".png")).exists() else ""
        pend = pg.get("pend", "")
        if not pend and (p.get("precio") or {}).get("mensual"):
            pend = ('<span class="pprice">Desde <b>%s</b> al mes</span><a class="btn btn-ghost" href="#precios">Ver precios</a>'
                    % soles(p["precio"]["mensual"]))
        sub = ('<div class="pbar%s" id="pbar"><div class="wrap"><a class="pname" href="#inicio">%s%s</a><nav aria-label="Secciones de %s">%s</nav>'
               '<div class="pend">%s<a class="btn btn-primary" href="#descargar">Descargar</a></div></div></div>\n') % (
            (" " + pg["pbar_cls"]) if pg.get("pbar_cls") else "", icon, E(p["nombre"]), E(p["nombre"]),
            "".join('<a href="%s">%s</a>' % n for n in pg["nav"]), pend)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="{E(pg['desc'])}">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ALF_BIM">
<meta property="og:title" content="{E(pg['og_title'])}">
<meta property="og:description" content="{E(pg['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://www.alfbim.com/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
{FAVICON}
<title>{E(pg['title'])}</title>
{CHROME.HEAD}
{pg.get('jsonld','')}
</head>
<body>
<a class="skip" href="#inicio">Saltar al contenido</a>
{CHROME.header(CFG, pg.get('activo', ''))}
{sub}<main id="inicio">
{main_html}
</main>
{CHROME.footer(CFG, social_html())}
</body>
</html>
"""

def icono_html(pid, size=36):
    f = RAIZ / "img" / "iconos" / (pid + ".png")
    return ('<img src="img/iconos/%s.png" alt="" width="%d" height="%d">' % (pid, size, size)) if f.exists() else ""

def linea_precio(pid):
    """«Desde S/ 25 al mes.» + prueba o versión gratuita, para la portada de cada producto."""
    p = P[pid]
    if not p.get("precio"):
        return "Gratis, sin licencia."
    m = soles(p["precio"]["mensual"])
    if p["tipo"] == "revit":
        return "Desde <b>%s</b> al mes. Prueba gratis 14 días." % m
    return "Desde <b>%s</b> al mes. Versión gratuita con marca de agua." % m

def hero(pg):
    h = pg["hero"]
    meta = "".join("<span>%s</span>" % m for m in h["meta"])
    img = h["img"]
    legend = ""
    if img.get("legend"):
        legend = '<div class="legend">' + "".join(
            '<span><i class="sw %s"></i>%s</span>' % (("sw-l", "sw-s")[i % 2], t) for i, t in enumerate(img["legend"])) + "</div>"
    pid = pg["id"]
    p = P[pid]
    cta1 = h.get("cta1") or ("Descargar y probar 14 días" if p["tipo"] == "revit" and p["estado"] == "disponible" else "Descargar gratis")
    titulo = h["h1"] + ((" " + h["h1em"]) if h.get("h1em") else "")
    media = img['panel'] if img.get('panel') else '<img class="shot-hero" src="%s" width="%s" height="%s" alt="%s" fetchpriority="high">' % (
        img['src'], img['w'], img['h'], E(img['alt']))
    return f"""  <section class="hero">
    <div class="wrap hero-grid">
      <div>
        <p class="crumb"><a href="index.html">Inicio</a><span aria-hidden="true">/</span><a href="index.html#productos">Productos</a><span aria-hidden="true">/</span><b>{E(p['nombre'])}</b></p>
        <p class="badge">{icono_html(pid)}{h['crumb']}</p>
        <h1>{titulo}</h1>
        <p class="lede">{h['lede']}</p>
        <p class="price-line">{linea_precio(pid)}</p>
        <div class="cta">
          <a class="btn btn-primary" href="#descargar">{cta1}</a>
          <a class="btn btn-ghost" href="{h['cta2'][0]}">{h['cta2'][1]}</a>
        </div>
        <p class="trial">{h['trial']}</p>
        <div class="hero-meta">{meta}</div>
      </div>
      <figure class="sheet">
        <div class="sheet-head"><span><b>{E(p['nombre'])}</b></span><span>{img['cap']}</span></div>
        {media}
        {legend}
      </figure>
    </div>
  </section>
"""

def tiles(items):
    return ('  <div class="tiles"><div class="wrap">' + "".join(
        '<a class="tile" href="%s">%s<span><b>%s</b><small>%s</small></span></a>' % (href, svg(ic), b, s)
        for href, ic, b, s in items) + "</div></div>\n")

def construir_pagina(pg):
    pid = pg["id"]
    if P[pid].get("galeria") and pg.get("nav") and ("#proyecto-real", "Proyecto real") not in pg["nav"]:
        i = next((k for k, n in enumerate(pg["nav"]) if n[0] == "#precios"), len(pg["nav"]))
        pg["nav"] = pg["nav"][:i] + [("#proyecto-real", "Proyecto real")] + pg["nav"][i:]
    partes = [hero(pg), tiles(pg["tiles"])]
    partes += pg["secciones"]
    gal = P[pid].get("galeria")
    if gal:
        partes.append(section(sec_head("En un proyecto real", "Probado en un proyecto completo", gal["lede"])
                              + shots([tuple(x) for x in gal["items"]]), "proyecto-real"))
    if P[pid].get("precio"):
        partes.append(precios_html(pid))
    partes.append(section(sec_head("Preguntas frecuentes", "Antes de instalar") + faq(pg["faq"]), "preguntas"))
    partes.append(descarga_html(pid, pg["dl_titulo"], pg["dl_texto"], pg.get("dl_extra", "")))
    return shell(pg, "\n".join(partes))

# ---------------------------------------------------------------- páginas hechas a mano
MARK_A, MARK_B = "<!--ALF:precios-->", "<!--/ALF:precios-->"

def actualizar_existente(fname, pid):
    f = RAIZ / fname
    s = f.read_text(encoding="utf-8")
    p = P[pid]
    # 1) bloque de precios (no en AceroALF, que tiene su propia tabla)
    if pid != "aceroalf":
        bloque = MARK_A + precios_html(pid) + MARK_B
        if MARK_A in s:
            s = re.sub(re.escape(MARK_A) + ".*?" + re.escape(MARK_B), lambda m: bloque, s, flags=re.S)
        else:
            i = s.index('<section class="block" id="preguntas"')
            s = s[:i] + bloque + "\n\n  " + s[i:]
            s = s.replace('<a href="#preguntas">Preguntas</a>', '<a href="#precios">Precios</a>\n      <a href="#preguntas">Preguntas</a>', 1)
        if "<!--ALF:head-->" in s:
            s = re.sub(r"<style>/\*ALF:extra\*/.*?</style>\s*", "", s, flags=re.S)
        elif "<style>/*ALF:extra*/" not in s:
            s = s.replace("</head>", "<style>/*ALF:extra*/\n" + EXTRA_CSS + "\n</style>\n</head>", 1)
        else:
            s = re.sub(r"<style>/\*ALF:extra\*/.*?</style>", lambda m: "<style>/*ALF:extra*/\n" + EXTRA_CSS + "\n</style>", s, flags=re.S)
    # 2) enlace de descarga, versión, tamaño y huella
    ins = p["instalador"]
    s = re.sub(r'(<a class="btn[^"]*" id="dlBtn" href=")[^"]*(")', lambda m: m.group(1) + url_descarga(pid) + m.group(2), s)
    s = re.sub(r'href="descargas/' + re.escape(ins["archivo"]) + '"', 'href="%s"' % url_descarga(pid), s)
    s = re.sub(r'(<code id="sha">)[^<]*(</code>)', lambda m: m.group(1) + ins["sha"] + m.group(2), s)
    s = re.sub(r'(<span class="tam">)[^<]*(</span>)', lambda m: m.group(1) + mb(ins["bytes"]) + m.group(2), s)
    s = re.sub(r'(<dd class="hash">)[^<]*(</dd>)', lambda m: m.group(1) + ins["sha"].lower() + m.group(2), s)
    # cualquier enlace a una versión anterior del instalador, nombre, tamaño y versión visibles
    nombre = re.escape(ins["archivo"].split("_")[0])
    s = re.sub(r'https://github\.com/[^"]*/releases/download/descargas/' + nombre + r'_[^"]*?\.exe', url_descarga(pid), s)
    s = re.sub(r'(<dt>Archivo</dt><dd>)[^<]*(</dd>)', lambda m: m.group(1) + ins["archivo"] + m.group(2), s)
    s = re.sub(r'(<dt>Tamaño</dt><dd>)[^<]*(</dd>)', lambda m: m.group(1) + mb(ins["bytes"]) + m.group(2), s)
    s = re.sub(r'Descargar instalador \([0-9.]+ [KM]B\)', "Descargar instalador (%s)" % mb(ins["bytes"]), s)
    s = re.sub(r'(<span class="tag tag-live"[^>]*>Versión )[0-9.]+(</span>)', lambda m: m.group(1) + ins["version"] + m.group(2), s)
    s = re.sub(r'(<span class="ver">)[^<]*(</span>)', lambda m: m.group(1) + ins["version"] + m.group(2), s)
    # plantilla de Revit (AceroALF): ZIP de descargas/ según config.json → plantillas_revit
    tpl = next((t for t in CFG.get("plantillas_revit", {}).get("lista", []) if t["id"] == "estructuras"), None)
    if tpl and 'id="tplBtn"' in s:
        s = re.sub(r'(<a class="btn btn-primary" id="tplBtn" href=")[^"]*("[^>]*>)', lambda m: m.group(1) + "descargas/" + tpl["archivo"] + '" download>', s)
        s = re.sub(r'(<div class="tpl-file"><span>ZIP · )[^<]*(</span>)', lambda m: m.group(1) + mb(tpl["bytes"]) + m.group(2), s)
        s = re.sub(r'const PLANTILLA_URL = "[^"]*";[^\n]*', lambda m: 'const PLANTILLA_URL = ""; // la plantilla está en descargas/ (config.json → plantillas_revit)', s)
        if "instalaciones sanitarias y eléctricas</a>" not in s:
            s = s.replace('<span>Archivo .rte</span></div>', '<span>Archivo .rte</span></div>\n          <p class="trial">También hay plantillas de <a href="index.html#plantilla">instalaciones sanitarias y eléctricas</a>.</p>', 1)
    # 3) el instalador ya no se toma de INSTALADOR_URL (lo resuelve config.json)
    s = re.sub(r'const INSTALADOR_URL = "";.*', 'const INSTALADOR_URL = ""; // el enlace lo pone _src/build.py desde _src/config.json', s)
    # 4) manual vigente (config.json)
    if p.get("manual"):
        base = re.escape(p["manual"].rsplit("_", 1)[0])
        s = re.sub(base + r'_[0-9.]+\.pdf', p["manual"], s)
    f.write_text(s, encoding="utf-8")

# ---------------------------------------------------------------- portada
def construir_index():
    spec = importlib.util.spec_from_file_location("idx", SRC / "index_contenido.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.construir(globals())


# ---------------------------------------------------------------- página «Próximamente»
def pagina_proximamente(pid):
    """Página corta para un programa en pausa: qué hará y botón para avisar por WhatsApp. Sin descarga ni precios."""
    p = P[pid]
    nom = p["nombre"] + (" " + p["marca"] if p.get("marca") else "")
    plat = {"revit": "Revit 2023–2027", "escritorio": "Windows 10 / 11", "excel": "Excel"}[p["tipo"]]
    chips = p.get("chips") or []
    panel = '<ul class="hpanel hp-check">' + "".join(
        '<li><b>%s</b></li>' % E(c) for c in chips) + "</ul>"
    aviso = wa("Hola ALF_BIM, avísame cuando salga %s." % nom)
    main = f"""  <section class="hero">
    <div class="wrap hero-grid">
      <div>
        <p class="crumb"><a href="index.html">Inicio</a><span aria-hidden="true">/</span><a href="index.html#productos">Productos</a><span aria-hidden="true">/</span><b>{E(nom)}</b></p>
        <p class="badge">{('<img src="img/iconos/%s.png" alt="" width="36" height="36">' % pid) if (RAIZ / "img" / "iconos" / (pid + ".png")).exists() else ''}Próximamente</p>
        <h1 class="h-prod">{E(nom)}</h1>
        <p class="lede">{E(p['resumen'])}</p>
        <p class="lede">Lo estamos validando con un proyecto real antes de publicarlo. Escríbenos por WhatsApp y te avisamos el día que salga.</p>
        <div class="cta">
          <a class="btn btn-primary" href="{E(aviso)}" target="_blank" rel="noopener">Avísame cuando salga{ARROW_OUT}</a>
          <a class="btn btn-ghost" href="aceroalf.html">Conocer AceroALF</a>
        </div>
        <div class="hero-meta"><span>{plat}</span><span>Normativa peruana</span></div>
      </div>
      <figure class="sheet">
        <div class="sheet-head"><span><b>Lo que hará</b></span><span>{plat}</span></div>
        {panel}
      </figure>
    </div>
  </section>
"""
    pg = {"id": pid, "title": nom + " · Próximamente | ALF_BIM",
          "desc": p["resumen"] + " Próximamente en ALF_BIM.",
          "og_title": nom + " · Próximamente", "nav": [],
          "plataforma": plat,
          "tm": "Autodesk y Revit son marcas registradas de Autodesk, Inc. Excel es marca de Microsoft. Los programas ALF son desarrollos independientes de ALF_BIM."}
    return shell(pg, main)

def actualizar_instalacion():
    f = RAIZ / "instalacion.html"
    s = f.read_text(encoding="utf-8")
    filas = []
    for pid, p in P.items():
        ins = p.get("instalador") or {}
        if not ins.get("archivo", "").endswith(".exe"):
            continue
        tipo = {"revit": "Revit", "escritorio": "Windows"}.get(p["tipo"], "")
        filas.append('<tr><td><a href="%s.html">%s</a></td><td>%s</td><td><a href="%s" download>%s</a></td><td>%s</td><td>%s</td><td class="mono hash">%s</td></tr>' % (
            pid, E(p["nombre"]), tipo, url_descarga(pid), E(ins["archivo"]), ins["version"], mb(ins["bytes"]), ins["sha"]))
    tabla = ('<!--ALF:instaladores--><div class="tw"><table class="tinst"><tr><th>Programa</th><th>Para</th><th>Archivo</th><th>Versión</th>'
             '<th>Tamaño</th><th>SHA-256</th></tr>%s</table></div><!--/ALF:instaladores-->') % "".join(filas)
    s = re.sub(r"<!--ALF:instaladores-->.*?<!--/ALF:instaladores-->", lambda m: tabla, s, flags=re.S)
    f.write_text(s, encoding="utf-8")

def actualizar_terminos():
    f = RAIZ / "terminos.html"
    s = f.read_text(encoding="utf-8")
    rv = ", ".join(p["nombre"] for p in P.values() if p["tipo"] == "revit" and p.get("precio"))
    es = ", ".join(p["nombre"] for p in P.values() if p["tipo"] == "escritorio" and p.get("precio"))
    s = re.sub(r"(<strong>Complementos para Revit</strong> \()[^)]*(\))", lambda m: m.group(1) + rv + m.group(2), s, count=1)
    s = re.sub(r"(<strong>Programas de escritorio</strong> \()[^)]*(\))", lambda m: m.group(1) + es + m.group(2), s, count=1)
    f.write_text(s, encoding="utf-8")

def escribir_sitemap():
    """sitemap.xml y robots.txt para Google (URLs sin .html, como los canonical)."""
    import subprocess, datetime
    base = "https://www.alfbim.com/"
    paginas = [("", "1.0")] + [(pid, "0.9") for pid in P if (RAIZ / (pid + ".html")).exists()] + \
              [(pid, "0.8") for pid in OTROS if (RAIZ / (pid + ".html")).exists()] + \
              [(n, "0.4") for n in ["instalacion", "terminos", "privacidad", "reembolsos", "reclamaciones"]]
    hoy = datetime.date.today().isoformat()
    filas = []
    for slug, prio in paginas:
        f = RAIZ / ((slug or "index") + ".html")
        try:
            fecha = subprocess.run(["git", "log", "-1", "--format=%cs", "--", f.name], cwd=RAIZ, capture_output=True, text=True).stdout.strip() or hoy
        except Exception:
            fecha = hoy
        filas.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>" % (base, slug, fecha, prio))
    (RAIZ / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "\n".join(filas) + "\n</urlset>\n", encoding="utf-8")
    (RAIZ / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /reclamo-enviado\nDisallow: /ventas/\n\nSitemap: %ssitemap.xml\n" % base, encoding="utf-8")

HECHAS_A_MANO = ["aceroalf", "presupuestoalf", "cronogramaalf", "informemensualalf", "saneamientoruralalf"]
PAUSADAS = SRC / "pausadas"

# ---------------------------------------------------------------- principal
def aplicar_chat():
    """Chat de ventas (30_VENTAS_AUTOMATICAS/09_WEB): se pone antes de </body> solo con ventas_en_linea.chat = true;
    con false (lo normal hasta publicar el servidor de ventas) se quita de todas las páginas."""
    vl = CFG.get("ventas_en_linea") or {}
    tag = ('<!--ALF:chat--><script src="assets/chat-widget.js" data-api="%s" data-turnstile="%s" defer></script><!--/ALF:chat-->'
           % (vl.get("api", ""), vl.get("turnstile", "")))
    for f in RAIZ.glob("*.html"):
        s = f.read_text(encoding="utf-8")
        n = re.sub(r"<!--ALF:chat-->.*?<!--/ALF:chat-->\n?", "", s, flags=re.S)
        if vl.get("chat") and "</body>" in n:
            n = n.replace("</body>", tag + "\n</body>", 1)
        if n != s:
            f.write_text(n, encoding="utf-8")

def main():
    hechas, pausa = [], []
    for f in sorted((SRC / "paginas").glob("*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        pg = mod.pagina(globals())
        if P[pg["id"]]["estado"] == "proximamente":
            (RAIZ / (pg["id"] + ".html")).write_text(pagina_proximamente(pg["id"]), encoding="utf-8")
            pausa.append(pg["id"])
        else:
            (RAIZ / (pg["id"] + ".html")).write_text(construir_pagina(pg), encoding="utf-8")
            hechas.append(pg["id"])
    PAUSADAS.mkdir(exist_ok=True)
    for pid in HECHAS_A_MANO:
        raiz, guardada = RAIZ / (pid + ".html"), PAUSADAS / (pid + ".html")
        if P[pid]["estado"] == "proximamente":
            if not guardada.exists():
                guardada.write_text(raiz.read_text(encoding="utf-8"), encoding="utf-8")
            raiz.write_text(pagina_proximamente(pid), encoding="utf-8")
            pausa.append(pid)
        else:
            if guardada.exists():
                raiz.write_text(guardada.read_text(encoding="utf-8"), encoding="utf-8")
                guardada.unlink()
            actualizar_existente(pid + ".html", pid)
            hechas.append(pid)
    # programas fuera de la línea de ingeniería (AulaCNEB): página propia en _src/<id>.py
    for pid in OTROS:
        f = SRC / (pid + ".py")
        if f.exists():
            spec = importlib.util.spec_from_file_location(pid, f)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            pg = mod.pagina(globals())
            (RAIZ / (pid + ".html")).write_text(shell(pg, pg["main"]), encoding="utf-8")
            hechas.append(pid)
    actualizar_instalacion()
    actualizar_terminos()
    if (SRC / "index_contenido.py").exists():
        (RAIZ / "index.html").write_text(construir_index(), encoding="utf-8")
    activos = {"aceroalf.html": "aceroalf"}
    for f in RAIZ.glob("*.html"):
        s = f.read_text(encoding="utf-8")
        if "<!--ALF:gh-->" in s:
            f.write_text(CHROME.aplicar(s, CFG, social_html(), activos.get(f.name, "")), encoding="utf-8")
    aplicar_chat()
    escribir_sitemap()
    print("Completas:", ", ".join(hechas) or "-")
    print("Próximamente:", ", ".join(pausa) or "-")

if __name__ == "__main__":
    main()

// Página de compra de ALF_BIM: lee el catálogo del servidor de ventas, valida el ID de equipo y envía a Mercado Pago
// o sube el comprobante de Yape/BCP. Sin claves ni secretos: todo lo sensible está en el servidor.
(function () {
  "use strict";
  var API = "https://alfbim-ventas.alfbim1999.workers.dev";
  var q = new URLSearchParams(location.search);
  var $ = function (id) { return document.getElementById(id); };
  var catalogo = null, medio = "mercadopago";

  function mostrarError(t) { var e = $("error-general"); e.textContent = t; e.hidden = !t; if (t) e.scrollIntoView({ behavior: "smooth", block: "center" }); }

  function normalizarId(t) {
    var s = String(t || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
    return (s.match(/.{1,4}/g) || []).join("-");
  }
  function revisarId(t) {
    var s = String(t || "").toUpperCase().replace(/[\s-]/g, "");
    if (!s) return "";
    var malos = s.replace(/[A-Z2-7]/g, "");
    if (malos) {
      var pista = { "0": "«0» (cero) quizá es la letra O", "1": "«1» quizá es la letra I", "8": "«8» quizá es la letra B", "9": "«9» no existe en el ID" };
      return "El ID solo usa letras A–Z y números 2–7. " + malos.split("").filter(function (c, i, a) { return a.indexOf(c) === i; }).map(function (c) { return pista[c] || "«" + c + "» no va"; }).join("; ") + ".";
    }
    if (s.length !== 16) return "El ID tiene 16 caracteres; este tiene " + s.length + ".";
    return "";
  }

  function programa() { return catalogo.programas.filter(function (p) { return p.slug === $("programa").value; })[0]; }
  function planElegido() { var r = document.querySelector("input[name=plan]:checked"); return r ? r.value : ""; }

  function pintarPrograma() {
    var p = programa();
    $("corto").textContent = p.corto + (p.familia === "ALF1" ? " (complemento de Revit)" : " (programa de escritorio)");
    $("donde-id").textContent = p.donde_id;
    var cont = $("planes");
    while (cont.children.length > 1) cont.removeChild(cont.lastChild);
    var pedido = q.get("plan");
    Object.keys(p.precios).forEach(function (k, i) {
      var l = document.createElement("label"); l.className = "plan";
      var r = document.createElement("input"); r.type = "radio"; r.name = "plan"; r.value = k;
      r.checked = pedido ? pedido === k : i === Object.keys(p.precios).length - 1;
      r.addEventListener("change", pintarPrecio);
      var b = document.createElement("b"); b.textContent = "S/ " + p.precios[k];
      l.appendChild(r); l.appendChild(document.createTextNode(catalogo.planes[k].nombre)); l.appendChild(b);
      cont.appendChild(l);
    });
    var inst = $("institucional");
    if (p.institucional) {
      inst.textContent = "Para Entidades: licencia institucional de S/ " + p.institucional.anual + " al año, hasta " +
        p.institucional.equipos + " equipos (más equipos: cotizar). Se compra por WhatsApp. ";
      var a = document.createElement("a"); a.textContent = "Cotizar por WhatsApp"; a.rel = "noopener";
      a.href = "https://wa.me/" + String(catalogo.whatsapp || "").replace(/\D/g, "") + "?text=" +
        encodeURIComponent("Hola, quiero cotizar la licencia institucional (Entidad) de " + p.producto + ".");
      inst.appendChild(a); inst.hidden = false;
    } else { inst.textContent = ""; inst.hidden = true; }
    pintarPrecio();
  }
  function pintarPrecio() {
    var p = programa(), k = planElegido();
    $("precio").textContent = k ? "Total: S/ " + p.precios[k] + " · " + catalogo.planes[k].nombre + (String(p.precio_estado).indexOf("CONFIRMAR") >= 0 ? " (precio de lanzamiento)" : "") : "";
    if ($("cupon").value.trim()) $("precio").textContent += " · el cupón se aplica al pagar";
  }

  function datos() {
    return {
      programa: $("programa").value, plan: planElegido(), nombre: $("nombre").value.trim(), correo: $("correo").value.trim(),
      equipo: normalizarId($("equipo").value), equipo2: normalizarId($("equipo2").value), cupon: $("cupon").value.trim(),
      acepto: $("acepto").checked,
      novedades: $("novedades").checked
    };
  }
  function validar(d) {
    var e = revisarId(d.equipo) || (d.equipo ? "" : "Pega el ID de equipo.");
    if (!e && d.equipo !== d.equipo2) e = "Los dos ID no coinciden.";
    $("error-equipo").textContent = e;
    if (e) return e;
    if (!d.plan) return "Elige un plan.";
    if (d.nombre.length < 3) return "Escribe tu nombre completo.";
    if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(d.correo)) return "Revisa el correo.";
    if (!d.acepto) return "Marca la autorización de uso de datos para poder emitir tu licencia.";
    return "";
  }

  async function enviar(ev) {
    ev.preventDefault();
    mostrarError("");
    var d = datos(), e = validar(d);
    if (e) return mostrarError(e);
    var boton = medio === "mercadopago" ? $("pagar-mp") : $("enviar-directo");
    boton.disabled = true;
    try {
      var r;
      if (medio === "mercadopago") {
        r = await fetch(API + "/api/checkout", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(d) });
        var j = await r.json();
        if (!r.ok || !j.url) throw new Error(j.error || "No se pudo abrir Mercado Pago.");
        location.href = j.url;
        return;
      }
      var f = $("comprobante").files[0];
      if (!f) throw new Error("Adjunta la captura o el PDF del comprobante.");
      if (f.size > 5 * 1024 * 1024) throw new Error("El comprobante pesa más de 5 MB.");
      var fd = new FormData();
      Object.keys(d).forEach(function (k) { fd.append(k, typeof d[k] === "boolean" ? (d[k] ? "si" : "") : d[k]); });
      fd.append("medio", $("medio").value); fd.append("operacion", $("operacion").value.trim()); fd.append("comprobante", f);
      r = await fetch(API + "/api/yape", { method: "POST", body: fd });
      var y = await r.json();
      if (!r.ok || !y.ok) throw new Error(y.error || "No se pudo enviar el comprobante.");
      location.href = "gracias.html?pedido=" + encodeURIComponent(y.pedido) + "&t=" + encodeURIComponent(y.token);
    } catch (err) {
      mostrarError(err.message || "Algo falló. Intenta otra vez o escríbenos por WhatsApp.");
      boton.disabled = false;
    }
  }

  function elegirMedio(m) {
    medio = m === "directo" ? "directo" : "mercadopago";
    document.querySelectorAll(".pestanas button").forEach(function (b) { b.setAttribute("aria-selected", String(b.dataset.medio === m)); });
    $("panel-mp").hidden = medio !== "mercadopago";
    $("panel-directo").hidden = medio === "mercadopago";
  }

  async function iniciar() {
    try {
      catalogo = await (await fetch(API + "/api/catalogo")).json();
    } catch (e) {
      return mostrarError("No pudimos cargar los precios. Revisa tu conexión o escríbenos por WhatsApp.");
    }
    var sel = $("programa");
    catalogo.programas.filter(function (p) { return p.venta_en_linea; }).forEach(function (p) {
      var o = document.createElement("option"); o.value = p.slug; o.textContent = p.producto; sel.appendChild(o);
    });
    if (q.get("programa")) sel.value = q.get("programa");
    if (!sel.value) sel.selectedIndex = 0;
    sel.addEventListener("change", pintarPrograma);
    pintarPrograma();
    var lp = Object.keys(catalogo.packs || {}).map(function (k) { var x = catalogo.packs[k]; return x.nombre + " S/ " + x.anual + " al año"; });
    if (lp.length) $("packs").textContent = "Packs: " + lp.join(" · ") + ".";
    if (q.get("equipo")) { $("equipo").value = normalizarId(q.get("equipo")); $("equipo2").value = $("equipo").value; }
    if (q.get("cupon")) $("cupon").value = q.get("cupon");
    if (q.get("renovar")) $("aviso-renovar").hidden = false;
    if (q.get("error") === "pago") mostrarError("El pago no se completó. Puedes intentarlo otra vez o pagar con Yape/BCP directo.");
    if (catalogo.mercadopago === false) {   // Mercado Pago aún no activo: solo Yape/BCP directo
      var bmp = document.querySelector('.pestanas button[data-medio="mercadopago"]');
      if (bmp) bmp.hidden = true;
      elegirMedio("directo");
    }
    var pd = catalogo.pago_directo, dp = $("datos-pago");
    [["Yape", pd.yape_numero + (pd.yape_titular ? " (" + pd.yape_titular + ")" : "")],
     ["BCP cuenta", pd.bcp_cuenta], ["BCP CCI", pd.bcp_cci], ["Titular", pd.bcp_titular]].forEach(function (x) {
      if (!x[1]) return;
      var b = document.createElement("b"); b.textContent = x[0] + ": ";
      dp.appendChild(b); dp.appendChild(document.createTextNode(x[1])); dp.appendChild(document.createElement("br"));
    });
    if (catalogo.whatsapp) $("enlace-wa").href = "https://wa.me/" + catalogo.whatsapp.replace(/\D/g, "") + "?text=" + encodeURIComponent("Hola, tengo una consulta sobre la compra de una licencia.");
    ["equipo", "equipo2"].forEach(function (id) {
      $(id).addEventListener("blur", function () { this.value = normalizarId(this.value); $("error-equipo").textContent = revisarId(this.value); });
    });
    $("cupon").addEventListener("input", pintarPrecio);
    document.querySelectorAll(".pestanas button").forEach(function (b) { b.addEventListener("click", function () { elegirMedio(b.dataset.medio); }); });
    $("form-compra").addEventListener("submit", enviar);
  }
  iniciar();
})();

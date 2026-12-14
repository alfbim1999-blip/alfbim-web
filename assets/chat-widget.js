// Asistente de ALF_BIM para www.alfbim.com. Se agrega con UNA línea antes de </body>:
//   <script src="/assets/chat-widget.js" data-api="https://alfbim-ventas.alfbim1999.workers.dev" data-turnstile="0x4AAAAAAGlXaCzljd5QDA61" defer></script>
// Anti-robots: data-turnstile="0x4AAAAAAGlXaCzljd5QDA61" (Turnstile «ALF_BIM ventas»)
// No lleva claves: la pregunta va al servidor de ventas, que es el único que habla con la IA.
(function () {
  "use strict";
  var yo = document.currentScript;
  var API = (yo && yo.dataset.api) || "https://alfbim-ventas.alfbim1999.workers.dev";
  var SITEKEY = yo && yo.dataset.turnstile;
  var historial = [];
  try { historial = JSON.parse(sessionStorage.getItem("alf_chat") || "[]"); } catch (e) { historial = []; }

  var css = document.createElement("style");
  css.textContent =
    ".alfc-b{position:fixed;right:18px;bottom:18px;z-index:9999;background:#000;color:#fff;border:0;border-radius:24px;padding:12px 18px;font:17px 'Times New Roman',Times,serif;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.25)}" +
    ".alfc-p{position:fixed;right:18px;bottom:76px;z-index:9999;width:min(370px,calc(100vw - 24px));height:min(520px,calc(100vh - 110px));background:#fff;border:1px solid #D9D9D0;display:flex;flex-direction:column;font:16px/1.45 'Times New Roman',Times,serif;color:#000;box-shadow:0 8px 30px rgba(0,0,0,.2)}" +
    ".alfc-p[hidden]{display:none}.alfc-h{background:#000;color:#fff;padding:10px 14px;display:flex;justify-content:space-between;align-items:center}" +
    ".alfc-h button{background:none;border:0;color:#fff;font-size:22px;cursor:pointer;line-height:1}" +
    ".alfc-m{flex:1;overflow:auto;padding:12px;background:#F2F2EC}.alfc-u,.alfc-a{max-width:85%;margin:6px 0;padding:8px 11px;white-space:pre-wrap;word-wrap:break-word}" +
    ".alfc-u{margin-left:auto;background:#000;color:#fff}.alfc-a{background:#fff;border:1px solid #D9D9D0}" +
    ".alfc-w{display:inline-block;margin:4px 0 8px;background:#1E7F52;color:#fff;text-decoration:none;padding:7px 12px}" +
    ".alfc-f{display:flex;border-top:1px solid #D9D9D0}.alfc-f input{flex:1;border:0;padding:12px;font:16px 'Times New Roman',Times,serif}" +
    ".alfc-f button{border:0;background:#2F7DF6;color:#fff;padding:0 16px;font:16px 'Times New Roman',Times,serif;cursor:pointer}" +
    ".alfc-n{font-size:12px;color:#5C5C54;padding:4px 12px 8px;background:#fff}";
  document.head.appendChild(css);

  var boton = document.createElement("button");
  boton.className = "alfc-b"; boton.type = "button"; boton.textContent = "¿Dudas? Pregúntanos";
  boton.setAttribute("aria-expanded", "false");
  var panel = document.createElement("div");
  panel.className = "alfc-p"; panel.hidden = true; panel.setAttribute("role", "dialog"); panel.setAttribute("aria-label", "Asistente de ALF_BIM");
  panel.innerHTML =
    '<div class="alfc-h"><span>Asistente ALF_BIM</span><button type="button" aria-label="Cerrar">×</button></div>' +
    '<div class="alfc-m" aria-live="polite"></div>' +
    '<form class="alfc-f"><input maxlength="500" placeholder="Escribe tu pregunta…" aria-label="Tu pregunta" autocomplete="off"><button>Enviar</button></form>' +
    '<div class="alfc-n">Respuestas automáticas con IA; pueden tener errores. No escribas datos personales. Para casos concretos, te atiende una persona por WhatsApp.</div>';
  document.body.appendChild(boton); document.body.appendChild(panel);
  var lista = panel.querySelector(".alfc-m"), form = panel.querySelector("form"), entrada = form.querySelector("input");

  function burbuja(rol, texto, wa) {
    var d = document.createElement("div");
    d.className = rol === "usuario" ? "alfc-u" : "alfc-a";
    d.textContent = texto;               // siempre texto, nunca HTML
    lista.appendChild(d);
    if (wa && wa.numero) {
      var a = document.createElement("a");
      a.className = "alfc-w"; a.target = "_blank"; a.rel = "noopener";
      a.href = "https://wa.me/" + wa.numero + "?text=" + encodeURIComponent("Hola, vengo del asistente de la web: " + (wa.pregunta || ""));
      a.textContent = "Hablar con una persona por WhatsApp";
      lista.appendChild(a);
    }
    lista.scrollTop = lista.scrollHeight;
  }
  function abrir(si) {
    panel.hidden = !si; boton.setAttribute("aria-expanded", String(si));
    if (si && !lista.childElementCount) {
      burbuja("asistente", "Hola, soy el asistente de ALF_BIM. Te ayudo con precios, licencias, el ID de equipo y cómo comprar. ¿Qué necesitas?");
      historial.forEach(function (m) { burbuja(m.rol, m.texto); });
    }
    if (si) entrada.focus();
  }
  boton.addEventListener("click", function () { abrir(panel.hidden); });
  panel.querySelector(".alfc-h button").addEventListener("click", function () { abrir(false); boton.focus(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) { abrir(false); boton.focus(); } });

  var numeroWa = "";
  fetch(API + "/api/catalogo").then(function (r) { return r.json(); }).then(function (c) { numeroWa = String(c.whatsapp || "").replace(/\D/g, ""); }).catch(function () {});

  function tokenTurnstile() {
    if (!SITEKEY) return Promise.resolve("");
    return new Promise(function (ok) {
      function correr() {
        var caja = document.createElement("div"); caja.style.display = "none"; document.body.appendChild(caja);
        // el modo «Invisible» se elige al crear el widget en el panel de Cloudflare Turnstile
        window.turnstile.render(caja, { sitekey: SITEKEY, callback: function (t) { ok(t); caja.remove(); }, "error-callback": function () { ok(""); caja.remove(); } });
      }
      if (window.turnstile) return correr();
      var s = document.createElement("script"); s.src = "https://challenges.cloudflare.com/turnstile/v0/api.js"; s.onload = correr; s.onerror = function () { ok(""); };
      document.head.appendChild(s);
    });
  }

  form.addEventListener("submit", async function (e) {
    e.preventDefault();
    var texto = entrada.value.trim();
    if (!texto) return;
    entrada.value = ""; entrada.disabled = true;
    burbuja("usuario", texto);
    var espera = document.createElement("div"); espera.className = "alfc-a"; espera.textContent = "…"; lista.appendChild(espera);
    try {
      var r = await fetch(API + "/api/chat", {
        method: "POST", headers: { "content-type": "application/json" },
        body: JSON.stringify({ mensaje: texto, historial: historial.slice(-6), turnstile: await tokenTurnstile() })
      });
      var j = await r.json();
      espera.remove();
      var resp = j.respuesta || j.error || "No pude responder. Escríbenos por WhatsApp.";
      burbuja("asistente", resp, (j.whatsapp || !r.ok) ? { numero: numeroWa, pregunta: texto } : null);
      if (r.ok) {
        historial.push({ rol: "usuario", texto: texto }, { rol: "asistente", texto: resp });
        historial = historial.slice(-12);
        try { sessionStorage.setItem("alf_chat", JSON.stringify(historial)); } catch (x) {}
      }
    } catch (err) {
      espera.remove();
      burbuja("asistente", "No hay conexión con el asistente ahora. Escríbenos por WhatsApp.", { numero: numeroWa, pregunta: texto });
    }
    entrada.disabled = false; entrada.focus();
  });
})();

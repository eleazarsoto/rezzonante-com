// Rezzonante · registro de pedidos y boletos digitales del Encuentro 2027
// Pega este archivo en el proyecto de script.google.com (reemplaza todo el contenido).
// Luego: Implementar > Gestionar implementaciones > editar > Versión: Nueva versión > Implementar
//   Ejecutar como: Yo · Quién tiene acceso: Cualquier usuario
// La URL que termina en /exec no cambia.
// Al abrir la hoja aparece el menú "Rezzonante" > "Enviar boletos de pedidos pagados".
// Pedidos en línea: el folio (101–200) se asigna solo. Al marcar un pedido como "Pagado" y usar el menú,
// se envía el correo con el boleto digital (folio + QR) y un PDF para descargar.

var HOJA_ID = "1ca5HNAvDOe71-4rzpfregDmgsvT_oy1y6PzPSVzm5YE";
var CORREO_CONTACTO = "rezzonante@gmail.com";
var FOLIO_MIN = 101;
var FOLIO_MAX = 200;

// Clave del evento (slug del sitio) -> nombre de la pestaña
var PESTANAS = {
  "sunset-set-2027": "Sunset Set",
  "sebastian-dominguez-2027": "Sebastián Domínguez",
  "musica-viva-2027": "Música Viva",
  "master-class-2027": "Master Class"
};

// Datos que aparecen en el boleto. La Master Class no tiene boletos.
var EVENTOS = {
  "sunset-set-2027": {
    titulo: "The Sunset Set", fecha: "Jueves 21 de enero de 2027 · 6:00 p. m.",
    lugar: "Letra CH · Carr. Jocotepec-Chapala 645, Piedra Barrenada"
  },
  "sebastian-dominguez-2027": {
    titulo: "Sebastián Domínguez Quartet", fecha: "Viernes 22 de enero de 2027 · Cena 4:30 p. m. · Concierto 5:30 p. m.",
    lugar: "4to Sentido Restaurant · Chulavista 89, San Antonio Tlayacapan"
  },
  "musica-viva-2027": {
    titulo: "Música Viva", fecha: "Miércoles 20 de enero de 2027 · 6:00 p. m.",
    lugar: "La Puerta Azul · Boulevard de Jin Xi 46, Ajijic"
  },
  "master-class-2027": {
    titulo: "Master Class · Armonía Modal", fecha: "Martes 19 de enero de 2027 · 4:00 p. m.",
    lugar: "La Puerta Azul · Boulevard de Jin Xi 46, Ajijic"
  }
};

// Eventos sin cobro: no se crea pago en Mercado Pago. El organizador marca Pagado y envía el boleto.
var GRATIS = { "master-class-2027": true };

var ENCABEZADOS = ["Fecha", "Folio", "Evento", "Nombre", "Personas", "Platillo", "Mesa", "Pago", "Idioma", "Estado", "Boletos", "Origen", "Correo", "WhatsApp", "Marketing"];
var COL_FOLIO = 2;     // B
var COL_ESTADO = 10;   // J
var COL_BOLETOS = 11;  // K
var COL_CORREO = 13;   // M
var COL_WA = 14;       // N
var COL_MKT = 15;      // O

// Precio por boleto en MXN (mismo que la página)
var PRECIOS = {
  "sunset-set-2027": 700,
  "sebastian-dominguez-2027": 700,
  "musica-viva-2027": 250
};

// El formulario envía sus datos como parámetros de la URL (GET).
function doGet(e) {
  return guardar(e && e.parameter ? e.parameter : {});
}

// Se conserva por compatibilidad con envíos POST en JSON.
function doPost(e) {
  var d = {};
  try { d = JSON.parse(e.postData.contents); } catch (err) { d = {}; }
  return guardar(d);
}

function limpiar(v, max) {
  return String(v == null ? "" : v).trim().slice(0, max);
}

function pad3(n) {
  return ("00" + n).slice(-3);
}

function esc(s) {
  return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

function asegurarEncabezados(sh) {
  if (sh.getLastRow() === 0 || String(sh.getRange(1, ENCABEZADOS.length).getValue()) !== "Marketing") {
    sh.getRange(1, 1, 1, ENCABEZADOS.length).setValues([ENCABEZADOS]);
  }
}

// Folios libres (101–200) dentro de la pestaña del evento
function siguientesFolios(sh, cantidad) {
  var usados = {};
  var n = sh.getLastRow();
  if (n >= 2) {
    sh.getRange(2, COL_BOLETOS, n - 1, 1).getValues().forEach(function (r) {
      (String(r[0]).match(/\d{3}/g) || []).forEach(function (x) { usados[parseInt(x, 10)] = true; });
    });
  }
  var libres = [];
  for (var k = FOLIO_MIN; k <= FOLIO_MAX && libres.length < cantidad; k++) {
    if (!usados[k]) libres.push(k);
  }
  return libres;
}

function guardar(d) {
  try {
    var evento = limpiar(d.evento, 40);
    var pestana = PESTANAS[evento];
    if (!pestana) return respuesta({ ok: false, error: "Evento desconocido" });

    var folio = limpiar(d.folio, 30);
    var nombre = limpiar(d.nombre, 80);
    if (!folio || !nombre) return respuesta({ ok: false, error: "Faltan datos" });

    var personas = parseInt(d.personas, 10);
    if (!personas || personas < 1) personas = 1;
    if (personas > 20) personas = 20;

    var correo = limpiar(d.correo, 120);
    if (EVENTOS[evento] && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(correo)) {
      return respuesta({ ok: false, error: "Correo no válido" });
    }

    var wa = limpiar(d.whatsapp, 30).replace(/\D/g, "");
    if (wa.length === 12 && wa.indexOf("52") === 0) wa = wa.slice(2);
    if (EVENTOS[evento] && wa.length !== 10) {
      return respuesta({ ok: false, error: "WhatsApp no válido" });
    }
    var marketing = (d.acepta === "si" || d.acepta === "1") ? "Sí" : "No";

    var lock = LockService.getScriptLock();
    lock.waitLock(30000);
    try {
      var ss = SpreadsheetApp.openById(HOJA_ID);
      var sh = ss.getSheetByName(pestana) || ss.insertSheet(pestana);
      asegurarEncabezados(sh);

      // Evita duplicar un pedido que llegue dos veces
      var n = sh.getLastRow();
      if (n >= 2) {
        var ids = sh.getRange(2, COL_FOLIO, n - 1, 1).getValues();
        for (var i = 0; i < ids.length; i++) {
          if (String(ids[i][0]) === folio) return respuesta({ ok: true, duplicado: true, folio: folio });
        }
      }

      var numeros = [];
      var boletos = "";
      if (EVENTOS[evento]) {
        numeros = siguientesFolios(sh, personas);
        if (numeros.length < personas) return respuesta({ ok: false, error: "Sin boletos disponibles" });
        boletos = numeros.map(function (x, j) { return (j + 1) + ") " + pad3(x) + " (en línea)"; }).join("; ");
      }

      sh.appendRow([
        new Date(),
        folio,
        evento,
        nombre,
        personas,
        limpiar(d.platillo, 120),
        limpiar(d.mesa, 120),
        limpiar(d.pago, 40),
        limpiar(d.idioma, 4),
        limpiar(d.estado, 40) || "Pendiente de confirmar",
        boletos,
        limpiar(d.origen, 80),
        correo,
        wa,
        marketing
      ]);
      var pagoUrl = "";
      var errorPago = "";
      if (EVENTOS[evento] && !GRATIS[evento]) {
        try { pagoUrl = crearPreferenciaPago(evento, nombre, correo, personas, folio); }
        catch (errPago) { errorPago = String(errPago); }
      }
      return respuesta({ ok: true, folio: folio, boletos: numeros.map(pad3), pagoUrl: pagoUrl, errorPago: errorPago });
    } finally {
      lock.releaseLock();
    }
  } catch (err) {
    return respuesta({ ok: false, error: String(err) });
  }
}

// Menú de la hoja: envía el boleto a los pedidos marcados como "Pagado"
function onOpen() {
  SpreadsheetApp.getUi().createMenu("Rezzonante")
    .addItem("Enviar boletos de pedidos pagados", "enviarBoletosPagados")
    .addItem("Actualizar base de clientes", "actualizarBaseClientesMenu")
    .addToUi();
}

// Pestaña "Clientes": una fila por persona (WhatsApp o correo), con los eventos a los que ha asistido
function actualizarBaseClientes() {
  var ss = SpreadsheetApp.openById(HOJA_ID);
  var mapa = {};
  Object.keys(PESTANAS).forEach(function (evento) {
    var sh = ss.getSheetByName(PESTANAS[evento]);
    if (!sh || sh.getLastRow() < 2) return;
    var filas = sh.getRange(2, 1, sh.getLastRow() - 1, ENCABEZADOS.length).getValues();
    filas.forEach(function (f) {
      var nombre = String(f[3]).trim();
      var correo = String(f[COL_CORREO - 1]).trim();
      var wa = String(f[COL_WA - 1] || "").replace(/\D/g, "");
      var clave = wa || correo.toLowerCase();
      if (!clave) return;
      var c = mapa[clave] || (mapa[clave] = { whatsapp: wa, nombre: "", correo: "", marketing: "No", eventos: {}, pedidos: 0 });
      c.nombre = nombre || c.nombre;
      c.correo = correo || c.correo;
      if (String(f[COL_MKT - 1]) === "Sí") c.marketing = "Sí";
      c.eventos[PESTANAS[evento]] = true;
      c.pedidos++;
    });
  });
  var hoja = ss.getSheetByName("Clientes") || ss.insertSheet("Clientes");
  hoja.clear();
  var cab = ["WhatsApp", "Nombre", "Correo", "Acepta comunicaciones", "Eventos", "Pedidos"];
  var filas = Object.keys(mapa).map(function (k) {
    var c = mapa[k];
    return [c.whatsapp, c.nombre, c.correo, c.marketing, Object.keys(c.eventos).join(", "), c.pedidos];
  });
  hoja.getRange(1, 1, 1, cab.length).setValues([cab]);
  if (filas.length) hoja.getRange(2, 1, filas.length, cab.length).setValues(filas);
  return filas.length;
}

function actualizarBaseClientesMenu() {
  var n = actualizarBaseClientes();
  SpreadsheetApp.getUi().alert("Base de clientes actualizada: " + n + " personas.");
}

function enviarBoletosPagados() {
  var ss = SpreadsheetApp.openById(HOJA_ID);
  var enviados = 0;
  var errores = [];
  Object.keys(PESTANAS).forEach(function (evento) {
    if (!EVENTOS[evento]) return;
    var sh = ss.getSheetByName(PESTANAS[evento]);
    if (!sh) return;
    asegurarEncabezados(sh);
    var n = sh.getLastRow();
    if (n < 2) return;
    var filas = sh.getRange(2, 1, n - 1, ENCABEZADOS.length).getValues();
    filas.forEach(function (f, i) {
      var fila = i + 2;
      if (String(f[9]).trim() !== "Pagado") return;
      var correo = String(f[12]).trim();
      var boletos = String(f[10]).trim();
      if (!correo) { errores.push("Fila " + fila + " (" + PESTANAS[evento] + "): sin correo"); return; }
      if (!boletos) { errores.push("Fila " + fila + " (" + PESTANAS[evento] + "): sin boletos asignados"); return; }
      try {
        enviarBoletoCorreo(evento, {
          folio: String(f[1]), nombre: String(f[3]), platillo: String(f[5]), mesa: String(f[6]),
          idioma: String(f[8]), boletos: boletos, correo: correo
        });
        sh.getRange(fila, COL_ESTADO).setValue("Boleto enviado");
        enviados++;
      } catch (err) {
        errores.push("Fila " + fila + " (" + PESTANAS[evento] + "): " + err);
      }
    });
  });
  var msg = "Correos enviados: " + enviados + (errores.length ? "\n\nRevisar:\n" + errores.join("\n") : "");
  try { SpreadsheetApp.getUi().alert(msg); } catch (e) { Logger.log(msg); }
}

function enviarBoletoCorreo(evento, o) {
  var ev = EVENTOS[evento];
  var en = o.idioma === "en";
  var numeros = o.boletos.match(/\d{3}/g) || [];
  var total = numeros.length;
  var boletos = numeros.map(function (folio3, i) {
    return { folio: folio3, codigo: "REZZONANTE|" + evento + "|" + folio3, persona: (i + 1) + " de " + total };
  });

  // Códigos QR: una imagen por boleto
  var inline = {};
  var datos = {};
  boletos.forEach(function (t, i) {
    var url = "https://api.qrserver.com/v1/create-qr-code/?size=240x240&margin=8&data=" + encodeURIComponent(t.codigo);
    var blob = UrlFetchApp.fetch(url).getBlob().setName("qr" + i + ".png");
    inline["qr" + i] = blob;
    datos[i] = "data:image/png;base64," + Utilities.base64Encode(blob.getBytes());
  });

  var cuerpoCorreo = intro(en, o.nombre) + ticketsHtml(ev, o, boletos, en, function (i) { return "cid:qr" + i; });
  var cuerpoPdf = ticketsHtml(ev, o, boletos, en, function (i) { return datos[i]; });

  var pdf = HtmlService.createHtmlOutput(docHtml(cuerpoPdf))
    .getAs(MimeType.PDF)
    .setName("Boletos-Rezzonante-" + boletos[0].folio + ".pdf");

  MailApp.sendEmail({
    to: o.correo,
    subject: (en ? "Your tickets: " : "Tus boletos: ") + ev.titulo,
    name: "Rezzonante Producciones",
    replyTo: CORREO_CONTACTO,
    htmlBody: docHtml(cuerpoCorreo),
    attachments: [pdf],
    inlineImages: inline
  });
}

function intro(en, nombre) {
  var texto = en
    ? "Hi " + esc(nombre) + ", thank you for your purchase. Here are your digital tickets. Show this email or the attached PDF at the entrance."
    : "Hola " + esc(nombre) + ", gracias por tu compra. Aquí están tus boletos digitales. Presenta este correo o el PDF adjunto en la entrada.";
  return '<p class="intro">' + texto + '</p>';
}

function ticketsHtml(ev, o, boletos, en, srcQr) {
  var T = en
    ? { kick: "Encuentro Internacional de Músicos de Jazz 2027", folio: "Ticket", table: "Table", dish: "Dish", pie: "Present this ticket at the entrance. Each ticket number is one entry." }
    : { kick: "Encuentro Internacional de Músicos de Jazz 2027", folio: "Folio", table: "Mesa", dish: "Platillo", pie: "Presenta este boleto en la entrada. Cada folio es una entrada." };
  return boletos.map(function (t, i) {
    var extra = "";
    if (o.mesa) extra += '<p class="x"><b>' + T.table + ':</b> ' + esc(o.mesa) + '</p>';
    if (o.platillo) extra += '<p class="x"><b>' + T.dish + ':</b> ' + esc(o.platillo) + '</p>';
    return '<div class="t">' +
      '<div class="k">' + esc(T.kick) + '</div>' +
      '<h1>' + esc(ev.titulo) + '</h1>' +
      '<p class="m">' + esc(ev.fecha) + '<br>' + esc(ev.lugar) + '</p>' +
      '<div class="f">' + esc(t.folio) + '</div>' +
      '<p class="x"><b>' + T.folio + '</b> · ' + esc(o.nombre) + ' · ' + esc(t.persona) + '</p>' +
      extra +
      '<img src="' + srcQr(i) + '" alt="QR">' +
      '<p class="pie">' + T.pie + '</p>' +
      '</div>';
  }).join("");
}

function docHtml(cuerpo) {
  return '<!doctype html><html><head><meta charset="utf-8"><style>' +
    'body{font-family:Arial,Helvetica,sans-serif;color:#1d1d1b;background:#f6f3ee;margin:0;padding:20px}' +
    '.intro{font-size:15px;line-height:1.5;max-width:560px;margin:0 auto 18px}' +
    '.t{background:#fff;border:2px solid #1d1d1b;border-radius:14px;padding:22px;max-width:560px;margin:0 auto 22px;page-break-inside:avoid}' +
    '.k{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#777}' +
    'h1{font-size:26px;margin:6px 0}' +
    '.m{font-size:14px;color:#444;margin:0 0 14px}' +
    '.f{font-size:44px;font-weight:bold;letter-spacing:.04em;margin-top:6px}' +
    '.x{font-size:14px;margin:4px 0}' +
    'img{width:200px;height:200px;display:block;margin:14px auto 6px}' +
    '.pie{font-size:12px;color:#666;text-align:center}' +
    '</style></head><body>' + cuerpo + '</body></html>';
}

// Crea un pago en Mercado Pago por el total de boletos del pedido
function crearPreferenciaPago(evento, nombre, correo, cantidad, codigo) {
  var token = PropertiesService.getScriptProperties().getProperty("MP_ACCESS_TOKEN");
  if (!token) throw new Error("Falta la propiedad MP_ACCESS_TOKEN");
  var body = {
    items: [{
      title: EVENTOS[evento].titulo + " · " + cantidad + " boleto(s)",
      quantity: cantidad,
      unit_price: PRECIOS[evento],
      currency_id: "MXN"
    }],
    payer: { name: nombre, email: correo },
    external_reference: codigo
  };
  var res = UrlFetchApp.fetch("https://api.mercadopago.com/checkout/preferences", {
    method: "post",
    contentType: "application/json",
    muteHttpExceptions: true,
    headers: { Authorization: "Bearer " + token },
    payload: JSON.stringify(body)
  });
  var code = res.getResponseCode();
  if (code >= 300) throw new Error("Mercado Pago respondió " + code + ": " + res.getContentText().slice(0, 200));
  return JSON.parse(res.getContentText()).init_point;
}

function respuesta(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

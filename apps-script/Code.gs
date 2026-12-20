// Rezzonante · registro de pedidos de los conciertos del Encuentro 2027
// Pega este archivo en el proyecto de script.google.com que ya tienes (reemplaza el contenido).
// Luego: Implementar > Gestionar implementaciones > editar > Versión: Nueva versión > Implementar
//   Ejecutar como: Yo · Quién tiene acceso: Cualquier usuario
// La URL que termina en /exec no cambia.
// Cada evento tiene su propia pestaña en la hoja y se crea sola la primera vez que llega un pedido.

var HOJA_ID = "1ca5HNAvDOe71-4rzpfregDmgsvT_oy1y6PzPSVzm5YE";

// Clave del evento (slug del sitio) -> nombre de la pestaña
var PESTANAS = {
  "sunset-set-2027": "Sunset Set",
  "sebastian-dominguez-2027": "Sebastián Domínguez",
  "musica-viva-2027": "Música Viva",
  "master-class-2027": "Master Class"
};

var ENCABEZADOS = ["Fecha", "Folio", "Evento", "Nombre", "Personas", "Platillo", "Mesa", "Pago", "Idioma", "Estado", "Origen"];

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

    var ss = SpreadsheetApp.openById(HOJA_ID);
    var sh = ss.getSheetByName(pestana) || ss.insertSheet(pestana);
    // Si la fila 1 no tiene los encabezados nuevos (hoja creada con el formato anterior), los reescribe
    if (sh.getLastRow() === 0 || String(sh.getRange(1, ENCABEZADOS.length).getValue()) !== "Origen") {
      sh.getRange(1, 1, 1, ENCABEZADOS.length).setValues([ENCABEZADOS]);
    }

    // Evita duplicar un folio que llegue dos veces
    var ids = sh.getRange(1, 2, Math.max(sh.getLastRow(), 1), 1).getValues();
    for (var i = 0; i < ids.length; i++) {
      if (String(ids[i][0]) === folio) return respuesta({ ok: true, duplicado: true, folio: folio });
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
      limpiar(d.origen, 80)
    ]);
    return respuesta({ ok: true, folio: folio });
  } catch (err) {
    return respuesta({ ok: false, error: String(err) });
  }
}

function respuesta(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

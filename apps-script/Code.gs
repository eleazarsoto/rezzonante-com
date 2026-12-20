// Rezzonante · registro de platillos de The Sunset Set (21 ene 2027)
// Pega este archivo en un proyecto nuevo de script.google.com (no necesita estar ligado a la hoja).
// Luego: Implementar > Nueva implementación > Aplicación web
//   Ejecutar como: Yo · Quién tiene acceso: Cualquier persona
// Copia la URL que termina en /exec y pégala en SUNSET_ENDPOINT de build_site.py.

var HOJA_ID = "1ca5HNAvDOe71-4rzpfregDmgsvT_oy1y6PzPSVzm5YE";
var HOJA = "Sunset Set";
var ENCABEZADOS = ["Fecha", "Nombre", "Platillo", "Tipo de boleto", "Folio físico", "Evento"];

function doPost(e) {
  try {
    var d = JSON.parse(e.postData.contents);
    var nombre = String(d.nombre || "").trim().slice(0, 80);
    var platillo = String(d.platillo || "").trim().slice(0, 120);
    var tipo = d.tipo === "Físico" ? "Físico" : "Digital";
    var folio = String(d.folio || "").trim().slice(0, 30);
    if (!nombre || !platillo) return respuesta({ ok: false, error: "Faltan datos" });
    if (tipo === "Físico" && !folio) return respuesta({ ok: false, error: "Falta el folio" });

    var ss = SpreadsheetApp.openById(HOJA_ID);
    var sh = ss.getSheetByName(HOJA) || ss.insertSheet(HOJA);
    if (sh.getLastRow() === 0) sh.appendRow(ENCABEZADOS);
    sh.appendRow([new Date(), nombre, platillo, tipo, folio, String(d.evento || "")]);
    return respuesta({ ok: true });
  } catch (err) {
    return respuesta({ ok: false, error: String(err) });
  }
}

function respuesta(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

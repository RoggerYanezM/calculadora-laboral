// Valores y funciones compartidas por todas las calculadoras.
// Revisa estos valores cada año en gob.pe / MTPE.
var CONFIG = {
  RMV: 1230,            // Remuneración mínima vital (vigente desde octubre de 2026)
  ASIG_PCT: 0.10,       // Asignación familiar = 10% de la RMV
  BONO_ESSALUD: 0.09,   // Bonificación extraordinaria con EsSalud (Ley 30334)
  BONO_EPS: 0.0675,     // Bonificación extraordinaria con EPS
  REVISADO: "diciembre de 2026"
};

var $ = function (id) { return document.getElementById(id); };
var r2 = function (n) { return Math.round((n + Number.EPSILON) * 100) / 100; };
var fmt = function (n) {
  return "S/ " + n.toLocaleString("es-PE", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
};
var pct = function (n) {
  return (n * 100).toLocaleString("es-PE", { maximumFractionDigits: 2 }) + "%";
};
var ASIG = r2(CONFIG.RMV * CONFIG.ASIG_PCT);

// Una línea del resultado estilo boleta. "explica" es opcional.
function linea(titulo, monto, formula, calculo, explica) {
  return '<div class="linea"><span>' + titulo + '</span><span class="puntos"></span><span class="monto">' + fmt(monto) + '</span></div>' +
         '<p class="detalle">' + formula + '<b>' + calculo + '</b>' + (explica ? '<span>' + explica + '</span>' : '') + '</p>';
}

// Rellena los textos que muestran la RMV y la fecha de revisión en cada página.
document.querySelectorAll(".rmv").forEach(function (el) { el.textContent = fmt(CONFIG.RMV); });
document.querySelectorAll(".revisado").forEach(function (el) { el.textContent = CONFIG.REVISADO; });
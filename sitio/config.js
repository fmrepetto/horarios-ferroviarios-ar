/*
  Configuración del sitio. Editá este archivo para adaptar el simulador a otro contexto
  sin tocar el código. Guía: docs/personalizar-estilos.md

  Varias opciones también se pueden cambiar desde la URL, sin editar nada:
    ?tema=neutro       usa temas/neutro.css
    ?modo=claro        fuerza modo claro (u "oscuro"; por defecto sigue al sistema)
    ?embebido=1        oculta el encabezado y las notas, para insertarlo en un <iframe>
*/
window.CONFIG_SITIO = {
  // Nombre del archivo en temas/ (sin ".css")
  tema: "predeterminado",

  // "auto" sigue la preferencia del sistema; también "claro" u "oscuro"
  modo: "auto",

  // Textos del encabezado. Dejalos en null para usar los que vienen en index.html
  titulo: null,
  subtitulo: null,
  tituloPestana: null,

  // Línea de crédito al pie (por ejemplo "Un proyecto de ..."). null para no mostrarla.
  credito: null,
  creditoUrl: null,
};

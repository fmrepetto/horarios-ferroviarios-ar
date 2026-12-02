// Prueba de humo del sitio: lo abre en Chromium con cada tema y falla si hay
// errores de JavaScript, archivos que no cargan o si la simulación no arranca.
//
// Uso (con el sitio servido en otra terminal):
//   python3 -m http.server 8000 --directory sitio
//   node scripts/probar_sitio.mjs http://localhost:8000/
import { readdirSync } from "node:fs";
import { chromium } from "playwright";

const base = process.argv[2] || "http://localhost:8000/";
const temas = readdirSync(new URL("../sitio/temas/", import.meta.url))
  .filter((f) => f.endsWith(".css"))
  .map((f) => f.slice(0, -4));
const casos = [
  ...temas.map((t) => `?tema=${t}`),
  "?modo=oscuro",
  "?modo=claro",
  "?embebido=1",
];

const navegador = await chromium.launch();
let fallas = 0;
for (const caso of casos) {
  const pagina = await navegador.newPage({ viewport: { width: 1280, height: 900 } });
  const problemas = [];
  pagina.on("pageerror", (e) => problemas.push(`error de JavaScript: ${e.message}`));
  pagina.on("response", (r) => {
    if (r.url().startsWith(base) && r.status() >= 400) problemas.push(`${r.status()} ${r.url()}`);
  });
  await pagina.goto(base + caso, { waitUntil: "load" });
  await pagina.waitForTimeout(1500);
  const estado = await pagina.evaluate(() => ({
    fondo: getComputedStyle(document.body).backgroundColor,
    filas: document.querySelectorAll("#tbl tbody tr").length,
    trazados: document.querySelectorAll("#mareysvg polyline").length,
  }));
  if (estado.fondo === "rgba(0, 0, 0, 0)") problemas.push("el tema no se aplicó (fondo transparente)");
  if (!estado.filas) problemas.push("la tabla de servicios está vacía");
  if (!estado.trazados) problemas.push("el diagrama de marcha no se dibujó");
  console.log(`${problemas.length ? "FALLA" : "ok   "} ${caso}  (${estado.filas} servicios)`);
  for (const p of problemas) console.log(`      ${p}`);
  fallas += problemas.length ? 1 : 0;
  await pagina.close();
}
await navegador.close();
process.exit(fallas ? 1 : 0);

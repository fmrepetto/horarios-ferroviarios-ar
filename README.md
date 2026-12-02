# Simulador de trenes

Simulación de 24 horas de los trenes de larga distancia sobre el mapa, a partir del horario de cada temporada, para ver y comparar cómo cambió el servicio a lo largo de los años. Un proyecto asociado a Plataforma14.

Primera línea: **Constitución – Mar del Plata** (Línea Roca), veranos 2022/23, 2023/24, 2025/26 y 2026/27.

[![Datos (GTFS)](https://github.com/fmrepetto/horarios-ferroviarios-ar/actions/workflows/datos.yml/badge.svg)](https://github.com/fmrepetto/horarios-ferroviarios-ar/actions/workflows/datos.yml)
[![Sitio](https://github.com/fmrepetto/horarios-ferroviarios-ar/actions/workflows/sitio.yml/badge.svg)](https://github.com/fmrepetto/horarios-ferroviarios-ar/actions/workflows/sitio.yml)

Las decisiones detrás del proyecto están en [DECISIONES.md](DECISIONES.md).

## Estado

| Fase | Qué incluye | Estado |
| --- | --- | --- |
| 0 · Publicar | Prototipo online desde este repo, estilos personalizables | En curso |
| 1 · Datos | Horarios como GTFS validado, traza desde OpenStreetMap | GTFS de las 4 temporadas generado y validado en cada cambio |
| 2 · Mapa real | Svelte + TypeScript + Vite, MapLibre, deck.gl, estado en la URL | Pendiente |
| 3 · Escalar | Más líneas y años, estilo Plataforma14, guía para aportar | Pendiente |

## Empezar

| Quiero... | Guía |
| --- | --- |
| Preparar mi computadora para trabajar con VS Code | [docs/vscode.md](docs/vscode.md) |
| Publicar el sitio en Cloudflare Pages | [docs/cloudflare-pages.md](docs/cloudflare-pages.md) |
| Cambiar colores, fuentes o textos, o insertar el simulador en otro sitio | [docs/personalizar-estilos.md](docs/personalizar-estilos.md) |
| Cargar el horario de una temporada nueva | [docs/carga-de-horarios.md](docs/carga-de-horarios.md) |

Ver el sitio en la compu, sin instalar nada más que Python:

```
python3 -m http.server 8000 --directory sitio
```

y abrir http://localhost:8000.

## Estructura

```
sitio/                          lo que se publica (Cloudflare Pages sirve esta carpeta)
  index.html                    el simulador (fase 0; mapa con MapLibre y fondo satelital)
  datos/roca-mdp/               copia de la traza y las estaciones que carga el mapa
  estilos.css                   diagramación; toma colores y fuentes del tema
  config.js                     textos y tema elegido
  temas/                        un .css por tema: predeterminado, neutro, plantilla
datos/lineas/<linea>/
  linea.yml                     nombre y color de la línea
  estaciones.csv                estaciones con coordenadas, en orden de ida
  temporadas/<temporada>/
    horario.csv                 horario transcripto (ver docs/carga-de-horarios.md)
    temporada.yml               vigencia, feriados y fuentes
  geo/                          trazas y estaciones de OpenStreetMap (GeoJSON, licencia ODbL)
salida/                         feeds GTFS generados (.zip), uno por temporada
scripts/
  build_gtfs.py                 horario.csv -> GTFS
  verificar_temas.py            controla que cada tema tenga todas las variables
  probar_sitio.mjs              abre el sitio en un navegador y busca errores
.github/workflows/              chequeos automáticos (ver abajo)
docs/                           guías
```

## Personalizar el aspecto

El sitio no tiene colores ni fuentes fijos: todo sale de un **tema**, un archivo CSS con variables (`--fondo`, `--texto`, `--temporada-a`, `--fuente-titulos`...). Hay tres:

- `predeterminado`: el estilo actual, tipo cartel de estación.
- `neutro`: sobrio y en modo claro, pensado para insertarlo en otro sitio.
- `plantilla`: punto de partida para crear uno nuevo.

Se elige en `sitio/config.js` o desde la URL: `?tema=neutro`, `?modo=oscuro`, `?embebido=1` (oculta encabezado y notas para usarlo dentro de un `<iframe>`). El estilo de Plataforma14 será un tema más. Detalle en [docs/personalizar-estilos.md](docs/personalizar-estilos.md).

## Generar los GTFS

Las transformaciones de datos están en Python 3.

```
pip install -r requirements.txt
python3 scripts/build_gtfs.py                  # todas las temporadas
python3 scripts/build_gtfs.py roca-mdp 2026-27 # una sola
```

Las horas marcadas como estimadas salen con `timepoint=0`. El mismo horario genera siempre el mismo `.zip`, así se nota en el historial cuándo cambió un feed.

## Chequeos automáticos (GitHub Actions)

| Workflow | Cuándo corre | Qué revisa |
| --- | --- | --- |
| **Datos (GTFS)** | Cambios en `datos/`, `salida/` o el script | Regenera los GTFS, verifica que `salida/` esté al día y valida cada feed con el [validador de MobilityData](https://github.com/MobilityData/gtfs-validator). Falla ante cualquier `ERROR`. Los reportes quedan como artefacto descargable. |
| **Sitio** | Cambios en `sitio/` | Que cada tema defina todas las variables, que existan los archivos que carga la página, y abre el sitio en Chromium con cada tema buscando errores. |

La publicación la hace Cloudflare Pages directamente desde GitHub: cada push a `main` actualiza el sitio y cada pull request recibe su propia vista previa. No hace falta guardar claves en GitHub.

## Datos y fuentes

Los horarios 2022/23 y 2023/24 son oficiales (PDF de Trenes Argentinos). Para 2025/26 y 2026/27 solo se publicaron salidas en la prensa; las demás horas son estimaciones y están marcadas como tales. Cada `temporada.yml` lista sus fuentes. Las coordenadas de las estaciones son aproximadas.

Estos datos no son oficiales.

## Licencia

Código: [MIT](LICENSE). Datos: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), citando las fuentes originales. Las trazas de `datos/lineas/*/geo/` vienen de OpenStreetMap y son [ODbL](https://opendatacommons.org/licenses/odbl/) (© colaboradores de OpenStreetMap).

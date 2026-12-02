# Registro de decisiones

Cada decisión del proyecto queda anotada acá, con la fecha y el motivo. Las más nuevas van arriba.
Formato: **Decisión** · por qué · alternativas descartadas.

## Pendientes

- **Estética de Plataforma14.** El sitio va a quedar asociado a Plataforma14 y tomar su estilo. Se hace después de publicar el prototipo, como un tema más (`sitio/temas/plataforma14.css`).
- **Dominio**: subdominio de Plataforma14, dominio propio o `*.pages.dev`. Mientras tanto se usa `*.pages.dev`.
- **Fin de vigencia** de las temporadas 2022/23, 2023/24 y 2025/26, y **inicio** de 2025/26: hoy son supuestos (ver `temporada.yml`).

## 2026-12-02 · Trazas de OpenStreetMap

- **Trazas y estaciones de OpenStreetMap en `datos/lineas/<linea>/geo/`** (GeoJSON, WGS84, simplificadas a 4 m), bajadas una vez y guardadas en el repo. Incluye el ramal General Guido – Divisadero de Pinamar. · Van junto a los demás datos de la línea, siguiendo la estructura en español del repo (`datos/`, no `data/`). · Estos archivos son **ODbL 1.0**, no CC BY: el mapa tiene que mostrar "© colaboradores de OpenStreetMap".

## 2026-12-02 · Mapa satelital

- **El mapa del sitio pasa a MapLibre GL JS 4.7.1 (desde unpkg) con fondo satelital**, ya en la fase 0 y sin build. Arriba del mapa hay un selector Satélite / Mapa. · Francisco necesita ver la traza sobre imágenes satelitales; MapLibre ya estaba elegido para la fase 2 y funciona igual cargado desde un `<script>`. · El dibujo SVG anterior se eliminó.
- **Imágenes satelitales: Esri World Imagery**, con su atribución en el mapa ("Imágenes © Esri, Maxar, Earthstar Geographics"). · Es gratis, sin API key, cubre la provincia con buena resolución y se usa así en muchos proyectos sin fines de lucro. · Si el sitio pasara a tener fines comerciales hay que revisar sus condiciones o cambiar a otra fuente (por ejemplo, Sentinel-2 cloudless de EOX). El modo **Mapa** usa el estilo `liberty` de OpenFreeMap, como estaba decidido.
- **La traza y las estaciones se copian a `sitio/datos/roca-mdp/`**, porque Cloudflare Pages solo publica `sitio/`. El original sigue en `datos/lineas/roca-mdp/geo/` y el workflow *Sitio* falla si las dos copias difieren.
- **Trenes y nombres de estaciones como marcadores HTML** sobre el mapa, no como capas de símbolos. · Toman los colores del tema (`--temporada-a`, `--temporada-b`) sin traducirlos, y no necesitan fuentes de glifos, que el fondo satelital no trae. La vía toma `--via` y `--fondo` del tema.
- **Gestos cooperativos**: en la página hay que usar Ctrl + rueda (o dos dedos en el celular) para mover el mapa, así no atrapa el desplazamiento de la página.

## 2026-12-02 · Publicación (fase 0)

- **El sitio publicado vive en `sitio/`, sin paso de build** en la fase 0. Cloudflare Pages sirve esa carpeta tal cual (build command vacío, salida `sitio`). · El prototipo ya es HTML y JS listos; agregar un build ahora solo suma piezas que fallan. · En la fase 2 (Svelte + Vite) pasa a `npm run build` con salida `dist`. La carpeta `prototipo/` del borrador se reemplazó por `sitio/`.
- **Cloudflare Pages se conecta a GitHub con su propia integración**, no con una GitHub Action que publique. · No hay que guardar tokens de Cloudflare en GitHub, y las vistas previas por pull request vienen incluidas. · Descartado: `cloudflare/wrangler-action`, que exige crear un token y secretos; queda como opción si algún día el build necesita algo que Cloudflare no tenga.
- **GitHub Actions solo para chequeos**: workflow *Datos (GTFS)* (regenera los feeds, exige que `salida/` esté al día y los valida con el validador de MobilityData; falla ante cualquier `ERROR`) y workflow *Sitio* (temas completos, archivos referenciados, y una prueba en Chromium con cada tema). Corren en cada pull request y en `main`, solo si cambian los archivos que les tocan.
- **Los `.zip` de `salida/` se guardan en el repo y son reproducibles** (fecha fija dentro del zip). · Así el historial muestra cuándo cambió un feed y el CI puede comprobar que nadie se olvidó de regenerarlos. · Descartado: generarlos solo en el CI, porque el sitio y terceros necesitan un link estable a cada feed.
- **Estilos personalizables por temas**: los colores, fuentes y formas son variables CSS con nombres en español (`--fondo`, `--temporada-a`, `--fuente-titulos`...) definidas en un archivo por tema en `sitio/temas/`. La diagramación (`estilos.css`) solo usa esas variables. Textos y tema por defecto en `sitio/config.js`; también por URL (`?tema=`, `?modo=`, `?embebido=1`). · Permite mostrar el simulador en Plataforma14 y en otros contextos sin bifurcar el código, y las variables CSS siguen sirviendo en Svelte. · Temas incluidos: `predeterminado` (el estilo del prototipo), `neutro` (para insertar en sitios ajenos) y `plantilla`. Descartado: un archivo de configuración JSON con colores, porque obliga a JavaScript para algo que CSS ya resuelve y no admite modo oscuro con `light-dark()`.
- **Modo embebido** (`?embebido=1`) para insertar el simulador con un `<iframe>`: oculta encabezado y notas, deja controles, mapa, diagrama y comparación.
- **Trabajo por ramas y pull requests**, nunca directo en `main`. · Cada cambio pasa por los chequeos y tiene vista previa antes de publicarse.
- **Tutoriales en `docs/`, en español y para quien configura por primera vez**: `vscode.md` (instalación y flujo de trabajo, con extensiones y tareas recomendadas en `.vscode/`) y `cloudflare-pages.md`.

## 2026-12-02

- **TypeScript para el código del sitio y Python para las transformaciones de datos** (horarios a GTFS, GTFS a JSON del sitio). · TypeScript evita errores con horas y estructuras de horarios; Python es lo más cómodo para tablas y geometría (`pandas`, `shapely`). La interfaz se arma con Svelte (en TypeScript) y Vite como build, porque el sitio va a crecer en líneas y secciones y los componentes evitan actualizar la pantalla a mano. · Descartado: TypeScript sin framework, que alcanza para el prototipo pero se enreda al sumar pantallas.
- **Generar un GTFS por temporada a medida que llegan los horarios**, sin importar el formato de origen (PDF, imagen, imagen dentro de PDF). El horario se transcribe a `horario.csv` y el script `scripts/build_gtfs.py` genera el GTFS. · Transcribir a una grilla igual al cuadro del PDF es más rápido y fácil de revisar que escribir GTFS a mano. · Descartado: OCR automático sin revisión, porque los cuadros de horarios tienen columnas y notas que el OCR mezcla.
- **Marcar las horas estimadas con `~`** en `horario.csv`, que en GTFS se convierten en `timepoint=0`. · Así nunca se presenta como oficial una hora deducida. · Descartado: omitir las horas no publicadas, porque la animación las necesita.
- **Feriados como días de domingo**: en un feriado corren los servicios "do" y no los de día de semana (`calendar_dates.txt`). · Es lo que indican los cuadros oficiales ("domingos y feriados"). Solo se cargan los feriados nacionales inamovibles y carnaval; los puentes se agregan a mano si un horario lo indica.
- **Validar cada feed con el validador oficial de MobilityData** antes de publicarlo. · Es el estándar de la industria y detecta horas que retroceden, paradas inexistentes, etc.
- **Repositorio en la cuenta de GitHub de Francisco**, trabajo en VS Code. Este README y este registro son la base del repo.
- **Asociación con Plataforma14**: el sitio se presentará como parte de Plataforma14 y adoptará su estilo en una fase posterior.

## 2026-12-01

- **Sitio 100% estático** (sin servidor ni base de datos). · Los horarios cambian pocas veces por año; todo se precalcula. Costo USD 0. · Descartado: Supabase, Firebase, API propia.
- **GTFS como modelo de datos**, un feed por temporada. · Estándar abierto, lo usan Google Maps y las agencias; permite sumar líneas sin rediseñar.
- **Hosting en Cloudflare Pages** (plan B: GitHub Pages). · Gratis, ancho de banda ilimitado, sitio de prueba por cada pull request.
- **Mapa con MapLibre GL JS y teselas de OpenFreeMap; animación con deck.gl TripsLayer.** · Gratis, sin API key. · Descartado: Google Maps y Mapbox (cobran por uso).
- **Traza de la vía desde OpenStreetMap**, bajada una vez y guardada en el repo.
- **Licencias**: código MIT, datos CC BY 4.0 citando fuentes oficiales.
- **Fase 0: publicar el prototipo tal cual** antes de reescribir nada.

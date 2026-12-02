# Cómo cargar un horario nuevo

Sirve para cualquier formato de origen: PDF con texto, PDF escaneado o imagen.

1. **Guardar el original** en `datos/lineas/<linea>/temporadas/<temporada>/fuentes/` (por ejemplo `horario-oficial.pdf`). Si es una nota de prensa, guardar el link en archive.org.
2. **Crear `temporada.yml`** copiando uno existente: nombre, `desde`, `hasta`, feriados de la temporada y fuentes. Si una fecha no figura en la fuente, escribirla igual y marcarla con `# SUPUESTO`.
3. **Transcribir el cuadro a `horario.csv`**: una fila por tren y día, una columna por estación (en sentido ida, aunque el tren sea de vuelta).
   - `HH:MM` hora oficial · `HH:MM~` hora estimada · `-` no para.
   - `dias`: `lv`, `lj`, `vi`, `sa`, `do` (domingo y feriado), `lu`, o combinaciones como `vi+sa`.
   - Las horas después de medianoche se escriben normal (`01:20`).
4. **Si aparece una estación nueva**, agregarla a `estaciones.csv` (con coordenadas) en el lugar que le corresponde en el recorrido.
5. **Generar y validar**:
   ```
   python3 scripts/build_gtfs.py <linea> <temporada>
   java -jar gtfs-validator-cli.jar -i salida/<linea>-<temporada>.zip -o validacion/
   ```
   El validador se descarga de https://github.com/MobilityData/gtfs-validator/releases. Los avisos `expired_calendar` son normales en temporadas pasadas; cualquier `ERROR` hay que corregirlo.
   Validar en la compu es opcional: al subir el cambio en un pull request, GitHub regenera y valida todos los feeds (workflow **Datos (GTFS)**) y falla si hay un `ERROR` o si olvidaste subir los `.zip` regenerados.
6. **Anotar en `DECISIONES.md`** cualquier criterio que haya hecho falta (por ejemplo, cómo se estimaron las llegadas).

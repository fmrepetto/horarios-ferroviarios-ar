# Trabajar en el proyecto con VS Code

Esta guía es para configurar todo por primera vez, paso a paso. Al final vas a tener el proyecto en tu computadora, vas a poder ver el sitio, generar los GTFS y subir cambios a GitHub sin usar comandos complicados.

Tiempo estimado: 30 a 45 minutos. Los pasos sirven para Windows y Mac; donde cambian, está aclarado.

---

## 1. Instalar los programas

Instalalos en este orden. En todos, las opciones que vienen marcadas por defecto están bien.

### Git

Git es el programa que guarda el historial de cambios y los sube a GitHub.

- **Windows:** descargalo de https://git-scm.com/download/win e instalalo. Cuando pregunte por el editor por defecto, elegí *Use Visual Studio Code as Git's default editor*.
- **Mac:** abrí la app **Terminal** y escribí `git --version`. Si no está instalado, el Mac te ofrece instalar las "herramientas de línea de comandos": aceptá.

### Python

Python corre los scripts que convierten los horarios en GTFS.

- **Windows:** descargalo de https://www.python.org/downloads/ . En la primera pantalla del instalador **marcá la casilla "Add python.exe to PATH"** antes de tocar *Install Now*. Si te la salteás, desinstalá y volvé a instalar.
- **Mac:** descargalo de https://www.python.org/downloads/ e instalalo.

### Visual Studio Code

Descargalo de https://code.visualstudio.com/ e instalalo.

- **Windows:** marcá *Agregar acción "Abrir con Code"* en el menú contextual; es cómodo.
- **Mac:** arrastrá la app a la carpeta Aplicaciones. Después abrila, apretá `Cmd+Shift+P`, escribí `shell command` y elegí **Shell Command: Install 'code' command in PATH**.

### Comprobar que todo quedó bien

Abrí VS Code, menú **Terminal > New Terminal** (o `Ctrl+ñ` / `` Ctrl+` ``) y escribí, uno por vez:

```
git --version
python --version
```

En Mac usá `python3 --version`. Tienen que aparecer números de versión (Python 3.10 o más nuevo). Si dice "no se reconoce el comando", cerrá y volvé a abrir VS Code; si sigue, reiniciá la compu.

---

## 2. Decirle a Git quién sos

Una sola vez, en la terminal de VS Code (con tus datos):

```
git config --global user.name "Tu nombre"
git config --global user.email "el-mail-de-tu-cuenta@de-github.com"
```

Usá el mismo mail que tu cuenta de GitHub, así los cambios aparecen a tu nombre.

---

## 3. Bajar el proyecto (clonar)

1. En VS Code, abrí la barra lateral **Source Control** (el ícono de las ramitas, o `Ctrl+Shift+G`).
2. Tocá **Clone Repository**.
3. Elegí **Clone from GitHub**. VS Code te va a pedir iniciar sesión en GitHub en el navegador: aceptá.
4. Buscá `fmrepetto/horarios-ferroviarios-ar` y elegilo.
5. Elegí una carpeta donde guardarlo (por ejemplo `Documentos/proyectos`).
6. Cuando pregunte, tocá **Open** para abrir el proyecto.
7. Si aparece el cartel *Do you trust the authors of the files in this folder?*, elegí **Yes, I trust the authors**.

### Extensiones recomendadas

Abajo a la derecha va a aparecer: *This workspace has extension recommendations*. Tocá **Install**. Son estas (también las ves en la barra lateral **Extensions** escribiendo `@recommended`):

| Extensión | Para qué |
| --- | --- |
| Python | ejecutar y revisar los scripts |
| YAML | ayuda al editar `temporada.yml` y los workflows |
| Rainbow CSV | pinta cada columna de `horario.csv` de un color; muy útil al transcribir horarios |
| Live Preview | ver el sitio dentro de VS Code |
| GitHub Actions | ver si pasaron los chequeos automáticos sin salir de VS Code |
| GitHub Pull Requests | crear y revisar pull requests desde VS Code |

---

## 4. Preparar Python para el proyecto

Esto crea un "entorno virtual": una carpeta `.venv` con las librerías del proyecto, separadas del resto de tu compu.

1. `Ctrl+Shift+P` (`Cmd+Shift+P` en Mac) y escribí **Python: Create Environment**.
2. Elegí **Venv** y después la versión de Python que instalaste.
3. Si pregunta por dependencias, marcá `requirements.txt` y aceptá.

Si no preguntó por las dependencias, abrí una terminal nueva (**Terminal > New Terminal**; tiene que aparecer `(.venv)` al principio de la línea) y escribí:

```
pip install -r requirements.txt
```

> **Windows:** si la terminal dice que la ejecución de scripts está deshabilitada, escribí
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, confirmá con `S` y abrí otra terminal.

---

## 5. Tareas del día a día

El proyecto trae tareas listas. Se abren con `Ctrl+Shift+P` > **Tasks: Run Task**:

| Tarea | Qué hace |
| --- | --- |
| **Ver el sitio en http://localhost:8000** | Levanta el sitio. Abrí esa dirección en el navegador. Para frenarlo, tocá el tacho de basura de la terminal. |
| **Generar GTFS (todas las temporadas)** | Regenera los `.zip` de `salida/` a partir de los horarios. También con `Ctrl+Shift+B`. |
| **Verificar temas** | Revisa que los temas de `sitio/temas/` tengan todas las variables. |

Otra forma de ver el sitio: clic derecho sobre `sitio/index.html` > **Show Preview** (Live Preview).

---

## 6. Hacer un cambio y subirlo

La regla del proyecto: **no se trabaja directo sobre `main`**. Cada cambio va en una rama y entra por un *pull request*. Así Cloudflare arma una vista previa y los chequeos automáticos revisan todo antes de publicar.

1. **Crear una rama.** Abajo a la izquierda de VS Code dice `main`. Tocalo > **Create new branch...** > escribí un nombre corto, por ejemplo `horario-2027-28`.
2. **Editar** los archivos que necesites y guardar (`Ctrl+S`).
3. Si cambiaste un horario, corré la tarea **Generar GTFS**.
4. **Commit.** En **Source Control** vas a ver los archivos cambiados. Escribí arriba un mensaje que diga qué hiciste (por ejemplo "Agrega horario de verano 2027/28") y tocá **Commit**. Si pregunta si querés agregar todos los cambios, decí que sí.
5. **Subir.** Tocá **Publish Branch** (la primera vez) o **Sync Changes**.
6. **Pull request.** VS Code ofrece **Create Pull Request**; si no, entrá al repo en github.com y tocá el botón amarillo **Compare & pull request**.
7. En el pull request vas a ver:
   - los **chequeos** (Datos, Sitio): en verde está todo bien; en rojo, entrá en *Details* para ver qué falló;
   - un comentario de **Cloudflare Pages** con el link a la vista previa (una vez configurado, ver [cloudflare-pages.md](cloudflare-pages.md)).
8. Si todo está bien, **Merge pull request**. En un par de minutos el cambio está en el sitio publicado.
9. De vuelta en VS Code, cambiá a `main` (abajo a la izquierda) y tocá **Sync Changes** para traer lo último.

---

## 7. (Opcional) Validar un GTFS en tu compu

GitHub ya valida cada feed solo, así que esto no es necesario. Si querés hacerlo antes de subir:

1. Instalá Java (versión 17 o más nueva) desde https://adoptium.net/ .
2. Bajá el archivo `gtfs-validator-X.Y.Z-cli.jar` de https://github.com/MobilityData/gtfs-validator/releases y guardalo en la carpeta del proyecto (Git lo ignora).
3. En la terminal:
   ```
   java -jar gtfs-validator-X.Y.Z-cli.jar -i salida/roca-mdp-2026-27.zip -o validacion/
   ```
4. Abrí `validacion/report.html` en el navegador.

---

## Problemas frecuentes

| Problema | Solución |
| --- | --- |
| `python` no se reconoce (Windows) | Reinstalá Python marcando *Add python.exe to PATH*. |
| `ModuleNotFoundError: No module named 'yaml'` | No está activo el entorno: abrí una terminal nueva (tiene que decir `(.venv)`) y corré `pip install -r requirements.txt`. |
| El chequeo "Datos" falla con "salida/ no coincide" | Cambiaste un horario y no regeneraste: corré **Generar GTFS**, hacé commit de los `.zip` y subí. |
| Git pide usuario y contraseña | Iniciá sesión en GitHub desde VS Code: ícono de la cuenta (abajo a la izquierda) > *Sign in with GitHub*. |
| "Your branch is behind" o conflicto al sincronizar | Si no sabés qué hacer, no fuerces nada: copiá el mensaje y pedí ayuda. |

# Personalizar estilos y textos

El simulador está pensado para mostrarse en distintos lugares: su propio sitio, dentro de Plataforma14 o insertado en la página de otra organización. Por eso el aspecto no está fijo en el código: sale de un **tema** y de un archivo de **configuración**.

| Quiero cambiar... | Dónde |
| --- | --- |
| Colores, fuentes, esquinas, franja superior | un tema en `sitio/temas/` |
| Título, subtítulo, título de la pestaña, línea de crédito | `sitio/config.js` |
| Qué tema se usa por defecto | `sitio/config.js` (`tema`) |
| Tema, modo claro/oscuro o modo embebido para un caso puntual | la URL (`?tema=`, `?modo=`, `?embebido=1`) |

La diagramación (`sitio/estilos.css`) no hace falta tocarla para cambiar el aspecto.

---

## Opciones por URL

Sirven para probar o para insertar el sitio en otro lado sin cambiar nada del repo. Se pueden combinar con `&`.

| Parámetro | Valores | Efecto |
| --- | --- | --- |
| `tema` | nombre de un archivo de `sitio/temas/` sin `.css` | usa ese tema. Si no existe, vuelve al predeterminado. |
| `modo` | `claro`, `oscuro` | fuerza el modo; sin este parámetro sigue la preferencia del sistema |
| `embebido` | `1` | oculta el encabezado y las notas de fuentes; deja controles, mapa, diagrama y comparación |

Ejemplos:

```
https://<sitio>/?tema=neutro
https://<sitio>/?modo=oscuro
https://<sitio>/?embebido=1&tema=neutro&modo=claro
```

### Insertarlo en otra página

```html
<iframe src="https://<sitio>/?embebido=1&tema=neutro"
        title="Simulador de trenes"
        style="width:100%;height:1400px;border:0" loading="lazy"></iframe>
```

Si el sitio que lo inserta usa citas de fuentes propias, recordá que los datos son CC BY 4.0: hay que mencionar el origen (por ejemplo con la línea de crédito o un texto debajo del iframe).

---

## Crear un tema nuevo

1. Copiá `sitio/temas/plantilla.css` a un archivo nuevo, en minúsculas y sin espacios ni acentos, por ejemplo `sitio/temas/mi-organizacion.css`.
2. Cambiá los valores de las variables (tabla de abajo).
3. Probalo abriendo el sitio con `?tema=mi-organizacion`.
4. Para que sea el de todos los días, en `sitio/config.js` poné `tema: "mi-organizacion"`.
5. Corré la tarea **Verificar temas** (o `python3 scripts/verificar_temas.py`): avisa si te falta alguna variable. GitHub lo revisa también en cada pull request.

### Variables de un tema

| Variable | Qué pinta |
| --- | --- |
| `--fondo` | fondo de la página |
| `--texto` | texto principal, bordes de botones y menús, botón activo |
| `--texto-suave` | textos secundarios, etiquetas, nombres de pueblos en el mapa |
| `--linea` | separadores y grilla del diagrama de marcha |
| `--resaltado-fila` | fila elegida en la tabla de servicios |
| `--mar` | agua en el mapa |
| `--tierra` | tierra en el mapa |
| `--via` | traza del ferrocarril y estaciones |
| `--temporada-a` | trenes de la temporada principal |
| `--temporada-b` | trenes de la temporada con la que se compara |
| `--ahora` | línea de la hora actual, barra de tiempo, foco del teclado |
| `--fuente-texto` | fuente del texto |
| `--fuente-titulos` | fuente de títulos y reloj |
| `--peso-titulos` | grosor de los títulos (400 normal, 700 negrita, 800 extra) |
| `--ancho-titulos` | ancho de la letra de los títulos (`100%` normal; más de 100% si la fuente es variable y lo admite) |
| `--tamano-texto` | tamaño base del texto |
| `--radio` | redondeo de esquinas de botones y menús |
| `--radio-mapa` | redondeo de esquinas del mapa |
| `--borde-controles` | grosor del borde de botones y menús |
| `--franja-superior` | grosor de la franja arriba del título (`0px` para quitarla) |
| `--franja-superior-color` | color de esa franja |

### Modo claro y oscuro

Un color con `light-dark(#ffffff, #111111)` usa el primero en modo claro y el segundo en modo oscuro. Si un tema no tiene modo oscuro (por ejemplo, porque el sitio que lo inserta es siempre claro), usá un solo color y poné `color-scheme: light;` arriba, como en `temas/neutro.css`.

Cuidado con el contraste: `--texto-suave` sobre `--fondo` y los colores de temporada sobre `--tierra` tienen que leerse bien. Podés revisarlo en https://webaim.org/resources/contrastchecker/ (apuntá a 4.5:1 o más).

### Fuentes

Si el tema usa una fuente de Google Fonts, cargala en la primera línea del tema:

```css
@import url("https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap");
```

y después nombrala en `--fuente-texto` / `--fuente-titulos`, siempre con una de respaldo al final (`Inter, system-ui, sans-serif`).

---

## Textos: `sitio/config.js`

```js
window.CONFIG_SITIO = {
  tema: "predeterminado",
  modo: "auto",               // "claro", "oscuro" o "auto"
  titulo: null,               // null = el texto que trae index.html
  subtitulo: null,
  tituloPestana: null,
  credito: "Un proyecto de Mi Organización",
  creditoUrl: "https://mi-organizacion.org",
};
```

---

## Temas incluidos

| Tema | Para qué |
| --- | --- |
| `predeterminado` | el estilo propio del simulador: cartel de estación, blanco y negro con azul Roca y naranja, fuente Archivo |
| `neutro` | sobrio, fuente del sistema, solo modo claro; pensado para insertarlo en sitios ajenos |
| `plantilla` | punto de partida para uno nuevo (no está pensado para usarse tal cual) |

El estilo de **Plataforma14** se va a sumar como `temas/plataforma14.css` cuando se defina (ver [DECISIONES.md](../DECISIONES.md)).

---

## Para la fase 2 (Svelte)

Cuando el sitio pase a Svelte, los temas siguen siendo los mismos archivos CSS con las mismas variables: los componentes van a leer `var(--temporada-a)`, etc. Los colores del mapa de MapLibre y de deck.gl, que no leen CSS directamente, se tomarán de esas variables al cargar la página. Así un tema hecho hoy sigue sirviendo.

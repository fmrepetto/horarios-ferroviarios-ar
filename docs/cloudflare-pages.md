# Publicar el sitio en Cloudflare Pages

Esta guía conecta el repositorio de GitHub con Cloudflare Pages, una sola vez. Desde ese momento:

- cada cambio que entra a `main` se publica solo, en uno o dos minutos;
- cada pull request recibe su propia **vista previa** con un link aparte, para mirar el cambio antes de publicarlo;
- no hay que guardar claves ni contraseñas en GitHub.

Costo: USD 0. El plan gratuito alcanza de sobra para este sitio (500 publicaciones por mes, visitas ilimitadas).

Tiempo estimado: 15 minutos.

> Cloudflare cambia los nombres de los menús cada tanto. Si algún botón no está exactamente como se describe, buscá el que diga algo parecido: el orden de los pasos es el mismo.

---

## 1. Crear la cuenta

1. Entrá a https://dash.cloudflare.com/sign-up .
2. Registrate con mail y contraseña, y confirmá el mail.
3. Si te ofrece agregar un dominio o elegir un plan, podés saltearlo: para Pages no hace falta.

---

## 2. Crear el proyecto de Pages

1. En el panel de Cloudflare, en el menú de la izquierda, entrá a **Workers & Pages** (puede estar dentro de **Compute** o **Build**).
2. Tocá **Create** (o **Create application**).
3. Elegí la pestaña o la opción **Pages**. Si la pantalla te muestra primero "Workers", buscá el link *Looking to deploy Pages? Get started* o similar. **Tiene que ser Pages, no Workers.**
4. Elegí **Import an existing Git repository** (o *Connect to Git*).

---

## 3. Conectar GitHub

1. Elegí **GitHub** y tocá **Connect GitHub**.
2. Se abre GitHub pidiendo instalar la app **Cloudflare Workers and Pages**.
   - En *Repository access* elegí **Only select repositories** y marcá `horarios-ferroviarios-ar`. Así Cloudflare solo ve este repo.
   - Tocá **Install & Authorize**.
3. De vuelta en Cloudflare, elegí la cuenta `fmrepetto` y el repositorio `horarios-ferroviarios-ar`. Tocá **Begin setup**.

---

## 4. Configurar la publicación

Completá así (esta es la parte importante):

| Campo | Valor |
| --- | --- |
| **Project name** | `horarios-ferroviarios` (o el que quieras; define la dirección `https://<nombre>.pages.dev`) |
| **Production branch** | `main` |
| **Framework preset** | `None` |
| **Build command** | *dejalo vacío* |
| **Build output directory** | `sitio` |
| **Root directory** (en *Advanced*) | *dejalo vacío* |
| **Environment variables** | ninguna por ahora |

¿Por qué sin "build command"? En esta fase el sitio es HTML, CSS y JavaScript listos para usar: Cloudflare solo tiene que copiar la carpeta `sitio/`. Cuando llegue la fase 2 (Svelte) esto cambia a `npm run build` y la carpeta pasa a ser `dist`; está anotado en [DECISIONES.md](../DECISIONES.md).

Tocá **Save and Deploy**. En menos de un minuto vas a ver *Success* y el link `https://<nombre>.pages.dev`. Abrilo: ya es el sitio publicado.

> Si el panel no te deja guardar con el *Build command* vacío, escribí `exit 0`.

---

## 5. Vistas previas de los pull requests

Viene activado. Para comprobarlo: en el proyecto, **Settings > Builds & deployments** (o **Builds**) > **Preview branch control** tiene que decir **All non-Production branches**.

Cuando abras un pull request, Cloudflare agrega un comentario y un chequeo con el link a la vista previa, del estilo `https://abc123.horarios-ferroviarios.pages.dev`. Ese link es público pero nadie lo conoce; sirve para mostrar un cambio antes de aprobarlo.

---

## 6. Después de publicar

1. **Anotar la dirección del sitio** en `datos/lineas/roca-mdp/linea.yml` (campo `url_proyecto`), correr **Generar GTFS** y subir el cambio. Así los GTFS citan el sitio.
2. **Agregar el link al repositorio**: en GitHub, en la página del repo, engranaje junto a *About* > campo *Website*.

---

## 7. (Más adelante) Usar un dominio propio

Por ejemplo `trenes.plataforma14.com` o un dominio nuevo. Está pendiente de decidir (ver [DECISIONES.md](../DECISIONES.md)).

1. En el proyecto de Pages: **Custom domains > Set up a custom domain**.
2. Escribí el dominio y seguí las instrucciones. Si el dominio no está en Cloudflare, te va a pedir crear un registro **CNAME** en el proveedor del dominio apuntando a `<nombre>.pages.dev`; eso lo hace quien administra el dominio (por ejemplo, el equipo de Plataforma14).
3. El certificado HTTPS se genera solo.

---

## 8. (Opcional) Estadísticas de visitas

Cloudflare ofrece **Web Analytics** gratis y sin cookies: en el proyecto, **Metrics** (o **Web Analytics**) > **Enable**. No hay que tocar el código.

---

## Insertar el simulador en otro sitio

Una vez publicado, cualquier página puede mostrarlo con un `<iframe>`, usando el modo embebido y el tema que corresponda:

```html
<iframe src="https://<nombre>.pages.dev/?embebido=1&tema=neutro"
        title="Simulador de trenes a Mar del Plata"
        style="width:100%;height:1400px;border:0" loading="lazy"></iframe>
```

Más opciones en [personalizar-estilos.md](personalizar-estilos.md).

---

## Problemas frecuentes

| Problema | Solución |
| --- | --- |
| La publicación falla con "Output directory not found" | Revisá que *Build output directory* sea exactamente `sitio` (sin barra ni espacios). |
| El sitio muestra un 404 | Lo mismo: la carpeta de salida no es `sitio`. Se cambia en **Settings > Builds & deployments > Build configuration** y después **Deployments > Retry deployment**. |
| No aparece el repositorio al conectar GitHub | En GitHub: **Settings > Applications > Cloudflare Workers and Pages > Configure** y agregá el repo. |
| Creé un "Worker" en vez de "Pages" | Borralo (**Settings > Delete**) y volvé al paso 2 eligiendo Pages. |
| Hice merge y el sitio no cambió | Mirá **Deployments** en Cloudflare: si falló, el detalle está en el log. Si salió bien, recargá el navegador con `Ctrl+Shift+R`. |

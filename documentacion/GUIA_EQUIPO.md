# Guía del equipo de Ruta Local

Esta guía es para quienes **actualizan el catálogo** y para la **coordinación**. No hace falta instalar nada ni saber programar: todo se hace desde el navegador, en la página del repositorio en GitHub.

> GitHub está en inglés. En esta guía los botones aparecen **en negrita y con su nombre en inglés**, tal como se ven en la pantalla.

**Sitio público (lo que ven visitantes y aliados):** https://thomast-maker.github.io/Infra-Nube-Proyecto-Estud-IA/
**Repositorio (donde se trabaja):** https://github.com/thomasT-maker/Infra-Nube-Proyecto-Estud-IA

---

## Cómo funciona, en una imagen

```
 Quien actualiza           Revisión automática        Coordinación             Sitio público
 ───────────────           ───────────────────        ────────────             ─────────────
 Propone un cambio   ──▶   Revisa que no rompa  ──▶   Lo aprueba y lo   ──▶    Se publica solo
 (sube o edita              nada (✅ o ❌)              publica (Merge)          y se guarda una
  un archivo)                                                                   copia de la versión
```

- **Nadie puede cambiar el sitio directamente.** Todo cambio es una *propuesta* que la coordinación aprueba.
- **Cada versión queda guardada.** Si algo sale mal, se vuelve a la anterior con un botón (receta 5).
- **El sistema avisa solo** si el sitio publicado no se ve bien (llega un correo).

## Quién hace qué

| Papel | Qué puede hacer | Qué necesita |
|---|---|---|
| Visitantes y aliados | Ver el sitio | Solo la dirección del sitio. Sin cuenta. |
| Quien actualiza | Proponer cambios y pedir que se restaure una versión | Cuenta de GitHub invitada al repositorio |
| Coordinación | Aprobar y publicar los cambios | Cuenta de GitHub con permiso para aprobar |

---

## Antes de empezar (una sola vez)

1. **Crear una cuenta en GitHub** en https://github.com/signup (gratis).
2. Pasarle el **nombre de usuario** a la persona administradora para que les envíe la invitación.
3. **Aceptar la invitación** en https://github.com/notifications (o en el correo que llega).
4. **Activar los avisos:** en el repositorio, botón **Watch** (arriba a la derecha) → **All Activity**. Así llegan por correo las propuestas que esperan aprobación y los avisos de error del sitio.
5. *(Coordinación, opcional)* Instalar la app **GitHub Mobile** para aprobar cambios desde el celular.

---

## Receta 1 · Cambiar un texto del catálogo

Para correcciones pequeñas: un nombre, una descripción, un error de ortografía.

1. En el repositorio, entrar a la carpeta **`docs`** y abrir **`index.html`**.
2. Clic en el **lápiz ✏️** (*Edit this file*), arriba a la derecha del archivo.
3. Buscar el texto (Ctrl+F) y cambiarlo. **Solo el texto entre las etiquetas**: no borrar los símbolos `<` `>`.
4. **Subir el número de versión** que está al final, en el pie: por ejemplo, cambiar `v2.0.0` por `v2.0.1`. Ver [cómo numerar](#cómo-numerar-las-versiones).
5. Clic en **Commit changes…** (botón verde).
6. En la ventana:
   - En *Commit message* escribir qué cambió, por ejemplo: `Corrige el horario del taller de oficios`.
   - Marcar **Create a new branch for this commit and start a pull request**.
   - Clic en **Propose changes**.
7. En la pantalla siguiente, clic en **Create pull request**.

Listo: la propuesta queda esperando a la coordinación. Ir a la [receta 3](#receta-3--aprobar-y-publicar-un-cambio-coordinación) o esperar el aviso.

> 📷 *Captura pendiente: botón del lápiz y ventana "Propose changes".*

## Receta 2 · Reemplazar el catálogo por una versión nueva

Cuando llegan archivos nuevos completos (`index.html` y/o `styles.css`).

1. Revisar que el archivo nuevo tenga **un número de versión nuevo** en el pie (por ejemplo `v2.1.0`). Si no lo tiene, pedirlo a quien preparó el archivo o agregarlo después con la receta 1.
2. En el repositorio, entrar a la carpeta **`docs`**.
3. Clic en **Add file → Upload files**.
4. **Arrastrar** los archivos. Deben llamarse **exactamente** `index.html` y `styles.css`, en minúsculas. GitHub reemplaza los anteriores.
5. En *Commit changes*, escribir qué cambió (por ejemplo `Publica catálogo de diciembre`).
6. Marcar **Create a new branch for this commit and start a pull request** → **Propose changes** → **Create pull request**.

> ⚠️ En `docs/` solo van los archivos del sitio. **Nunca** subir ahí documentos de Word, PDF, ZIP ni nada privado: todo lo que está en `docs/` es público. La revisión automática lo bloquea si pasa.

> 📷 *Captura pendiente: pantalla "Upload files".*

## Receta 3 · Aprobar y publicar un cambio (coordinación)

1. Abrir la propuesta: pestaña **Pull requests** del repositorio → clic en la propuesta (o en el enlace del correo).
2. Mirar el resultado de la **revisión automática**, al final de la página:
   - ✅ **All checks have passed**: se puede seguir.
   - ❌ **Some checks were not successful**: **no aprobar**. Clic en **Details** para ver qué falló, en español, y pedir a quien propuso que lo corrija.
3. Pestaña **Files changed**: ver qué cambia. Lo rojo se quita y lo verde se agrega. Debe cambiar solo lo que se pidió.
4. Clic en **Review changes** → marcar **Approve** → **Submit review**.
5. Volver a la pestaña **Conversation** → **Merge pull request** → **Confirm merge**.

**Qué pasa después, solo:**
- En 1 a 3 minutos el sitio público muestra el cambio.
- El sistema comprueba que el sitio publicado esté bien. Si no, llega un aviso (receta 6).
- Se guarda una copia de respaldo en Google Drive ([receta 4](#receta-4--comprobar-la-copia-de-respaldo-en-drive)).
- Si el pie tiene un número de versión nuevo, esa versión aparece en **Releases** y queda disponible para volver a ella (receta 5).

> Quien propone un cambio **no puede aprobar el suyo**. Siempre lo aprueba otra persona.

> 📷 *Captura pendiente: botones "Approve" y "Merge pull request".*

## Receta 4 · Comprobar la copia de respaldo en Drive

**No hay que subir nada a mano.** Cada vez que se publica un cambio, el sistema guarda una copia en Google Drive, fuera de GitHub, por si GitHub falla. Solo hay que comprobar que llegó (coordinación, después de cada publicación):

1. Pestaña **Actions** → a la izquierda, **Respaldo en Drive** → la ejecución más reciente debe tener ✅.
2. En Google Drive, abrir la carpeta **`Respaldos-Actions`**: debe aparecer un archivo nuevo `respaldo_….zip` con la fecha y la hora de la publicación.

**Si la ejecución salió ❌ o el archivo no está en Drive:**
1. En el repositorio, a la derecha, clic en **Releases** → abrir la versión más reciente.
2. En **Assets**, descargar `respaldo_vX.Y.Z.zip`.
3. Subir ese ZIP a mano a la carpeta `Respaldos-Actions` de Drive. No hace falta descomprimirlo.
4. Avisar a la persona administradora para que revise el respaldo automático.

> 📷 *Captura pendiente: ejecución de "Respaldo en Drive" en verde y la carpeta de Drive con el ZIP.*

## Receta 5 · Volver a una versión anterior (si algo salió mal)

**Úsenla cuando** el sitio muestra algo incorrecto, se ve sin colores o desapareció contenido.

1. Ver qué versiones hay: en **Releases** aparece la lista (por ejemplo `v2.0.0`, `v1.0.0`). Elegir **la última que estaba bien**.
2. Pestaña **Actions** → a la izquierda, **Restaurar versión** → botón **Run workflow** (a la derecha).
3. Llenar:
   - **Versión a la que se quiere volver:** por ejemplo `v2.0.0`.
   - **Motivo:** qué pasó, por ejemplo `El catálogo se publicó sin estilos`.
4. Clic en el botón verde **Run workflow**.
5. Esperar 1 minuto y abrir la ejecución que aparece. El resumen dice:
   - ✅ que se creó una propuesta, con su enlace, o
   - ❌ que la versión no existe, junto con la lista de versiones correctas para volver a intentarlo.
6. **La coordinación** aprueba y publica esa propuesta igual que en la [receta 3](#receta-3--aprobar-y-publicar-un-cambio-coordinación).
7. En unos minutos el sitio vuelve a la versión elegida. Si se había abierto un aviso de error, se cierra solo y anota cuánto tiempo estuvo mal el sitio.

**Otra forma, si se sabe qué cambio causó el error:** abrir esa propuesta (pestaña **Pull requests → Closed**) → botón **Revert** → **Create pull request** → la coordinación la aprueba.

> 📷 *Captura pendiente: formulario "Run workflow" de Restaurar versión.*

## Receta 6 · Si llega un aviso de "Sitio publicado con problemas"

El sistema revisa el sitio después de cada cambio y todos los días a las 8:00. Si algo no está bien, abre un aviso (*issue*) con ese título y envía un correo.

1. Abrir el sitio en una **ventana privada** (Ctrl+Shift+N) y mirar qué se ve.
2. Si de verdad está mal, aplicar la [receta 5](#receta-5--volver-a-una-versión-anterior-si-algo-salió-mal).
3. Si se ve bien, esperar 10 minutos: a veces el sitio tarda en actualizarse. El sistema vuelve a revisar y cierra el aviso solo cuando todo está bien.

---

## Cómo numerar las versiones

El número del pie tiene tres partes: **v2.1.0**.

| Qué cambió | Qué número subir | Ejemplo |
|---|---|---|
| Una corrección pequeña de texto | El último | `v2.1.0` → `v2.1.1` |
| Contenido nuevo (una experiencia, una sección) | El del medio, y el último vuelve a 0 | `v2.1.1` → `v2.2.0` |
| Un catálogo completamente nuevo | El primero, y los demás vuelven a 0 | `v2.2.0` → `v3.0.0` |

**Nunca repetir un número que ya existe.** Si se repite, la versión no se guarda y el sistema avisa en Actions.

## Qué significa cada palabra

| Palabra en pantalla | Qué es |
|---|---|
| **Pull request** (propuesta) | Un cambio que espera aprobación antes de publicarse |
| **Approve** | Aprobar la propuesta |
| **Merge** | Publicar la propuesta ya aprobada |
| **Checks** ✅ ❌ | La revisión automática de la propuesta |
| **Actions** | La pestaña donde corren las tareas automáticas (revisar, publicar, restaurar) |
| **Releases** | La lista de versiones guardadas, cada una con su copia de respaldo |
| **Issue** | Un aviso o tarea pendiente. El sistema los usa para avisar de errores en el sitio |

## Si algo no funciona

| Qué pasa | Qué hacer |
|---|---|
| No aparece el lápiz ✏️ ni **Add file** | La invitación no se ha aceptado. Revisar https://github.com/notifications |
| La revisión automática sale ❌ | **Details** → leer el mensaje → corregir en la misma propuesta (abrir el archivo desde la pestaña *Files changed* → *Edit file*) |
| No aparece el botón **Approve** | Nadie puede aprobar su propia propuesta: debe hacerlo otra persona |
| El sitio sigue mostrando lo anterior | Esperar 10 minutos y abrirlo en ventana privada |
| **Respaldo en Drive** sale ❌ en Actions | Subir a mano el ZIP de **Releases** ([receta 4](#receta-4--comprobar-la-copia-de-respaldo-en-drive)) y avisar a la persona administradora |
| No se encuentra la versión al restaurar | Mirar la lista en **Releases** y escribirla igual (por ejemplo `v2.0.0`) |
| GitHub no funciona | Avisar a la persona administradora: tiene la copia de Drive y el [procedimiento técnico](PROCEDIMIENTOS.md#45-si-github-falla-por-completo) |

---

*Para el equipo técnico: el detalle de la configuración y los comandos está en [PROCEDIMIENTOS.md](PROCEDIMIENTOS.md) y [PERMISOS.md](PERMISOS.md).*

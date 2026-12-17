---
name: publicacion-wordpress
description: Subir un post a WordPress mediante la API REST con contraseñas de aplicación - credenciales, script scripts/wp_publish.py, categorías, etiquetas, metadatos SEO y verificación. La usa el Agente Publicador WordPress.
---

# Publicación en WordPress (API REST)

## Credenciales (una sola vez)
1. En WordPress: **Usuarios → Perfil → Contraseñas de aplicación** → crea una llamada «Orquesta de contenidos». El usuario debe tener rol Editor o Autor.
2. Exporta las variables en el entorno (nunca en archivos del repositorio):
   - `WP_URL` (p. ej. `https://miweb.com`)
   - `WP_USER`
   - `WP_APP_PASSWORD`

## Script
```bash
python3 scripts/wp_publish.py contenido/<slug> --dry-run      # muestra lo que enviaría
python3 scripts/wp_publish.py contenido/<slug>                # crea/actualiza como borrador
python3 scripts/wp_publish.py contenido/<slug> --status publish  # solo con permiso explícito
```
El script:
- Lee `05-post.html` y `04-meta.json`.
- Busca o crea la categoría y las etiquetas.
- Si ya existe `05-publicacion.json` con un ID, **actualiza** ese post en lugar de duplicarlo.
- Envía title, slug, excerpt, content, status y los campos de Yoast (`_yoast_wpseo_title`, `_yoast_wpseo_metadesc`, `_yoast_wpseo_focuskw`) y Rank Math (`rank_math_title`, `rank_math_description`, `rank_math_focus_keyword`). Estos campos solo se guardan si el plugin los expone en la API REST; si no, el script lo avisa para rellenarlos a mano.
- Guarda `05-publicacion.json` con ID, enlace y enlace de edición.

## Verificación tras subir
- Abre el enlace de vista previa (o pide al usuario que lo haga) y revisa: título, encabezados, tablas, FAQ desplegable, enlaces.
- Comprueba que el slug final coincide con el de `04-meta.json` (WordPress añade `-2` si ya existe).

## Errores comunes
| Código | Causa |
|---|---|
| 401 | Usuario o contraseña de aplicación incorrectos, o el hosting elimina la cabecera Authorization |
| 403 | El rol del usuario no permite publicar |
| 404 en /wp-json | Enlaces permanentes «simples»: actívalos en Ajustes → Enlaces permanentes |
| Bloqueo de red | El entorno no permite el host de la web: hay que añadirlo a los hosts permitidos |

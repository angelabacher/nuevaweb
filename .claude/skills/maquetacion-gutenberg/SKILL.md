---
name: maquetacion-gutenberg
description: Convertir un artículo en Markdown a HTML con bloques del editor de WordPress (Gutenberg) - encabezados, listas, tablas, citas, FAQ, resumen y JSON-LD. La usa el Agente Publicador WordPress.
---

# Maquetación en bloques de Gutenberg

Convierte `04-final.md` en `05-post.html`. **No incluyas el H1**: WordPress lo genera desde el título del post.

## Equivalencias
| Markdown | Bloque |
|---|---|
| Párrafo | `<!-- wp:paragraph --><p>…</p><!-- /wp:paragraph -->` |
| `## H2` | `<!-- wp:heading --><h2 class="wp-block-heading" id="ancla">…</h2><!-- /wp:heading -->` |
| `### H3` | `<!-- wp:heading {"level":3} --><h3 class="wp-block-heading">…</h3><!-- /wp:heading -->` |
| Lista | `<!-- wp:list --><ul class="wp-block-list"><!-- wp:list-item --><li>…</li><!-- /wp:list-item --></ul><!-- /wp:list -->` (numerada: `{"ordered":true}` y `<ol>`) |
| Tabla | `<!-- wp:table --><figure class="wp-block-table"><table>…</table></figure><!-- /wp:table -->` |
| Cita | `<!-- wp:quote --><blockquote class="wp-block-quote"><!-- wp:paragraph --><p>…</p><!-- /wp:paragraph --></blockquote><!-- /wp:quote -->` |
| Separador | `<!-- wp:separator --><hr class="wp-block-separator has-alpha-channel-opacity"/><!-- /wp:separator -->` |

## Componentes especiales
- **«En resumen»**: grupo con fondo suave:
  `<!-- wp:group {"className":"resumen-clave"} --><div class="wp-block-group resumen-clave">` + H2/lista + `</div><!-- /wp:group -->`
- **Preguntas frecuentes**: cada pregunta como bloque `details` (desplegable nativo):
  `<!-- wp:details --><details class="wp-block-details"><summary>¿Pregunta?</summary><!-- wp:paragraph --><p>Respuesta</p><!-- /wp:paragraph --></details><!-- /wp:details -->`
- **Imágenes propuestas**: deja un comentario `<!-- IMAGEN: descripción | alt -->` en su sitio para que se añadan desde la biblioteca de medios.
- **JSON-LD**: al final, en un bloque HTML:
  `<!-- wp:html --><script type="application/ld+json">…</script><!-- /wp:html -->` (sustituye `{{WP_URL}}`). Omítelo si el tema/plugin SEO ya lo inyecta.

## Reglas
- Convierte `[fuente: URL]` en enlaces `<a href="URL" target="_blank" rel="noopener">texto ancla</a>` integrados en la frase.
- Enlaces internos sin `target="_blank"`.
- Escapa `&`, `<` y `>` en el texto. Añade `id` de ancla a los H2 si el artículo supera 1.500 palabras (para tabla de contenidos).
- Comprueba que todos los bloques abiertos están cerrados.

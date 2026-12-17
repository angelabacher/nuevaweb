---
name: optimizacion-seo-onpage
description: Optimización SEO on-page de un artículo - title, meta description, slug, encabezados, enlazado, imágenes y metadatos (04-meta.json). La usa el Agente Experto SEO/GEO/AEO.
---

# SEO on-page

## Elementos
| Elemento | Regla |
|---|---|
| **Title (SEO)** | 50–60 caracteres, keyword al principio, beneficio o diferenciador; distinto del H1 si aporta CTR |
| **Meta description** | 140–155 caracteres, responde a la intención, incluye la keyword y una llamada a la acción |
| **Slug** | 3–5 palabras, sin tildes, sin stopwords, sin año salvo que sea esencial |
| **H1** | Único, con keyword |
| **H2/H3** | Jerarquía correcta, sin saltos; al menos un H2 con variante de la keyword |
| **Primeras 100 palabras** | Keyword principal y respuesta directa |
| **Enlaces internos** | 3–5 con anchor descriptivo (no «aquí») hacia contenido propio relacionado |
| **Enlaces externos** | Fuentes de autoridad; las fuentes `[fuente: URL]` se convierten en enlaces en el texto |
| **Imágenes** | Propón 1 destacada + 1 cada ~400 palabras: descripción, alt (descriptivo, sin relleno de keywords) y nombre de archivo |
| **Canibalización** | Busca con Grep en `contenido/` piezas con la misma keyword principal |

## Formato de `04-meta.json`
```json
{
  "title_seo": "",
  "h1": "",
  "meta_description": "",
  "slug": "",
  "keyword_principal": "",
  "keywords_secundarias": [],
  "categoria": "",
  "etiquetas": [],
  "extracto": "",
  "imagen_destacada": {"descripcion": "", "alt": "", "archivo": ""},
  "enlaces_internos": [{"anchor": "", "url": ""}],
  "autor": "",
  "fecha_revision": "AAAA-MM-DD"
}
```

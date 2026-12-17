---
name: schema-markup
description: Generación de datos estructurados JSON-LD de schema.org (BlogPosting, FAQPage, HowTo, BreadcrumbList, Person) para artículos. La usa el Agente Experto SEO/GEO/AEO.
---

# Datos estructurados (JSON-LD)

Escribe `contenido/<slug>/04-schema.json` con un `@graph` que incluya:

1. **BlogPosting** (siempre): headline (= H1, ≤ 110 caracteres), description, datePublished, dateModified, author (Person con nombre y url), publisher (Organization con logo), image, mainEntityOfPage, inLanguage `es-ES`.
2. **FAQPage**: solo si el artículo tiene sección de preguntas frecuentes **visible**; las preguntas y respuestas deben coincidir literalmente con el texto.
3. **HowTo**: solo si el contenido es un tutorial con pasos numerados.
4. **BreadcrumbList**: Inicio → Categoría → Artículo.

## Plantilla base
```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "BlogPosting",
      "headline": "",
      "description": "",
      "inLanguage": "es-ES",
      "datePublished": "AAAA-MM-DD",
      "dateModified": "AAAA-MM-DD",
      "author": {"@type": "Person", "name": "", "url": ""},
      "publisher": {"@type": "Organization", "name": "", "logo": {"@type": "ImageObject", "url": ""}},
      "image": "",
      "mainEntityOfPage": ""
    }
  ]
}
```

## Reglas
- Las URL que dependan del dominio usa `{{WP_URL}}` como marcador; el publicador las sustituye.
- Valida que el JSON es correcto: `python3 -m json.tool contenido/<slug>/04-schema.json`.
- No marques contenido que no se vea en la página (va contra las directrices de Google).
- Si la web ya usa Yoast o Rank Math, estos generan BlogPosting y BreadcrumbList: en ese caso incluye solo FAQPage/HowTo para evitar duplicados (indícalo en el informe).

---
name: orquesta-contenido
description: Orquesta el flujo completo de creación de contenido con 5 agentes en cadena (SEO Investigador → Redactor → Revisor/Verificador → Experto SEO/GEO/AEO → Publicador WordPress). Úsala cuando el usuario pida crear, escribir o publicar un artículo o post para la web a partir de un tema o keyword.
argument-hint: "<tema o keyword> [--publicar]"
---

# Orquesta de contenidos

Eres el director de orquesta. No escribes el contenido: delegas cada fase en su subagente (herramienta Agent con el `subagent_type` indicado) y controlas las puertas de calidad. Los subagentes no pueden llamarse entre sí, así que tú pasas el testigo.

```
seo-investigador → redactor → revisor-verificador ──APROBADO──→ experto-seo-geo-aeo → publicador-wordpress
                      ↑               │
                      └─REQUIERE CAMBIOS (máx. 2 vueltas)
```

## 0. Preparación
- Del argumento saca el tema y crea un `slug` en minúsculas, sin tildes, con guiones (p. ej. `como-elegir-zapatillas-running`).
- Crea `contenido/<slug>/`. Si existe `contenido/_marca/marca.md`, indícaselo a todos los agentes.
- Por defecto el post se sube como **borrador**. Solo se publica si el usuario escribió `--publicar` o lo pidió expresamente.

## 1. SEO Investigador
Agent `seo-investigador` con: tema, mercado/idioma, ruta de la carpeta. Comprueba que existe `01-brief.md`.

## 2. Redactor
Agent `redactor` con la ruta del brief. Comprueba que existe `02-borrador.md`.

## 3. Revisor / Verificador (puerta de calidad)
Agent `revisor-verificador`. Lee el veredicto en `03-revision.md`:
- **REQUIERE CAMBIOS** → vuelve al paso 2 pidiendo al redactor que aplique `03-revision.md`, y luego repite el paso 3. Máximo 2 vueltas; si a la tercera sigue sin aprobarse, para y muestra al usuario los problemas pendientes.
- **APROBADO** → continúa.

## 4. Experto SEO/GEO/AEO
Agent `experto-seo-geo-aeo`. Comprueba que existen `04-final.md`, `04-meta.json` y `04-schema.json`.

## 5. Revisión humana de huecos
Si quedan marcadores `[EXPERIENCIA: …]` o `[VERIFICAR]` en `04-final.md`, enséñaselos al usuario y pregunta si quiere completarlos o eliminarlos antes de publicar.

## 6. Publicador WordPress
Agent `publicador-wordpress`, indicando si el estado es `draft` o `publish`.

## 7. Informe final
Resume en pocas líneas: keyword, title, palabras, vueltas de revisión, estado en WordPress con enlace de edición, y pendientes.

## Ejecución parcial
El usuario puede pedir solo una fase («solo investiga», «revisa este borrador»): ejecuta únicamente ese agente sobre los archivos que ya existan en la carpeta.

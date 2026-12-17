# Orquesta de agentes de contenido

Este proyecto genera contenido de calidad y lo publica en WordPress mediante 5 subagentes en cadena.

```
1. seo-investigador  →  2. redactor  →  3. revisor-verificador  →  4. experto-seo-geo-aeo  →  5. publicador-wordpress
                             ↑                    │
                             └── REQUIERE CAMBIOS ┘ (máx. 2 vueltas)
```

- Para un artículo completo usa la skill `/orquesta-contenido <tema>` (añade `--publicar` para publicar en vez de dejar borrador).
- Agentes: `.claude/agents/`. Skills: `.claude/skills/`. Script de publicación: `scripts/wp_publish.py`.
- Cada artículo vive en `contenido/<slug>/` y cada agente deja allí su entregable numerado (01-brief, 02-borrador, 03-revision, 04-final/meta/schema, 05-post/publicacion).
- Identidad de marca: `contenido/_marca/marca.md` (plantilla en `marca.ejemplo.md`).
- Por defecto, todo se sube a WordPress como **borrador**. Nunca guardes credenciales en el repositorio: se usan `WP_URL`, `WP_USER` y `WP_APP_PASSWORD` del entorno.

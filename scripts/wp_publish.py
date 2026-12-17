#!/usr/bin/env python3
"""Sube un artículo de la orquesta de contenidos a WordPress (API REST).

Uso:
    python3 scripts/wp_publish.py contenido/<slug> [--status draft|publish|pending] [--dry-run]

Necesita las variables de entorno WP_URL, WP_USER y WP_APP_PASSWORD.
Solo usa la biblioteca estándar de Python.
"""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


def api(method, base, path, auth, data=None, params=None):
    url = f"{base}/wp-json/wp/v2/{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, method=method)
    req.add_header("Authorization", f"Basic {auth}")
    req.add_header("Content-Type", "application/json")
    req.add_header("User-Agent", "orquesta-contenido/1.0")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit(f"Error {e.code} en {method} {path}: {e.read().decode()[:500]}")
    except urllib.error.URLError as e:
        sys.exit(f"No se pudo conectar con {base}: {e.reason}")


def term_id(base, auth, taxonomy, name):
    found = api("GET", base, taxonomy, auth, params={"search": name, "per_page": 100})
    for t in found:
        if t["name"].strip().lower() == name.strip().lower():
            return t["id"]
    return api("POST", base, taxonomy, auth, data={"name": name})["id"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("carpeta", type=Path)
    p.add_argument("--status", default="draft", choices=["draft", "pending", "publish"])
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()

    html_path, meta_path = a.carpeta / "05-post.html", a.carpeta / "04-meta.json"
    for f in (html_path, meta_path):
        if not f.exists():
            sys.exit(f"Falta {f}")
    content = html_path.read_text(encoding="utf-8")
    meta = json.loads(meta_path.read_text(encoding="utf-8"))

    pendientes = [m for m in ("[VERIFICAR]", "[EXPERIENCIA", "[fuente:") if m in content]
    if pendientes:
        sys.exit(f"El HTML aún contiene marcadores sin resolver: {pendientes}. No se publica.")

    base = os.environ.get("WP_URL", "").rstrip("/")
    content = content.replace("{{WP_URL}}", base or "{{WP_URL}}")

    seo = {
        "_yoast_wpseo_title": meta.get("title_seo", ""),
        "_yoast_wpseo_metadesc": meta.get("meta_description", ""),
        "_yoast_wpseo_focuskw": meta.get("keyword_principal", ""),
        "rank_math_title": meta.get("title_seo", ""),
        "rank_math_description": meta.get("meta_description", ""),
        "rank_math_focus_keyword": meta.get("keyword_principal", ""),
    }
    post = {
        "title": meta.get("h1") or meta.get("title_seo"),
        "slug": meta.get("slug"),
        "excerpt": meta.get("extracto") or meta.get("meta_description", ""),
        "content": content,
        "status": a.status,
    }

    pub_path = a.carpeta / "05-publicacion.json"
    existing_id = json.loads(pub_path.read_text())["id"] if pub_path.exists() else None

    if a.dry_run:
        print(json.dumps({**post, "content": f"<{len(content)} caracteres>",
                          "categoria": meta.get("categoria"), "etiquetas": meta.get("etiquetas"),
                          "meta_seo": seo, "accion": f"actualizar {existing_id}" if existing_id else "crear"},
                         ensure_ascii=False, indent=2))
        return

    user, pwd = os.environ.get("WP_USER"), os.environ.get("WP_APP_PASSWORD")
    if not (base and user and pwd):
        sys.exit("Faltan WP_URL, WP_USER o WP_APP_PASSWORD en el entorno.")
    auth = base64.b64encode(f"{user}:{pwd}".encode()).decode()

    if meta.get("categoria"):
        post["categories"] = [term_id(base, auth, "categories", meta["categoria"])]
    if meta.get("etiquetas"):
        post["tags"] = [term_id(base, auth, "tags", t) for t in meta["etiquetas"]]

    path = f"posts/{existing_id}" if existing_id else "posts"
    res = api("POST", base, path, auth, data={**post, "meta": seo})
    meta_guardada = res.get("meta") or {}
    if not any(meta_guardada.get(k) for k in seo):
        print("Aviso: el title y la meta description SEO no se guardaron por la API "
              "(Yoast/Rank Math no los exponen). Rellénalos a mano en el editor.")

    out = {"id": res["id"], "status": res["status"], "link": res["link"],
           "edit_link": f"{base}/wp-admin/post.php?post={res['id']}&action=edit",
           "slug": res["slug"]}
    pub_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if res["slug"] != meta.get("slug"):
        print(f"Aviso: WordPress cambió el slug a '{res['slug']}' (ya existía otro).")


if __name__ == "__main__":
    main()

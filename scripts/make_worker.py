#!/usr/bin/env python3
"""Generate worker.js embedding README.md / index.html / data.json.

Deployed to Cloudflare Workers (dsh.olandev.com) by GitHub Actions
via wrangler; see .github/workflows/update.yml.
"""
import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent


def main() -> None:
    html = (BASE / "index.html").read_text(encoding="utf-8")
    md = (BASE / "README.md").read_text(encoding="utf-8")
    data = (BASE / "data.json").read_text(encoding="utf-8")
    files = {
        "/": [html, "text/html; charset=utf-8"],
        "/index.html": [html, "text/html; charset=utf-8"],
        "/downloads.md": [md, "text/markdown; charset=utf-8"],
        "/README.md": [md, "text/markdown; charset=utf-8"],
        "/data.json": [data, "application/json; charset=utf-8"],
    }
    code = (
        f"const FILES = {json.dumps(files, ensure_ascii=False)};\n"
        "export default {\n"
        "  async fetch(request) {\n"
        "    const path = new URL(request.url).pathname;\n"
        "    const f = FILES[path];\n"
        "    if (!f) return new Response('not found', {status: 404});\n"
        "    return new Response(f[0], {headers: {\n"
        "      'content-type': f[1],\n"
        "      'cache-control': 'public, max-age=300',\n"
        "    }});\n"
        "  }\n"
        "};\n"
    )
    (BASE / "worker.js").write_text(code, encoding="utf-8")
    print(f"worker.js: {len(code)} bytes")


if __name__ == "__main__":
    main()

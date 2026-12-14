"""Writes sw.js with the list of every file the site needs offline.

Run after adding pages, pictures or icons:  python3 scripts/build_offline.py
The icon agent workflow runs it too, so new product icons are included.
"""
import hashlib, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
pats = ["*.html", "manifest.webmanifest", "products.xlsx", "assets/**/*", "icons/*.svg", "vendor/**/*"]
files = sorted({str(p.relative_to(ROOT)) for pat in pats for p in ROOT.glob(pat) if p.is_file()})
h = hashlib.sha1()
for f in files:
    h.update(f.encode()); h.update((ROOT / f).read_bytes())
version = h.hexdigest()[:10]
tpl = (ROOT / "scripts" / "sw.template.js").read_text()
(ROOT / "sw.js").write_text(tpl.replace("__VERSION__", version).replace("__FILES__", json.dumps(["./"] + files, indent=1)))
print(f"sw.js: {len(files)} files, version {version}")

"""Helpers for the product icon agent.

  python3 scripts/icon_tools.py missing   # list products in products.xlsx with no icons/<slug>.svg
  python3 scripts/icon_tools.py check     # validate every SVG in icons/ (safe, well-formed, right size)
"""
import os, pathlib, re, sys
import xml.etree.ElementTree as ET
from openpyxl import load_workbook

ROOT = pathlib.Path(__file__).resolve().parent.parent
ICONS = ROOT / "icons"
NS = "{http://www.w3.org/2000/svg}"
BANNED = {"script", "foreignObject", "image", "iframe", "use", "a", "animate", "set", "animateTransform", "animateMotion"}


def slug(name):
    """Must match slugOf() in index.html."""
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def products():
    wb = load_workbook(ROOT / "products.xlsx", read_only=True, data_only=True)
    ws = wb["Products"] if "Products" in wb.sheetnames else wb.worksheets[0]
    rows = ws.iter_rows(values_only=True)
    head = [str(h or "").strip().lower() for h in next(rows)]

    def col(start):
        return next((i for i, h in enumerate(head) if h.startswith(start)), None)

    ci = {k: col(k) for k in ("product", "pack", "category", "colour", "image")}
    for r in rows:
        name = str(r[ci["product"]] or "").strip() if ci["product"] is not None else ""
        if not name:
            continue
        get = lambda k: str(r[ci[k]] or "").strip() if ci[k] is not None and ci[k] < len(r) else ""
        yield {"name": name, "slug": slug(name), "pack": get("pack"), "category": get("category"), "colour": get("colour"), "image": get("image")}


def missing():
    out, seen = [], set()
    for p in products():
        if p["slug"] in seen or p["image"] or (ICONS / f"{p['slug']}.svg").exists():
            continue
        seen.add(p["slug"])
        out.append(p)
    lines = [f"- {p['name']} | pack: {p['pack'] or '-'} | category: {p['category'] or '-'} | "
             f"colour hint: {p['colour'] or '-'} | save as: icons/{p['slug']}.svg" for p in out]
    (ROOT / "missing_icons.txt").write_text("\n".join(lines) + ("\n" if lines else ""))
    print("\n".join(lines) if lines else "All products have icons.")
    gh = os.environ.get("GITHUB_OUTPUT")
    if gh:
        with open(gh, "a") as f:
            f.write(f"count={len(out)}\n")


def check():
    bad = []
    for f in sorted(ICONS.glob("*.svg")):
        why = []
        if f.stat().st_size > 20_000:
            why.append("larger than 20 KB")
        try:
            root = ET.parse(f).getroot()
        except ET.ParseError as e:
            bad.append(f"{f.name}: not valid XML ({e})")
            continue
        if root.tag != NS + "svg":
            why.append("root element is not <svg> with the SVG namespace")
        if root.get("viewBox") != "0 0 80 80":
            why.append('viewBox must be "0 0 80 80"')
        for el in root.iter():
            tag = el.tag.replace(NS, "")
            if tag in BANNED:
                why.append(f"<{tag}> is not allowed")
            for k, v in el.attrib.items():
                if k.lower().startswith("on"):
                    why.append(f"event attribute {k} is not allowed")
                if "href" in k.lower() or re.search(r"url\(\s*['\"]?(https?:|//|data:)", v, re.I):
                    why.append(f"external reference in {k} is not allowed")
        if why:
            bad.append(f"{f.name}: " + "; ".join(sorted(set(why))))
    if bad:
        print("Icon check failed:\n" + "\n".join(bad))
        sys.exit(1)
    print(f"All {len(list(ICONS.glob('*.svg')))} icons are valid.")


if __name__ == "__main__":
    {"missing": missing, "check": check}[sys.argv[1] if len(sys.argv) > 1 else "missing"]()

"""Draws the starter set of product icons into icons/<slug>.svg.

Run once by hand. New products are drawn by the icon agent workflow
(.github/workflows/product-icons.yml), following ICON_GUIDE.md.
"""
import pathlib, re

OUT = pathlib.Path(__file__).resolve().parent.parent / "icons"
SHADOW = '<ellipse cx="40" cy="73" rx="26" ry="4" fill="#000" opacity=".15"/>'

def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")

def label(x, y, w, h, text_color, text):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#fff"/>'
            f'<text x="{x + w/2}" y="{y + h/2 + 3}" font-family="Arial,sans-serif" font-size="8" '
            f'font-weight="700" text-anchor="middle" fill="{text_color}">{text}</text>')

def packet(color, label_svg, top="#fff"):
    return (f'<path d="M22 14 L58 14 L60 70 L20 70Z" fill="{color}"/>'
            f'<path d="M40 14 L58 14 L60 70 L40 70Z" fill="#000" opacity=".1"/>'
            f'<path d="M22 14 L58 14 L58 20 L22 20Z" fill="{top}" opacity=".5"/>'
            f'<path d="M22 14 l3 -3 l3 3 l3 -3 l3 3 l3 -3 l3 3 l3 -3 l3 3 l3 -3 l3 3 l3 -3 l3 3" fill="none" stroke="{color}" stroke-width="2"/>'
            + label_svg)

I = {}

I["Sona Masoori Rice"] = (
    '<path d="M20 28 Q18 16 28 14 L52 14 Q62 16 60 28 L64 66 Q64 70 60 70 L20 70 Q16 70 16 66Z" fill="#efe3c2"/>'
    '<path d="M40 14 L52 14 Q62 16 60 28 L64 66 Q64 70 60 70 L40 70Z" fill="#000" opacity=".08"/>'
    '<path d="M26 14 Q40 24 54 14" stroke="#8c6a35" stroke-width="2.5" fill="none"/>'
    + label(25, 40, 30, 12, "#2d6a4f", "RICE") +
    ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="1.2" fill="#fff" transform="rotate({r} {x} {y})"/>'
            for x, y, r in [(30, 60, 20), (38, 62, -30), (46, 59, 40), (52, 63, -10), (34, 57, 60)]))

I["Toor Dal"] = (
    '<path d="M14 46 Q40 40 66 46 Q64 66 40 68 Q16 66 14 46Z" fill="#c1440e"/>'
    '<path d="M40 43 Q66 46 66 46 Q64 66 40 68Z" fill="#000" opacity=".15"/>'
    '<ellipse cx="40" cy="46" rx="26" ry="6" fill="#f4b41a"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#f7c948" stroke="#d99a0b" stroke-width=".8"/>'
              for x, y in [(30, 42), (37, 39), (44, 41), (51, 40), (34, 46), (46, 46), (40, 44)]))

I["Moong Dal"] = (
    '<path d="M14 46 Q40 40 66 46 Q64 66 40 68 Q16 66 14 46Z" fill="#8d6e63"/>'
    '<path d="M40 43 Q66 46 66 46 Q64 66 40 68Z" fill="#000" opacity=".15"/>'
    '<ellipse cx="40" cy="46" rx="26" ry="6" fill="#6a994e"/>'
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="3.4" ry="2.4" fill="#90be6d" stroke="#4f772d" stroke-width=".8"/>'
              for x, y in [(29, 42), (36, 39), (44, 40), (51, 42), (33, 46), (47, 46), (40, 44)]))

I["Kabuli Chana"] = (
    '<path d="M14 46 Q40 40 66 46 Q64 66 40 68 Q16 66 14 46Z" fill="#3a5a40"/>'
    '<path d="M40 43 Q66 46 66 46 Q64 66 40 68Z" fill="#000" opacity=".15"/>'
    '<ellipse cx="40" cy="46" rx="26" ry="6" fill="#d4a373"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#e9c46a" stroke="#b5835a" stroke-width="1"/>'
              f'<path d="M{x-2} {y-3} q2 3 0 6" stroke="#b5835a" stroke-width=".8" fill="none"/>'
              for x, y in [(30, 40), (40, 37), (50, 40), (35, 45), (46, 45)]))

I["Wheat Atta"] = (
    '<path d="M20 22 Q18 14 28 13 L52 13 Q62 14 60 22 L63 66 Q63 70 59 70 L21 70 Q17 70 17 66Z" fill="#f6e7c8"/>'
    '<path d="M40 13 L52 13 Q62 14 60 22 L63 66 Q63 70 59 70 L40 70Z" fill="#000" opacity=".07"/>'
    '<rect x="17" y="52" width="46" height="8" fill="#e76f51"/>'
    '<path d="M40 48 L40 24" stroke="#c9a227" stroke-width="2"/>'
    + ''.join(f'<ellipse cx="{40 + s*4}" cy="{y}" rx="3" ry="1.8" fill="#d4a017" transform="rotate({s*-35} {40 + s*4} {y})"/>'
              for y in (28, 34, 40) for s in (-1, 1)) +
    '<ellipse cx="40" cy="23" rx="1.8" ry="3" fill="#d4a017"/>'
    '<text x="40" y="66.5" font-family="Arial,sans-serif" font-size="7" font-weight="700" text-anchor="middle" fill="#fff">ATTA</text>')

I["Sugar"] = (
    packet("#48cae4", "")
    + ''.join(f'<rect x="{x}" y="{y}" width="11" height="11" rx="1.5" fill="#fff" stroke="#90e0ef" stroke-width="1"/>'
              f'<path d="M{x} {y} l3 -3 h11 l-3 3Z" fill="#e8f7fb"/><path d="M{x+11} {y} l3 -3 v11 l-3 3Z" fill="#cdeff6"/>'
              for x, y in [(27, 46), (40, 46), (33, 34)]))

I["Potato Chips"] = (
    '<path d="M20 12 Q40 18 60 12 L62 68 Q40 74 18 68Z" fill="#ffbe0b"/>'
    '<path d="M40 15 Q50 15 60 12 L62 68 Q51 72 40 71Z" fill="#000" opacity=".1"/>'
    '<path d="M20 12 Q40 18 60 12 L60 18 Q40 24 20 18Z" fill="#e63946"/>'
    '<path d="M26 44 Q40 30 54 42 Q48 58 34 58 Q26 54 26 44Z" fill="#ffe8a3" stroke="#d99a0b" stroke-width="1.2"/>'
    '<circle cx="35" cy="46" r="1.2" fill="#d99a0b"/><circle cx="44" cy="50" r="1.2" fill="#d99a0b"/><circle cx="46" cy="42" r="1" fill="#d99a0b"/>')

I["Cream Biscuits"] = (
    '<rect x="14" y="34" width="52" height="30" rx="4" fill="#d62828"/>'
    '<rect x="40" y="34" width="26" height="30" rx="4" fill="#000" opacity=".12"/>'
    + ''.join(f'<g transform="translate({x} 22)"><rect x="0" y="0" width="22" height="7" rx="3.5" fill="#c68b59"/>'
              f'<rect x="1" y="7" width="20" height="4" fill="#fff8e7"/><rect x="0" y="11" width="22" height="7" rx="3.5" fill="#b87333"/>'
              f'<circle cx="6" cy="3.5" r="1" fill="#8b5a2b"/><circle cx="16" cy="3.5" r="1" fill="#8b5a2b"/></g>'
              for x in (16, 42)) +
    '<text x="40" y="53" font-family="Arial,sans-serif" font-size="8" font-weight="700" text-anchor="middle" fill="#fff">BISCUITS</text>')

I["Namkeen Mixture"] = (
    '<path d="M14 44 Q40 38 66 44 Q64 66 40 68 Q16 66 14 44Z" fill="#457b9d"/>'
    '<path d="M40 41 L66 44 Q64 66 40 68Z" fill="#000" opacity=".15"/>'
    '<ellipse cx="40" cy="44" rx="26" ry="6" fill="#f4a261"/>'
    '<path d="M24 41 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0 q4 -4 8 0" stroke="#e9c46a" stroke-width="2.5" fill="none"/>'
    '<circle cx="31" cy="38" r="2.4" fill="#e76f51"/><circle cx="47" cy="37" r="2.4" fill="#e76f51"/>'
    '<ellipse cx="39" cy="36" rx="3" ry="2" fill="#f2cc8f"/><path d="M52 40 l4 -3" stroke="#2a9d8f" stroke-width="2"/>')

I["Chocolate Bar"] = (
    '<g transform="rotate(-12 40 44)">'
    '<rect x="14" y="30" width="52" height="28" rx="3" fill="#5c3317"/>'
    + ''.join(f'<rect x="{x}" y="{y}" width="11" height="11" rx="1.5" fill="#7b4a2b"/>' for x in (17, 29, 41, 53) for y in (32, 45) if x < 50 or y == 32) +
    '<path d="M40 44 L66 44 L66 58 L40 58Z" fill="#b5179e"/>'
    '<text x="53" y="54" font-family="Arial,sans-serif" font-size="7" font-weight="700" text-anchor="middle" fill="#fff">CHOCO</text></g>')

I["Instant Noodles"] = (
    '<path d="M16 40 L64 40 L58 68 L22 68Z" fill="#f77f00"/>'
    '<path d="M40 40 L64 40 L58 68 L40 68Z" fill="#000" opacity=".12"/>'
    '<ellipse cx="40" cy="40" rx="24" ry="6" fill="#ffd166"/>'
    '<path d="M22 40 q3 -5 6 0 q3 -5 6 0 q3 -5 6 0 q3 -5 6 0 q3 -5 6 0 q3 -5 6 0" stroke="#e9a43b" stroke-width="1.6" fill="none"/>'
    '<path d="M44 12 L50 40 M52 12 L54 40" stroke="#7a4b2a" stroke-width="2.4" stroke-linecap="round"/>'
    '<path d="M38 26 q4 6 0 12" stroke="#ffd166" stroke-width="2" fill="none"/>'
    '<text x="40" y="58" font-family="Arial,sans-serif" font-size="7" font-weight="700" text-anchor="middle" fill="#fff">NOODLES</text>')

I["Toned Milk"] = (
    '<path d="M24 22 L56 22 L60 66 Q60 70 56 70 L24 70 Q20 70 20 66Z" fill="#f1faff"/>'
    '<path d="M40 22 L56 22 L60 66 Q60 70 56 70 L40 70Z" fill="#000" opacity=".06"/>'
    '<path d="M24 22 L32 12 L48 12 L56 22Z" fill="#dbefff"/>'
    '<path d="M20 44 Q30 40 40 44 Q50 48 60 44 L60 66 Q60 70 56 70 L24 70 Q20 70 20 66Z" fill="#1d70d1"/>'
    '<text x="40" y="60" font-family="Arial,sans-serif" font-size="9" font-weight="700" text-anchor="middle" fill="#fff">MILK</text>'
    '<path d="M30 28 Q34 34 30 38" stroke="#1d70d1" stroke-width="2" fill="none"/>')

I["Curd"] = (
    '<path d="M18 34 L62 34 L57 68 L23 68Z" fill="#fff"/>'
    '<path d="M40 34 L62 34 L57 68 L40 68Z" fill="#000" opacity=".07"/>'
    '<path d="M18 34 L62 34 L57 68 L23 68Z" fill="none" stroke="#b8c6db" stroke-width="1.5"/>'
    '<ellipse cx="40" cy="34" rx="22" ry="6" fill="#fbfbf5" stroke="#b8c6db" stroke-width="1.5"/>'
    '<path d="M27 33 Q34 27 40 32 Q46 27 53 33" fill="#fff" stroke="#e5e5dc" stroke-width="1.2"/>'
    '<rect x="25" y="46" width="30" height="12" rx="2" fill="#2a9d8f"/>'
    '<text x="40" y="55" font-family="Arial,sans-serif" font-size="8" font-weight="700" text-anchor="middle" fill="#fff">CURD</text>')

I["Butter"] = (
    '<path d="M12 50 L30 40 L68 46 L50 58Z" fill="#fff3b0"/>'
    '<path d="M12 50 L50 58 L50 68 L12 60Z" fill="#ffd60a"/>'
    '<path d="M50 58 L68 46 L68 56 L50 68Z" fill="#e0b700"/>'
    '<path d="M22 49 L34 43 L56 46" stroke="#ffe066" stroke-width="2" fill="none"/>'
    '<path d="M44 30 L64 40 L58 44 L38 34Z" fill="#adb5bd"/><path d="M38 34 L58 44 L56 46 L36 36Z" fill="#6c757d"/>'
    '<text x="31" y="63" font-family="Arial,sans-serif" font-size="7" font-weight="700" text-anchor="middle" fill="#7a5c00" transform="skewY(12) translate(0 -6)">BUTTER</text>')

I["Orange Juice"] = (
    '<rect x="26" y="8" width="16" height="7" rx="2" fill="#2a9d8f"/>'
    '<path d="M26 15 L42 15 L42 22 Q52 26 52 36 L52 66 Q52 70 48 70 L20 70 Q16 70 16 66 L16 36 Q16 26 26 22Z" fill="#fb8500"/>'
    '<path d="M34 15 L42 15 L42 22 Q52 26 52 36 L52 66 Q52 70 48 70 L34 70Z" fill="#000" opacity=".12"/>'
    '<rect x="20" y="28" width="4" height="34" rx="2" fill="#fff" opacity=".35"/>'
    '<circle cx="56" cy="58" r="12" fill="#ff9f1c"/><circle cx="56" cy="58" r="9" fill="#ffbf69"/>'
    + ''.join(f'<path d="M56 58 L{56 + 8*c} {58 + 8*s}" stroke="#ff9f1c" stroke-width="1"/>' for c, s in [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, -.7), (.7, -.7), (-.7, .7)]) +
    '<path d="M58 46 q4 -4 8 -2 q-4 4 -8 2Z" fill="#2a9d8f"/>')

I["Tea Powder"] = (
    '<rect x="14" y="20" width="32" height="48" rx="3" fill="#2a9d8f"/>'
    '<rect x="30" y="20" width="16" height="48" fill="#000" opacity=".12"/>'
    '<path d="M14 20 L20 13 L52 13 L46 20Z" fill="#52b69a"/><path d="M46 20 L52 13 L52 61 L46 68Z" fill="#1e6f66"/>'
    '<text x="30" y="56" font-family="Arial,sans-serif" font-size="8" font-weight="700" text-anchor="middle" fill="#fff">TEA</text>'
    '<path d="M24 40 Q30 28 38 34 Q34 44 24 40Z" fill="#b7e4c7"/>'
    '<path d="M46 52 L70 52 L67 68 Q58 72 49 68Z" fill="#fff" stroke="#c9ada7" stroke-width="1.5"/>'
    '<path d="M70 56 q6 1 4 6 q-2 3 -5 2" stroke="#c9ada7" stroke-width="2" fill="none"/>'
    '<ellipse cx="58" cy="53" rx="11" ry="2.5" fill="#9c6644"/>'
    '<path d="M54 46 q3 -4 0 -7 M60 46 q3 -4 0 -7" stroke="#adb5bd" stroke-width="1.5" fill="none"/>')

I["Bath Soap"] = (
    '<rect x="14" y="40" width="44" height="24" rx="12" fill="#f72585"/>'
    '<rect x="14" y="52" width="44" height="12" rx="6" fill="#000" opacity=".12"/>'
    '<rect x="22" y="44" width="20" height="5" rx="2.5" fill="#fff" opacity=".45"/>'
    '<circle cx="54" cy="30" r="8" fill="#e0f7ff" stroke="#9bd4f5" stroke-width="1.2"/>'
    '<circle cx="64" cy="44" r="5" fill="#e0f7ff" stroke="#9bd4f5" stroke-width="1.2"/>'
    '<circle cx="42" cy="26" r="4" fill="#e0f7ff" stroke="#9bd4f5" stroke-width="1.2"/>'
    '<circle cx="52" cy="27" r="2" fill="#fff"/>')

I["Toothpaste"] = (
    '<path d="M10 52 L50 40 L54 52 L14 64Z" fill="#fff" stroke="#adb5bd" stroke-width="1.2"/>'
    '<path d="M10 52 L50 40 L52 46 L12 58Z" fill="#e63946"/>'
    '<rect x="50" y="42" width="8" height="10" rx="1.5" fill="#1d3557" transform="rotate(-16 54 47)"/>'
    '<path d="M24 22 L66 12" stroke="#4cc9f0" stroke-width="5" stroke-linecap="round"/>'
    '<rect x="20" y="13" width="16" height="7" rx="2" fill="#fff" stroke="#adb5bd" transform="rotate(-13 28 17)"/>'
    + ''.join(f'<path d="M{x} {y} l0 -6" stroke="#adb5bd" stroke-width="1.4" transform="rotate(-13 28 17)"/>' for x, y in [(22, 13), (25, 13), (28, 13), (31, 13), (34, 13)]))

I["Shampoo"] = (
    '<rect x="34" y="6" width="12" height="10" rx="2" fill="#3c096c"/>'
    '<path d="M30 16 L50 16 Q58 20 58 30 L56 66 Q56 70 52 70 L28 70 Q24 70 24 66 L22 30 Q22 20 30 16Z" fill="#9d4edd"/>'
    '<path d="M40 16 L50 16 Q58 20 58 30 L56 66 Q56 70 52 70 L40 70Z" fill="#000" opacity=".12"/>'
    '<rect x="27" y="26" width="4" height="36" rx="2" fill="#fff" opacity=".35"/>'
    + label(29, 38, 22, 12, "#7209b7", "HAIR") +
    '<path d="M33 56 q7 -6 14 0" stroke="#e0aaff" stroke-width="2" fill="none"/>')

I["Hand Wash"] = (
    '<path d="M38 8 L56 8 L56 13 L44 13 L44 18" stroke="#495057" stroke-width="3" fill="none" stroke-linejoin="round"/>'
    '<rect x="36" y="18" width="10" height="8" rx="1.5" fill="#495057"/>'
    '<path d="M28 26 L54 26 Q58 26 58 32 L58 66 Q58 70 54 70 L28 70 Q24 70 24 66 L24 32 Q24 26 28 26Z" fill="#06d6a0"/>'
    '<path d="M41 26 L54 26 Q58 26 58 32 L58 66 Q58 70 54 70 L41 70Z" fill="#000" opacity=".12"/>'
    + label(28, 42, 26, 12, "#05866a", "WASH") +
    '<circle cx="18" cy="30" r="5" fill="#e0f7ff" stroke="#9bd4f5"/><circle cx="14" cy="42" r="3" fill="#e0f7ff" stroke="#9bd4f5"/>')

I["Dish Wash Bar"] = (
    '<rect x="10" y="42" width="34" height="22" rx="4" fill="#80ed99"/>'
    '<rect x="10" y="54" width="34" height="10" rx="4" fill="#000" opacity=".12"/>'
    '<rect x="16" y="46" width="22" height="8" rx="2" fill="#fff"/>'
    '<text x="27" y="52.5" font-family="Arial,sans-serif" font-size="6" font-weight="700" text-anchor="middle" fill="#2d6a4f">DISH</text>'
    '<rect x="44" y="36" width="26" height="12" rx="3" fill="#ffd60a"/><rect x="44" y="46" width="26" height="12" rx="3" fill="#2d6a4f"/>'
    '<circle cx="30" cy="34" r="5" fill="#e0f7ff" stroke="#9bd4f5"/><circle cx="40" cy="28" r="3" fill="#e0f7ff" stroke="#9bd4f5"/>')

I["Detergent Powder"] = (
    '<rect x="16" y="20" width="38" height="48" rx="3" fill="#4361ee"/>'
    '<rect x="35" y="20" width="19" height="48" fill="#000" opacity=".12"/>'
    '<path d="M16 20 L24 12 L62 12 L54 20Z" fill="#7b8ff7"/><path d="M54 20 L62 12 L62 60 L54 68Z" fill="#2f45b8"/>'
    '<circle cx="35" cy="40" r="11" fill="#fff"/><circle cx="35" cy="40" r="8" fill="#ffd60a"/>'
    '<path d="M29 40 q3 -4 6 0 q3 4 6 0" stroke="#e63946" stroke-width="2" fill="none"/>'
    '<text x="35" y="62" font-family="Arial,sans-serif" font-size="7" font-weight="700" text-anchor="middle" fill="#fff">WASH</text>')

I["Floor Cleaner"] = (
    '<path d="M30 8 L44 8 L44 14 L50 14 L50 18 L30 18Z" fill="#e63946"/>'
    '<path d="M28 18 L52 18 L52 26 Q60 30 60 40 L58 66 Q58 70 54 70 L26 70 Q22 70 22 66 L20 40 Q20 30 28 26Z" fill="#3a86ff"/>'
    '<path d="M40 18 L52 18 L52 26 Q60 30 60 40 L58 66 Q58 70 54 70 L40 70Z" fill="#000" opacity=".12"/>'
    '<rect x="25" y="32" width="4" height="30" rx="2" fill="#fff" opacity=".35"/>'
    + label(28, 42, 24, 13, "#1d4ed8", "FLOOR") +
    '<path d="M30 60 L50 60" stroke="#bde0fe" stroke-width="3" stroke-linecap="round"/>')

I["Bananas"] = (
    ''.join(f'<path d="M30 22 Q{14 + i*6} {44 + i*2} {34 + i*8} {66 - i*3} Q{38 + i*7} {60 - i*3} {33 + i*2} 24Z" fill="{c}" stroke="#c9a000" stroke-width="1"/>'
            for i, c in enumerate(["#ffd60a", "#ffe14d", "#ffd60a", "#ffc300"])) +
    '<rect x="28" y="14" width="7" height="12" rx="2" fill="#6b4f1d"/>'
    '<path d="M42 64 l5 2 M58 57 l4 3" stroke="#6b4f1d" stroke-width="2.5" stroke-linecap="round"/>')

I["Apples"] = (
    '<path d="M40 26 Q28 18 18 28 Q10 40 18 56 Q26 70 40 64 Q54 70 62 56 Q70 40 62 28 Q52 18 40 26Z" fill="#d62828"/>'
    '<path d="M40 26 Q52 18 62 28 Q70 40 62 56 Q54 70 40 64Z" fill="#000" opacity=".12"/>'
    '<path d="M40 26 Q41 18 44 12" stroke="#6b4f1d" stroke-width="3" stroke-linecap="round" fill="none"/>'
    '<path d="M43 18 Q52 8 60 14 Q52 22 43 18Z" fill="#52b788"/>'
    '<ellipse cx="26" cy="36" rx="4" ry="7" fill="#fff" opacity=".4" transform="rotate(20 26 36)"/>')

I["Tomatoes"] = (
    '<circle cx="40" cy="46" r="24" fill="#ef233c"/>'
    '<path d="M40 22 A24 24 0 0 1 40 70Z" fill="#000" opacity=".12"/>'
    '<path d="M40 24 L46 18 L44 26 L54 24 L46 30 L50 36 L40 31 L30 36 L34 30 L26 24 L36 26 L34 18Z" fill="#2d6a4f"/>'
    '<path d="M40 24 L40 16" stroke="#2d6a4f" stroke-width="3" stroke-linecap="round"/>'
    '<ellipse cx="29" cy="44" rx="4" ry="7" fill="#fff" opacity=".35" transform="rotate(20 29 44)"/>')

I["Onions"] = (
    '<path d="M40 18 Q46 30 58 40 Q66 56 52 66 Q40 72 28 66 Q14 56 22 40 Q34 30 40 18Z" fill="#9d4edd"/>'
    '<path d="M40 18 Q46 30 58 40 Q66 56 52 66 Q46 69 40 70Z" fill="#000" opacity=".14"/>'
    '<path d="M40 22 Q32 40 34 66 M40 22 Q48 40 46 66" stroke="#c77dff" stroke-width="1.5" fill="none"/>'
    '<path d="M40 18 L38 8 M40 18 L44 9" stroke="#6a994e" stroke-width="2.5" stroke-linecap="round"/>'
    '<path d="M36 70 l-2 4 M40 70 l0 5 M44 70 l2 4" stroke="#c9ada7" stroke-width="1.5" stroke-linecap="round"/>')

def main():
    OUT.mkdir(exist_ok=True)
    for name, body in I.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" role="img" aria-label="{name}">'
               f'<title>{name}</title>{SHADOW}{body}</svg>\n')
        (OUT / f"{slug(name)}.svg").write_text(svg)
    print(f"wrote {len(I)} icons to {OUT}")

if __name__ == "__main__":
    main()

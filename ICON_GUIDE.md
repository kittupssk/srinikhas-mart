# Product icon guide

Every product in `products.xlsx` has a picture in `icons/<slug>.svg`. The slug is the product name in lowercase, with every run of characters other than letters and digits replaced by `-`. For example, "Toor Dal" becomes `icons/toor-dal.svg` and "Mango Pickle (Spicy)" becomes `icons/mango-pickle-spicy.svg`.

If a product has no icon, the website shows a plain packet shape instead, so nothing breaks.

## Style (match the existing icons in `icons/`)

- One standalone SVG file: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" role="img" aria-label="NAME"><title>NAME</title> ... </svg>`
- Start with the ground shadow: `<ellipse cx="40" cy="73" rx="26" ry="4" fill="#000" opacity=".15"/>`
- Draw the product as it looks on an Indian kirana shelf: a recognisable pack, bottle, bowl or fruit, filling about 50 to 60 units of the 80-unit box and sitting on the shadow.
- Flat, cheerful colours. Light comes from the left: add a darker right half with a `#000` overlay at opacity .1 to .15, and an optional white highlight at opacity .3 to .5.
- A short label in capitals on a white or contrasting panel is welcome (for example RICE or MILK). Use `font-family="Arial,sans-serif"`, size 6 to 9, weight 700. No brand names or logos.
- Loose foods (dal, chana, namkeen) sit in a bowl. Fruits and vegetables are drawn on their own.
- If the sheet's Colour column has a value, use it as the main colour.

## Not allowed

`<script>`, `<image>`, `<use>`, `<a>`, `<foreignObject>`, animation elements, event attributes (`onload` and so on), links to any outside file or font, and files over 20 KB.

Run `python3 scripts/icon_tools.py check` to verify these rules.

# Streamline (Choose Comfort)

Static site, no build step needed to deploy. Upload this folder as-is to Cloudflare Pages (build command: none, output directory: `/`).

## Change product names, prices, descriptions
1. Edit the `PRODUCTS` list in `tools/build.py`.
2. Run `python3 tools/build.py` (needs `pip install pillow`). It regenerates `index.html`.

## Folders
- `assets/img` product photos (WebP, cleaned and cropped) + `hero.webp` + `og.jpg`
- `assets/css/style.css`, `assets/js/main.js`
- `tools/` generator and page template
- `_headers` caching rules for Cloudflare Pages, `robots.txt`, `sitemap.xml`

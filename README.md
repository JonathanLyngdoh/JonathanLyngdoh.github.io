# Jonathan Lyngdoh — Portfolio

A personal portfolio built with plain HTML, CSS, and JavaScript for GitHub Pages.

## Run locally

Open `index.html` in a browser, or serve this directory with any static file server.

To preview the WorkTrack screenshot correctly, use the included zero-dependency
server so `.webp` is served as `image/webp`:

```bash
python serve.py
```

Then open http://127.0.0.1:8000/. Some servers (including
`python -m http.server` on Windows) send `.webp` as
`application/octet-stream`, which makes the full-size screenshot download
instead of opening in a browser tab.

## Customize

- Update the copy and links in `index.html`.
- Replace `profile.jpg` to use a different portrait.
- Adjust the design tokens and responsive styles in `styles.css`.
- Scroll reveals, portrait parallax, orbit details, and the reading progress bar are built in plain JavaScript and CSS.
- Motion is reduced or removed when the visitor requests reduced motion.

## Deploy

Publish the repository root from the `main` branch in the repository's GitHub Pages settings.

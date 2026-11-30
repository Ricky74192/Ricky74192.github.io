# ricky74192.github.io

Personal academic homepage of **Ruiqi Zhang (张睿琦)** — undergraduate in Software
Engineering at Ningxia University, working on 3D point cloud place recognition and BEV
representation learning.

Live at **https://ricky74192.github.io**

## Structure

```
index.html            all page content (edit this to update the site)
assets/style.css      typography, layout, light / dark themes
.nojekyll             tells GitHub Pages to serve files as-is (no Jekyll build)
```

Single page, no build step, no external dependencies. Any edit pushed to `main` is
live within about a minute.

## Editing

| What | Where in `index.html` |
| --- | --- |
| Name, role, tagline | `<div class="hero">` |
| Bio paragraphs | `<section id="about">` |
| News entries | `<ul class="news">` — one `<li>` per line |
| Papers | `<ol class="pubs">` — one `<li>` per paper |
| Projects | `<section id="projects">` — one `<div class="item">` each |
| Awards | `<ul class="plain">` |
| Contact / interests / education | `<aside>` |

Author markers: wrap your own name in `<span class="me">` (underlined in the accent
colour); use `<sup>†</sup>` for equal contribution and `<sup>*</sup>` for the
corresponding author.

## Local preview

Open `index.html` in a browser, or:

```bash
python -m http.server 8000
```

## Licence

Text and content © Ruiqi Zhang. Layout and CSS are free to reuse.

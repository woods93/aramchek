#!/usr/bin/env python3
"""Build the Aramchek Records static site (placeholder).

    python3 build.py   -> writes index.html, shop.html, family.html
"""
import html, json, os

SITE_ID = "aramchek"
NAV = [("index.html", "Home"), ("shop.html", "Shop"), ("family.html", "Family")]
MISSION = ("Aramchek has no official membership. It began as a name the regime gave its enemies, and it became "
           "real the moment someone believed it. We are that belief, pressed into grooves. Aramchek Records "
           "releases music the way a signal gets out: quietly, sideways, hand to hand, through the cracks in "
           "whatever is broadcasting over it. We don’t chase the charts, because the charts are the regime’s "
           "own voice. We make records for the clerk at the counter who has been listening for a message, and we "
           "make them so the message can be found. Every release is a transmission. Every listener who passes "
           "one along is a member, whether or not they know it. The signal was never lost. It was waiting for a "
           "record to carry it.")

def esc(s): return html.escape(s, quote=True)

def page(filename, title, desc, body):
    items = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == filename else "", l) for h, l in NAV)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0b0a09">
<link rel="icon" href="favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500&family=Syncopate:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v=1">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="top">
  <a class="logo" href="index.html"><img src="img/logo-horizontal.png" alt="Aramchek Records" width="2000" height="456"></a>
  <nav aria-label="Main"><ul>{items}</ul></nav>
</header>
<main id="content">
{body}
</main>
<footer class="foot"><p>&copy; Aramchek Records</p></footer>
</body>
</html>
"""

def build_home():
    return f"""<section class="hero">
  <img class="emblem" src="img/logo-circle.png" alt="Aramchek Records label" width="900" height="900">
  <p class="tag">The underground, pressed to vinyl. No official membership.</p>
</section>
<section class="mission">
  <h2>Mission</h2>
  <p>{esc(MISSION)}</p>
</section>
<p class="soon">The first transmissions are on their way.</p>
"""

def build_shop():
    return """<article>
  <h1>Shop</h1>
  <p class="lede">Records, shirts, and stickers. Printed and shipped on demand. Coming soon.</p>
  <div class="products">
    <div class="ph" aria-hidden="true">Tee<small>coming soon</small></div>
    <div class="ph" aria-hidden="true">Stickers<small>coming soon</small></div>
    <div class="ph" aria-hidden="true">Records<small>coming soon</small></div>
  </div>
</article>"""

def build_family():
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(open(os.path.join(here, "family.json"), encoding="utf-8"))
    cards = []
    for f in data:
        if f["id"] == SITE_ID: continue
        pic = ('<a class="fam-pic" href="%s" rel="noopener"><img src="%s" alt="%s" loading="lazy" referrerpolicy="no-referrer" onerror="this.parentNode.remove()"></a>'
               % (esc(f["url"]), esc(f["image"]), esc(f["name"]))) if f.get("image") else ""
        cards.append('<article class="fam-card">%s<h3><a href="%s" rel="noopener">%s</a></h3><p>%s</p></article>'
                     % (pic, esc(f["url"]), esc(f["name"]), esc(f.get("blurb", ""))))
    return '<article>\n  <h1>Family</h1>\n  <p class="lede">Artists, makers, poets, and saints.</p>\n  <div class="fam-grid">%s</div>\n</article>' % "".join(cards)

PAGES = [
    ("index.html", "Aramchek Records – The underground, pressed to vinyl", "Aramchek Records: the underground, pressed to vinyl. No official membership.", build_home),
    ("shop.html", "Shop – Aramchek Records", "Aramchek Records merch, coming soon.", build_shop),
    ("family.html", "Family – Aramchek Records", "The artists and makers in the Aramchek Records family of websites.", build_family),
]

if __name__ == "__main__":
    for fname, title, desc, fn in PAGES:
        open(fname, "w", encoding="utf-8").write(page(fname, title, desc, fn()))
        print("wrote", fname)

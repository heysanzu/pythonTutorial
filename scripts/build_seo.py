#!/usr/bin/env python3
"""Generate crawlable lesson pages, the sitemap, robots.txt, 404 page and the service worker version.

The website itself is a single page app with #/ routes, which search engines cannot index.
Every lesson therefore also gets a real static page under docs/learn/.
Only the standard library is used so this runs on GitHub Actions without installing anything.
"""
import hashlib
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = "https://heysanzu.github.io/pythonTutorial/"
SITE_NAME = "Python Tutorial"
HOME_TITLE = "Python Tutorial: Zero to Hero | Basics to Machine Learning, Online Python IDE"
HOME_DESCRIPTION = (
    "Free Python tutorial from basics to machine learning with 130+ lessons, an online Python IDE, "
    "flowcharts, interview and viva questions and a new practice program every day."
)
IMAGE = SITE + "assets/og-image.png"
AUTHOR = {"@type": "Person", "name": "heysanzu", "url": "https://github.com/heysanzu"}

BLURBS = {
    "interview-questions": "{title} with clear answers and code examples, to prepare for Python interviews.",
    "viva-questions": "{title}: short questions and answers for Python viva voce exams.",
    "flowcharts": "Flowchart, algorithm and Python code for {lower}.",
    "design": "{title} explained with diagrams and Python code examples.",
    "cheat-sheets": "{title} with examples you can copy.",
}


def esc(text):
    return html.escape(text, quote=True)


# ---------- markdown ----------

def inline(text):
    spans = []

    def keep(match):
        spans.append("<code>" + html.escape(match.group(1), quote=False) + "</code>")
        return "\x00" + str(len(spans) - 1) + "\x00"

    out = re.sub(r"`([^`]+)`", keep, text)
    out = html.escape(out, quote=False)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" rel="noopener">\1</a>', out)
    return re.sub(r"\x00(\d+)\x00", lambda m: spans[int(m.group(1))], out)


def code_block(source, lang):
    lines = "".join('<span class="ln">' + html.escape(line, quote=False) + "</span>" for line in source.split("\n"))
    return '<pre class="code" data-lang="' + lang + '">' + lines + "</pre>"


def split_row(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def markdown_to_html(source):
    lines = source.replace("\r", "").split("\n")
    out, i = [], 0
    list_pattern = re.compile(r"^\s*([-*]|\d+\.)\s+")

    while i < len(lines):
        line = lines[i]

        if line.startswith("```"):
            lang = line[3:].strip().lower()
            body = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                body.append(lines[i])
                i += 1
            i += 1
            text = "\n".join(body)
            if lang == "mermaid":
                out.append('<div class="diagram"><pre class="mermaid">' + html.escape(text, quote=False) + "</pre></div>")
            else:
                out.append(code_block(text, "python" if lang in ("", "python", "py") else "text"))
            continue

        heading = re.match(r"^(#{1,4})\s+(.*)$", line)
        if heading:
            level = len(heading.group(1))
            out.append("<h%d>%s</h%d>" % (level, inline(heading.group(2)), level))
            i += 1
            continue

        next_line = lines[i + 1] if i + 1 < len(lines) else ""
        if line.strip().startswith("|") and re.match(r"^\s*\|?[\s:|-]+\|[\s:|-]*$", next_line):
            head = split_row(line)
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            th = "".join("<th>" + inline(c) + "</th>" for c in head)
            body = "".join("<tr>" + "".join("<td>" + inline(c) + "</td>" for c in row) + "</tr>" for row in rows)
            out.append('<div class="table-wrap"><table><thead><tr>' + th + "</tr></thead><tbody>" + body + "</tbody></table></div>")
            continue

        match = list_pattern.match(line)
        if match:
            tag = "ol" if match.group(1)[0].isdigit() else "ul"
            items = []
            while i < len(lines) and list_pattern.match(lines[i]):
                items.append(list_pattern.sub("", lines[i], count=1))
                i += 1
            out.append("<%s>%s</%s>" % (tag, "".join("<li>" + inline(t) + "</li>" for t in items), tag))
            continue

        if not line.strip():
            i += 1
            continue

        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|```|\s*([-*]|\d+\.)\s|\s*\|)", lines[i]):
            para.append(lines[i])
            i += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>")

    return "\n".join(out)


# ---------- text helpers ----------

def plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", text).strip()


def first_paragraph(markdown):
    paragraph, in_code = [], False
    for line in markdown.splitlines()[1:]:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if not stripped:
            if paragraph:
                break
            continue
        if stripped.startswith(("- ", "* ", "#", "|", ">")) or re.match(r"\d+\.\s", stripped):
            if paragraph:
                break
            continue
        paragraph.append(stripped)
    return plain(" ".join(paragraph))


def shorten(text, limit=158):
    if len(text) <= limit:
        return text
    return text[: limit - 3].rsplit(" ", 1)[0].rstrip(".,;:") + "..."


def describe(topic):
    kind = topic["section"][3:]
    title = topic["title"]
    lead = re.sub(r"^Problem:\s*", "", first_paragraph(topic["readme"]))

    if kind in ("interview-questions", "viva-questions"):
        text = BLURBS[kind].format(title=title, lower=title.lower())
    elif kind in BLURBS:
        text = BLURBS[kind].format(title=title, lower=title.lower()) + " " + lead
    elif kind == "practice":
        text = "%s: %s Includes the approach and runnable Python code." % (title, lead)
    else:
        text = lead

    if len(text) < 80:
        suffix = " Learn it step by step with explanations and runnable Python code."
        text = text + suffix if text.lower().startswith(title.lower()) else "%s: %s%s" % (title, text, suffix)
    return shorten(text)


def page_title(topic):
    long_form = "%s - %s | %s" % (topic["title"], topic["section_title"], SITE_NAME)
    short_form = "%s | %s" % (topic["title"], SITE_NAME)
    if topic["section_title"].lower() in topic["title"].lower() or len(long_form) > 62:
        return short_form
    return long_form


# ---------- html pieces ----------

def json_ld(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def head(root, title, description, url, kind="website", ld=None, extra=""):
    return "\n".join([
        '<meta charset="UTF-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>%s</title>" % esc(title),
        '<meta name="description" content="%s">' % esc(description),
        '<link rel="canonical" href="%s">' % esc(url),
        '<meta name="robots" content="index, follow, max-image-preview:large">',
        '<meta name="author" content="@heysanzu">',
        '<meta name="theme-color" id="themeColor" content="#ffffff">',
        '<link rel="manifest" href="%smanifest.webmanifest">' % root,
        '<link rel="icon" type="image/png" sizes="32x32" href="%sassets/favicon-32.png">' % root,
        '<link rel="icon" type="image/png" sizes="192x192" href="%sassets/icon-192.png">' % root,
        '<link rel="apple-touch-icon" href="%sassets/apple-touch-icon.png">' % root,
        '<link rel="preload" href="%sfonts/comic_sans_regular.ttf" as="font" type="font/ttf" crossorigin>' % root,
        '<meta property="og:type" content="%s">' % kind,
        '<meta property="og:site_name" content="%s">' % SITE_NAME,
        '<meta property="og:title" content="%s">' % esc(title),
        '<meta property="og:description" content="%s">' % esc(description),
        '<meta property="og:url" content="%s">' % esc(url),
        '<meta property="og:image" content="%s">' % IMAGE,
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="Python Tutorial: Zero to Hero by @heysanzu">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title" content="%s">' % esc(title),
        '<meta name="twitter:description" content="%s">' % esc(description),
        '<meta name="twitter:image" content="%s">' % IMAGE,
        '<link rel="stylesheet" href="%scss/style.css">' % root,
        json_ld(ld) if ld else "",
        extra,
    ])


def header(root):
    return f"""<header class="topbar">
    <a class="brand" href="{root}">
      <img src="{root}assets/icon-192.png" alt="" width="28" height="28">
      <span>pythonTutorial</span>
    </a>
    <nav class="top-actions">
      <a class="icon-btn" href="{root}learn/" aria-label="All lessons" data-icon="book"></a>
      <a class="icon-btn" href="{root}ide/" aria-label="Python IDE" data-icon="terminal"></a>
      <a class="icon-btn" href="https://github.com/heysanzu" target="_blank" rel="noopener" aria-label="GitHub profile @heysanzu" data-icon="github"></a>
      <button class="icon-btn" id="installBtn" data-install type="button" hidden aria-label="Install app" data-icon="download"></button>
      <button class="icon-btn" id="themeBtn" type="button" aria-label="Switch theme"></button>
    </nav>
  </header>"""


def footer():
    return """<footer class="footer">
    <span>Made by <a href="https://github.com/heysanzu" target="_blank" rel="noopener">@heysanzu</a></span>
    <a href="https://github.com/heysanzu/pythonTutorial" target="_blank" rel="noopener">Source on GitHub</a>
  </footer>"""


def scripts(root):
    names = ["icons", "markdown", "highlight", "diagrams", "static-page", "pwa"]
    return "\n  ".join('<script src="%sjs/%s.js"></script>' % (root, n) for n in names)


def static_page(root, title, description, url, body, kind="website", ld=None):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{head(root, title, description, url, kind, ld)}
</head>
<body>
  {header(root)}
  <main class="static-wrap" id="content">
{body}
  </main>
  {footer()}
  {scripts(root)}
</body>
</html>
"""


# ---------- pages ----------

def load_topics():
    sections = json.loads((DOCS / "lessons.json").read_text(encoding="utf-8"))
    flat = []
    for section in sections:
        for topic in section["topics"]:
            folder = ROOT / section["id"] / topic["id"]
            flat.append({
                **topic,
                "section": section["id"],
                "section_title": section["title"],
                "path": section["id"] + "/" + topic["id"],
                "readme": (folder / "README.md").read_text(encoding="utf-8"),
                "code": {name: (folder / name).read_text(encoding="utf-8") for name in topic["files"]},
            })
    return sections, flat


def topic_page(topic, previous, following):
    root = "../../../"
    url = SITE + "learn/" + topic["path"] + "/"
    description = describe(topic)
    title = page_title(topic)

    parts = ['<nav class="crumbs" aria-label="Breadcrumb"><a href="%s">Home</a> / <a href="%slearn/">Lessons</a> / %s</nav>'
             % (root, root, esc(topic["section_title"]))]
    parts.append('<article class="prose">')
    parts.append(markdown_to_html(topic["readme"]))

    if topic["code"]:
        parts.append("<h2>Code</h2>")
        for name, source in topic["code"].items():
            parts.append("<h3>%s</h3>" % esc(name))
            parts.append(code_block(source.rstrip("\n"), "python"))
        parts.append('<p class="runline"><span>cd %s &amp;&amp; python %s</span></p>' % (esc(topic["path"]), esc(list(topic["code"])[0])))

    parts.append(
        '<p class="actions"><a class="btn" href="%s#/%s">Open interactive lesson</a> '
        '<a class="btn ghost" href="%side/">Open Python IDE</a></p>' % (root, topic["path"], root)
    )
    parts.append("</article>")

    pager = ['<nav class="pager" aria-label="Previous and next lesson">']
    pager.append(
        '<a class="prev" href="%s%s/"><small>Previous</small><span>%s</span></a>' % ("../../../learn/", previous["path"], esc(previous["title"]))
        if previous else '<span class="gap"></span>'
    )
    pager.append(
        '<a class="next" href="%s%s/"><small>Next</small><span>%s</span></a>' % ("../../../learn/", following["path"], esc(following["title"]))
        if following else '<span class="gap"></span>'
    )
    pager.append("</nav>")
    parts.append("".join(pager))

    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
                    {"@type": "ListItem", "position": 2, "name": "Lessons", "item": SITE + "learn/"},
                    {"@type": "ListItem", "position": 3, "name": topic["section_title"], "item": SITE + "learn/"},
                    {"@type": "ListItem", "position": 4, "name": topic["title"], "item": url},
                ],
            },
            {
                "@type": "TechArticle",
                "headline": topic["title"],
                "description": description,
                "url": url,
                "inLanguage": "en",
                "image": IMAGE,
                "author": AUTHOR,
                "publisher": AUTHOR,
                "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE},
                "learningResourceType": "tutorial",
                "educationalLevel": "Beginner to Advanced",
            },
        ],
    }
    return static_page(root, title, description, url, "\n".join(parts), "article", ld)


def hub_page(sections):
    root = "../"
    url = SITE + "learn/"
    title = "All Python Lessons: Basics to Machine Learning | " + SITE_NAME
    description = "Browse every Python lesson: basics, data structures, OOP, data science, machine learning, algorithms, flowcharts, interview and viva questions."
    parts = ['<article class="prose">', "<h1>All Python lessons</h1>",
             "<p>Pick any topic. Every lesson has an explanation and runnable code, and you can try the code in the online Python IDE.</p>"]
    for section in sections:
        parts.append("<h2>%s</h2><ul>" % esc(section["title"]))
        for topic in section["topics"]:
            parts.append('<li><a href="%s%s/%s/">%s</a></li>' % ("", section["id"], topic["id"], esc(topic["title"])))
        parts.append("</ul>")
    parts.append("</article>")
    ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "All Python lessons",
        "url": url,
        "description": description,
        "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE},
    }
    return static_page(root, title, description, url, "\n".join(parts), "website", ld)


def retarget(template, title, description, url, ld, route, intro):
    text = template
    text = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), text, flags=re.S)
    for pattern in (
        r'(<meta name="description" content=")[^"]*(")',
        r'(<meta property="og:description" content=")[^"]*(")',
        r'(<meta name="twitter:description" content=")[^"]*(")',
    ):
        text = re.sub(pattern, lambda m: m.group(1) + esc(description) + m.group(2), text)
    for pattern in (
        r'(<meta property="og:title" content=")[^"]*(")',
        r'(<meta name="twitter:title" content=")[^"]*(")',
    ):
        text = re.sub(pattern, lambda m: m.group(1) + esc(title) + m.group(2), text)
    for pattern in (r'(<link rel="canonical" href=")[^"]*(")', r'(<meta property="og:url" content=")[^"]*(")'):
        text = re.sub(pattern, lambda m: m.group(1) + url + m.group(2), text)
    text = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: json_ld(ld), text, flags=re.S)
    text = text.replace("<head>", '<head>\n  <base href="../">', 1)
    text = text.replace(
        '<script src="js/icons.js"></script>',
        '<script>if (!location.hash) location.hash = "%s";</script>\n  <script src="js/icons.js"></script>' % route,
        1,
    )
    text = re.sub(r"<noscript>.*?</noscript>", lambda m: "<noscript>%s</noscript>" % intro, text, count=1, flags=re.S)
    return text


def shell_pages():
    template = (DOCS / "index.html").read_text(encoding="utf-8")
    pages = {
        "ide": dict(
            title="Online Python IDE: Run Python in Your Browser | " + SITE_NAME,
            description="Free online Python IDE and compiler. Write and run Python in your browser with syntax colours, input, plots, NumPy, Pandas and scikit-learn. Download code as .py or an image.",
            route="#/ide",
            intro="<h1>Online Python IDE</h1><p>Run Python in your browser. JavaScript is required for the editor. <a href=\"learn/\">Browse all lessons</a>.</p>",
            ld={
                "@context": "https://schema.org",
                "@type": "WebApplication",
                "name": "Online Python IDE",
                "url": SITE + "ide/",
                "applicationCategory": "DeveloperApplication",
                "operatingSystem": "Any",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "author": AUTHOR,
            },
        ),
        "news": dict(
            title="Python and Machine Learning News | " + SITE_NAME,
            description="Latest headlines from Python and machine learning sites, refreshed automatically every few hours, with links to the original articles.",
            route="#/news",
            intro="<h1>Python and machine learning news</h1><p>Headlines refreshed every few hours. JavaScript is required. <a href=\"learn/\">Browse all lessons</a>.</p>",
            ld={
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": "Python and Machine Learning News",
                "url": SITE + "news/",
                "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE},
            },
        ),
    }
    for folder, page in pages.items():
        target = DOCS / folder
        target.mkdir(exist_ok=True)
        text = retarget(template, page["title"], page["description"], SITE + folder + "/", page["ld"], page["route"], page["intro"])
        (target / "index.html").write_text(text, encoding="utf-8")


def not_found_page():
    base = "/pythonTutorial/"
    text = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | {SITE_NAME}</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/png" href="{base}assets/favicon-32.png">
<link rel="stylesheet" href="{base}css/style.css">
</head>
<body>
  <header class="topbar"><a class="brand" href="{base}"><img src="{base}assets/icon-192.png" alt="" width="28" height="28"><span>pythonTutorial</span></a></header>
  <main class="static-wrap">
    <article class="prose">
      <h1>Page not found</h1>
      <p>That page does not exist or has moved.</p>
      <p class="actions"><a class="btn" href="{base}">Go to the home page</a> <a class="btn ghost" href="{base}learn/">Browse all lessons</a></p>
    </article>
  </main>
</body>
</html>
"""
    (DOCS / "404.html").write_text(text, encoding="utf-8")


def write_sitemap(flat):
    urls = [SITE, SITE + "learn/", SITE + "ide/", SITE + "news/"] + [SITE + "learn/" + t["path"] + "/" for t in flat]
    body = "\n".join("  <url><loc>%s</loc></url>" % esc(u) for u in urls)
    (DOCS / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n",
        encoding="utf-8",
    )
    (DOCS / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % SITE, encoding="utf-8")
    return len(urls)


def update_service_worker():
    digest = hashlib.sha1()
    files = [DOCS / "index.html", DOCS / "manifest.webmanifest"]
    for folder in ("css", "js", "fonts", "assets"):
        files += sorted((DOCS / folder).rglob("*"))
    for path in files:
        if path.is_file():
            digest.update(str(path.relative_to(DOCS)).encode())
            digest.update(path.read_bytes())
    worker = DOCS / "sw.js"
    text = worker.read_text(encoding="utf-8")
    text = re.sub(r'const VERSION = "[^"]*";', 'const VERSION = "%s";' % digest.hexdigest()[:10], text, count=1)
    worker.write_text(text, encoding="utf-8")


def build():
    sections, flat = load_topics()

    learn = DOCS / "learn"
    if learn.exists():
        shutil.rmtree(learn)
    learn.mkdir()
    (learn / "index.html").write_text(hub_page(sections), encoding="utf-8")

    for index, topic in enumerate(flat):
        previous = flat[index - 1] if index > 0 else None
        following = flat[index + 1] if index + 1 < len(flat) else None
        folder = learn / topic["section"] / topic["id"]
        folder.mkdir(parents=True)
        (folder / "index.html").write_text(topic_page(topic, previous, following), encoding="utf-8")

    shell_pages()
    not_found_page()
    count = write_sitemap(flat)
    update_service_worker()
    return count


if __name__ == "__main__":
    print(build(), "URLs in the sitemap")

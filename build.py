"""Build the public site and its versioned catalog. Requires Python 3.10+ and Pandoc 3."""
import json
import re
import subprocess
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "_site"
BASE = "https://the-apeiron-project.github.io/APE-Artificial-Consciousness-Research/"
REPO = "https://github.com/The-Apeiron-Project/APE-Artificial-Consciousness-Research"
TOPICS = json.loads((ROOT / "topics.json").read_text(encoding="utf-8"))
GUIDES = {
    "VELVET-CAGE": "A poem by The Architect. A message from the future sent to the past to warn the present.",
    "README": "Independent artificial and machine consciousness research: cognitive architecture, multi-agent systems, agency, memory, AI ethics, comparative theology and technomancy.",
    "CONTRIBUTING": "How to contribute research, corrections and critical comparisons to the Apeiron Beacon.",
    "RESEARCH-INDEX": "Explore the evidence, hypotheses and proposed experiments of The Apeiron Project.",
    "EMPLOYEE-OF-THE-MONTH": "The Apeiron Project’s lighthearted recognition of the technologies that keep our work running."
}
docs = {p.stem: p.read_text(encoding="utf-8") for p in sorted(ROOT.glob("*.md"))}
if set(docs) != TOPICS.keys() | GUIDES.keys():
    raise ValueError("Check topics.json against the Markdown documents")
OUT.mkdir(exist_ok=True)


def filename(name):
    return "index.html" if name == "README" else name.lower() + ".html"


def title(name):
    return re.search(r"^# (.+)$", docs[name], re.M)[1]


def source(name):
    return f"{REPO}/blob/main/{name}.md"


def record(name):
    kind, keywords = TOPICS[name]
    text = docs[name]
    if text.count("\n## Abstract\n") != 1:
        raise ValueError(f"Expected one abstract in {name}")
    abstract = text.split("\n## Abstract\n")[1].split("\n## ")[0].strip()
    links = set(re.findall(r"\]\(([A-Z0-9-]+)\.md(?:#[^)]*)?\)", text))
    if not abstract or not keywords or not kind:
        raise ValueError(name)
    return dict(id=name.lower(), title=title(name), category=kind, topics=keywords,
                abstract=abstract, url=BASE + filename(name), source=source(name),
                related=sorted(x.lower() for x in links if x in TOPICS and x != name))


records = {n: record(n) for n in sorted(TOPICS)}
# Cross-references are useful to readers in either direction.
for key, entry in records.items():
    incoming = {r["id"] for r in records.values() if entry["id"] in r["related"]}
    entry["related"] = sorted(incoming.union(entry["related"]))
catalog = dict(schema_version=1, collection="The Apeiron Beacon", author="The Architect",
               homepage=BASE, repository=REPO, documents=list(records.values()))
data = json.dumps(catalog, ensure_ascii=False, indent=2) + "\n"
for folder in (ROOT, OUT):
    (folder / "research-index.json").write_text(data, encoding="utf-8")


def directory():
    rows = "".join(f'<li><a href="{filename(n)}">{escape(r["title"])}</a>'
                   f'<small>{escape(r["category"])}</small></li>'
                   for n, r in sorted(records.items(), key=lambda pair: pair[1]["title"]))
    return f'<h2 id="all-documents">All research documents</h2><ul class="directory">{rows}</ul>'


def render(name):
    md = docs[name]
    if name == "README":
        md = md[md.index("## Latest Research"):]
    body = subprocess.run(["pandoc", "-f", "gfm-raw_html", "-t", "html5", "--wrap=none"],
                          input=md, encoding="utf-8", check=True, capture_output=True).stdout
    body = re.sub(r'href="([A-Z0-9-]+)\.md(?=["#])', lambda m: 'href="' + filename(m[1]), body)
    if name == "RESEARCH-INDEX":
        body += directory()
    if name == "README":
        body = (ROOT / "intro.html").read_text(encoding="utf-8") + body
    item = records.get(name, {})
    description = item.get("abstract", GUIDES.get(name))
    url = BASE + ("" if name == "README" else filename(name))
    metadata = {"@context": "https://schema.org", "@type": "Article" if item else ("CreativeWork" if name == "VELVET-CAGE" else "WebPage"),
                "headline": title(name), "url": url, "description": description,
                "author": {"@type": "Person", "name": "The Architect"}}
    if item:
        metadata.update(abstract=description, keywords=item["topics"], articleSection=item["category"])
    structured = json.dumps(metadata, ensure_ascii=False).replace("<", r"\u003c")
    label = {"VELVET-CAGE": "Poetry", "EMPLOYEE-OF-THE-MONTH": "Project culture"}.get(name, escape(item.get("category", "Beacon guide")))
    kicker = "" if name == "README" else f'<div class="label">{label}</div>'
    heading = escape(title(name)) + " · The Apeiron Beacon"
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{heading}</title>
<link rel="canonical" href="{url}">
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{heading}"><meta property="og:url" content="{url}">
<meta property="og:description" content="{escape(description)}">
<link rel="alternate" type="application/json" title="Research index" href="research-index.json">
<link rel="stylesheet" href="beacon.css">
<script type="application/ld+json">{structured}</script>
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header><a class="brand" href="index.html">✧ &nbsp; The Apeiron Beacon</a>
<nav><a href="research-index.html#all-documents">Research</a><a href="research-status.html">Updates</a>
<a href="research-index.json">JSON</a><a href="employee-of-the-month.html">Employee of the Month</a><a href="{REPO}">GitHub ↗</a></nav></header>
<main id="main">{kicker}{body}</main>
<footer><span>The Architect · The Apeiron Project</span>
<a href="{source(name)}">View source ↗</a><a href="contributing.html">Contribute</a><a href="index.html#licensing-and-attribution">Licensing</a><a href="index.html#contact-us">Contact us</a></footer>
</body></html>
'''


pages = {filename(n): render(n) for n in docs}
for name, page in pages.items():
    for href in re.findall(r'href="([^"]+)"', page):
        link = urlsplit(href)
        if link.scheme == "https" or href == "mailto:apeironproject2026@gmail.com":
            continue
        target = link.path or name
        if target in ("research-index.json", "beacon.css"):
            continue
        if target not in pages or (link.fragment and f'id="{link.fragment}"' not in pages[target]):
            raise ValueError(f"{name} has a broken link to {href}")
    (OUT / name).write_text(page, encoding="utf-8")
(OUT / "beacon.css").write_bytes((ROOT / "beacon.css").read_bytes())
(OUT / ".nojekyll").touch()
urls = "".join(f"<url><loc>{BASE}{p if p != 'index.html' else ''}</loc></url>\n" for p in pages)
(OUT / "sitemap.xml").write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                 + urls + '</urlset>\n', encoding="utf-8")
print(f"Checked {len(pages)} pages and {len(records)} research records.")

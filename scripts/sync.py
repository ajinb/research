#!/usr/bin/env python3
"""Regenerate this repo from the cloudandsre.com site repo.

The site repo (src/content/research/*.md + public/research/*.pdf) is the source
of truth for every paper. This script copies each PDF byte-for-byte and renders
a one-paper-per-URL landing page carrying the Highwire Press ``citation_*``
tags Google Scholar reads, so the GitHub Pages copy is a second crawlable
version of the same work rather than a hand-maintained fork.

Usage:
    python3 scripts/sync.py [--site ../cloudandsre-site]

Which papers are mirrored is controlled by ``papers.txt`` (one slug per line).
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import re
import shutil
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
BASE_URL = "https://ajinb.github.io/research"
SITE_URL = "https://cloudandsre.com"
INSTITUTION = "cloudandsre.com"  # matches the affiliation line printed on each PDF
ORCID = "https://orcid.org/0009-0007-6190-9516"
MAX_PDF_BYTES = 5 * 1024 * 1024  # Scholar ignores full text above 5 MB


def load_paper(site: Path, slug: str) -> dict:
    src = site / "src/content/research" / f"{slug}.md"
    pdf = site / "public/research" / f"{slug}.pdf"
    if not src.is_file():
        sys.exit(f"missing source: {src}")
    if not pdf.is_file():
        sys.exit(f"missing PDF: {pdf}")
    if pdf.stat().st_size > MAX_PDF_BYTES:
        sys.exit(f"{pdf.name} is over 5 MB; Scholar will not index its full text")

    text = src.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"no frontmatter in {src}")
    meta = yaml.safe_load(m.group(1))
    body = m.group(2)

    if meta.get("status") != "preprint":
        sys.exit(f"{slug}: status is {meta.get('status')!r}; only preprints are handled")
    if meta.get("noindex"):
        sys.exit(f"{slug}: marked noindex on the site; refusing to mirror it")

    am = re.search(r"^## Abstract\s*\n(.*?)^\*\*Keywords:\*\*", body, re.S | re.M)
    if not am:
        sys.exit(f"{slug}: could not find the Abstract section")

    return {
        "slug": slug,
        "meta": meta,
        "abstract_md": am.group(1).strip(),
        "pdf": pdf,
    }


def as_date(value) -> dt.date:
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    return dt.date.fromisoformat(str(value)[:10])


def inline_md(s: str) -> str:
    """Escape, then render the inline markdown the abstracts actually use."""
    out = html.escape(s, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", out)
    return out


def plain(s: str) -> str:
    return re.sub(r"[`*]", "", s)


def scholar_author(name: str) -> str:
    parts = name.split()
    return name if len(parts) < 2 else f"{parts[-1]}, {' '.join(parts[:-1])}"


def bibtex(p: dict) -> str:
    meta = p["meta"]
    year = as_date(meta["pubDate"]).year
    last = meta["authors"][0].split()[-1].lower()
    key = f"{last}{year}{p['slug'].split('-')[0]}"
    # Identical to the entry cloudandsre.com prints, so citations converge on one record.
    posted = meta.get("postedOn")
    if meta.get("doi") and posted:
        return (
            f"@article{{{key},\n"
            f"  title     = {{{meta['title']}}},\n"
            f"  author    = {{{' and '.join(meta['authors'])}}},\n"
            f"  journal   = {{{posted.get('journal', 'Preprints')}}},\n"
            f"  publisher = {{{posted['server']}}},\n"
            f"  year      = {{{year}}},\n"
            f"  doi       = {{{meta['doi']}}},\n"
            f"  url       = {{{posted['url']}}},\n"
            f"  note      = {{Preprint, {meta.get('version', '')}; not peer reviewed}}\n"
            f"}}"
        )
    return (
        f"@techreport{{{key},\n"
        f"  title       = {{{meta['title']}}},\n"
        f"  author      = {{{' and '.join(meta['authors'])}}},\n"
        f"  year        = {{{year}}},\n"
        f"  institution = {{{INSTITUTION}}},\n"
        f"  type        = {{Preprint}},\n"
        f"  url         = {{{SITE_URL}/research/{p['slug']}/}}\n"
        f"}}"
    )


CSS = """
:root{--bg:#fdfdfc;--fg:#1c1c1a;--muted:#5d5d58;--rule:#e3e2dd;--accent:#0b5cad;--code:#f1f0ec}
@media (prefers-color-scheme:dark){:root{--bg:#141413;--fg:#e8e6e1;--muted:#a3a19b;--rule:#2e2d2a;--accent:#7ab4f0;--code:#22211f}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 Georgia,"Times New Roman",serif}
main{max-width:46rem;margin:0 auto;padding:2.5rem 1rem 4rem}
h1{font-size:1.7rem;line-height:1.25;margin:.2rem 0 .6rem}
h2{font:600 .8rem/1.4 system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:2.2rem 0 .6rem}
a{color:var(--accent)}
.meta,.note,.crumb,footer,.links{font-family:system-ui,sans-serif;font-size:.9rem}
.meta{color:var(--muted);margin:0 0 1rem}
.authors{font-size:1.05rem;margin:0 0 .2rem}
.note{border-left:3px solid var(--rule);padding:.2rem 0 .2rem .8rem;color:var(--muted)}
.links{display:flex;flex-wrap:wrap;gap:.5rem 1.2rem;padding:0;list-style:none;margin:1.2rem 0}
.links a{font-weight:600}
code{font:.85em ui-monospace,Menlo,monospace;background:var(--code);padding:.05em .3em;border-radius:3px}
pre{background:var(--code);padding:1rem;overflow-x:auto;font:.8rem/1.5 ui-monospace,Menlo,monospace;border-radius:4px}
.kw{font-family:system-ui,sans-serif;font-size:.9rem;color:var(--muted)}
ul.papers{list-style:none;padding:0}
ul.papers li{padding:1.1rem 0;border-top:1px solid var(--rule)}
ul.papers li a.t{font-size:1.1rem;font-weight:600;text-decoration:none}
ul.papers p{margin:.3rem 0 0}
footer{margin-top:3rem;padding-top:1rem;border-top:1px solid var(--rule);color:var(--muted)}
""".strip()


def page(title: str, head_extra: str, body: str, canonical: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="canonical" href="{canonical}">
{head_extra}
<style>{CSS}</style>
</head>
<body>
<main>
{body}
<footer>Ajin Baby · <a href="{SITE_URL}/research/">cloudandsre.com/research</a> · <a href="https://github.com/ajinb/research">source</a> · <a href="{ORCID}">ORCID</a></footer>
</main>
</body>
</html>
"""


def render_paper(p: dict) -> str:
    meta, slug = p["meta"], p["slug"]
    pub = as_date(meta["pubDate"])
    upd = as_date(meta["updatedDate"]) if meta.get("updatedDate") else None
    url = f"{BASE_URL}/{slug}/"
    pdf_url = f"{BASE_URL}/{slug}/{slug}.pdf"
    site_url = f"{SITE_URL}/research/{slug}/"
    sdate = pub.strftime("%Y/%m/%d")
    esc = lambda s: html.escape(str(s), quote=True)  # noqa: E731

    # One paper per URL; report-type tags only (a preprint is a technical report).
    tags = [f'<meta name="citation_title" content="{esc(meta["title"])}">']
    tags += [f'<meta name="citation_author" content="{esc(scholar_author(a))}">' for a in meta["authors"]]
    tags += [
        f'<meta name="citation_publication_date" content="{sdate}">',
        f'<meta name="citation_online_date" content="{sdate}">',
        f'<meta name="citation_abstract_html_url" content="{url}">',
        f'<meta name="citation_pdf_url" content="{pdf_url}">',
        '<meta name="citation_language" content="en">',
        f'<meta name="citation_keywords" content="{esc("; ".join(meta["keywords"]))}">',
        f'<meta name="citation_technical_report_institution" content="{esc(INSTITUTION)}">',
        f'<meta name="description" content="{esc(meta["description"])}">',
    ]
    ld = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "@id": url,
        "url": url,
        "sameAs": [site_url],
        "headline": meta["title"],
        "name": meta["title"],
        "description": meta["description"],
        "abstract": plain(p["abstract_md"]),
        "datePublished": pub.isoformat(),
        "dateModified": (upd or pub).isoformat(),
        "keywords": ", ".join(meta["keywords"]),
        "inLanguage": "en",
        "isAccessibleForFree": True,
        "learningResourceType": "preprint",
        "version": meta.get("version"),
        "associatedMedia": {"@type": "MediaObject", "contentUrl": pdf_url, "encodingFormat": "application/pdf"},
        "author": [
            {"@type": "Person", "name": a, "sameAs": [ORCID, SITE_URL]} if a == "Ajin Baby" else {"@type": "Person", "name": a}
            for a in meta["authors"]
        ],
    }
    code = meta.get("code") or {}
    if code.get("url"):
        ld["codeRepository"] = code["url"]
    tags.append(f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')

    date_line = f"{pub:%d %B %Y} · {esc(meta.get('version', ''))}"
    if upd:
        date_line += f" · updated {upd:%d %B %Y}"

    links = [f'<li><a href="{slug}.pdf">PDF</a></li>', f'<li><a href="{site_url}">Read on cloudandsre.com</a></li>']
    if code.get("url"):
        links.append(f'<li><a href="{esc(code["url"])}">Code: {esc(code.get("label", code["url"]))}</a></li>')

    posted_note = ""
    posted = meta.get("postedOn")
    if meta.get("doi") and posted:
        doi_url = f"https://doi.org/{meta['doi']}"
        ld["identifier"] = meta["doi"]
        ld["sameAs"] += [doi_url, posted["url"]]
        tags[-1] = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
        posted_note = (
            f'\n<p class="note"><strong>Also on {esc(posted["server"])}.</strong> {esc(meta.get("version", ""))} of this paper '
            f'is posted there with DOI <a href="{esc(doi_url)}">{esc(meta["doi"])}</a>. Please cite '
            f'<a href="{esc(posted["url"])}">the {esc(posted["server"])} version</a>.</p>'
        )

    body = f"""<p class="crumb"><a href="../">← Research</a></p>
<h1>{esc(meta["title"])}</h1>
<p class="authors">{esc(", ".join(meta["authors"]))}</p>
<p class="meta">{date_line}</p>
<p class="note"><strong>Preprint — not peer reviewed.</strong> Self-published. Measured results are reproducible from the companion code.</p>{posted_note}
<ul class="links">{"".join(links)}</ul>
<h2>Abstract</h2>
<p>{inline_md(p["abstract_md"])}</p>
<p class="kw"><strong>Keywords:</strong> {esc(", ".join(meta["keywords"]))}</p>
<h2>Cite</h2>
<pre>{esc(bibtex(p))}</pre>"""
    return page(meta["title"], "\n".join(tags), body, url)


def render_index(papers: list[dict]) -> str:
    items = []
    for p in papers:
        meta = p["meta"]
        pub = as_date(meta["pubDate"])
        items.append(
            f'<li><a class="t" href="{p["slug"]}/">{html.escape(meta["title"])}</a>'
            f'<p class="meta">{html.escape(", ".join(meta["authors"]))} · {pub:%B %Y} · {html.escape(meta.get("version", ""))} · '
            f'<a href="{p["slug"]}/{p["slug"]}.pdf">PDF</a></p>'
            f"<p>{html.escape(meta['description'])}</p></li>"
        )
    body = f"""<h1>Research</h1>
<p class="meta">Preprints by Ajin Baby on AI-enabled cloud infrastructure, agent reliability, and the Model Context Protocol. Each paper ships with public, runnable companion code.</p>
<ul class="papers">{"".join(items)}</ul>"""
    desc = '<meta name="description" content="Preprints by Ajin Baby on AI-enabled cloud infrastructure, agent reliability, and MCP.">'
    return page("Research — Ajin Baby", desc, body, f"{BASE_URL}/")


def _count_phrase(n: int) -> str:
    words = {1: "This paper is", 2: "Both are", 3: "All three are", 4: "All four are", 5: "All five are"}
    return words.get(n, f"All {n} are")


def render_readme(papers: list[dict]) -> str:
    rows = []
    for p in papers:
        meta, slug = p["meta"], p["slug"]
        code = meta.get("code") or {}
        code_cell = f"[`{code.get('label')}`]({code['url']})" if code.get("url") else ""
        rows.append(
            f"| [{meta['title']}]({BASE_URL}/{slug}/) | {as_date(meta['pubDate']):%Y-%m} · {meta.get('version', '')} "
            f"| [PDF]({slug}/{slug}.pdf) | {code_cell} |"
        )
    bib = "\n\n".join(bibtex(p) for p in papers)
    return f"""# Research

Preprints by **Ajin Baby** ([ORCID {ORCID.rsplit('/', 1)[-1]}]({ORCID})) on AI-enabled cloud
infrastructure, agent reliability, and the Model Context Protocol.

**Read them at [ajinb.github.io/research]({BASE_URL}/)** or at
[cloudandsre.com/research]({SITE_URL}/research/), the canonical home.

| Paper | Date · version | Full text | Companion code |
|---|---|---|---|
{chr(10).join(rows)}

{_count_phrase(len(papers))} **{"preprints" if len(papers) != 1 else "a preprint"}, not peer reviewed**. Every measured result reproduces from the
companion repository.

## Cite

```bibtex
{bib}
```

The same entries are in [`papers.bib`](papers.bib).

## How this repo works

The papers are written and built in the cloudandsre.com site repository. This repo is a
generated mirror: `scripts/sync.py` copies each PDF byte-for-byte and renders a landing page
per paper with the Highwire Press `citation_*` tags that Google Scholar reads. Edit a paper
at the source, then re-run the sync. Do not edit the files here by hand.

```bash
python3 scripts/sync.py --site ../cloudandsre-site
```

## Rights

© Ajin Baby. The papers are posted for reading and citation. The companion code is
licensed separately in each companion repository.
"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--site", type=Path, default=REPO.parent / "cloudandsre-site")
    args = ap.parse_args()
    site = args.site.expanduser().resolve()

    slugs = [
        line.strip()
        for line in (REPO / "papers.txt").read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    papers = [load_paper(site, s) for s in slugs]
    papers.sort(key=lambda p: (as_date(p["meta"]["pubDate"]), p["slug"]), reverse=True)

    for p in papers:
        out = REPO / p["slug"]
        out.mkdir(exist_ok=True)
        dest = out / f"{p['slug']}.pdf"
        shutil.copyfile(p["pdf"], dest)
        if hashlib.sha256(dest.read_bytes()).digest() != hashlib.sha256(p["pdf"].read_bytes()).digest():
            sys.exit(f"copy mismatch for {dest}")
        (out / "index.html").write_text(render_paper(p), encoding="utf-8")

    (REPO / "index.html").write_text(render_index(papers), encoding="utf-8")
    (REPO / "papers.bib").write_text("\n\n".join(bibtex(p) for p in papers) + "\n", encoding="utf-8")
    (REPO / "README.md").write_text(render_readme(papers), encoding="utf-8")
    (REPO / ".nojekyll").write_text("", encoding="utf-8")

    urls = [f"{BASE_URL}/"] + [f"{BASE_URL}/{p['slug']}/" for p in papers]
    lastmods = [max(as_date(p["meta"].get("updatedDate") or p["meta"]["pubDate"]) for p in papers)] + [
        as_date(p["meta"].get("updatedDate") or p["meta"]["pubDate"]) for p in papers
    ]
    entries = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{d.isoformat()}</lastmod></url>" for u, d in zip(urls, lastmods)
    )
    (REPO / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n',
        encoding="utf-8",
    )
    print(f"synced {len(papers)} paper(s): " + ", ".join(p["slug"] for p in papers))


if __name__ == "__main__":
    main()

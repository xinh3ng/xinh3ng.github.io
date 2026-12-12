#!/usr/bin/env python3
"""Make the 1200 x 630 link-preview cards: one per paper, post and talk, and one for the site.

A paper card shows the meta line, the short title and, once the PNG is in the repo, Figure 1.
Rerun it after adding a paper, a figure or a new version:

    python3 githubio/tools/make-cards.py

Name kinds to render only those, for example `python3 githubio/tools/make-cards.py talks`
(kinds: papers, posts, talks, site).

It needs Google Chrome; it renders each card as a page and saves a screenshot. Standard
library only.
"""

from __future__ import annotations

import html
import re
import struct
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTH, HEIGHT = 1200, 630


def read_plain_yaml(text: str) -> dict[str, str]:
    """Read the plain `key: value` lines of a YAML block, one level of nesting deep.

    Nested keys come back dotted ("author.name"). Lists and multi-line values are skipped:
    the cards need neither.
    """
    values: dict[str, str] = {}
    parent = None
    for line in text.splitlines():
        match = re.match(r"^( {0,2})([A-Za-z_]+):\s*(.*)$", line)
        if not match:
            continue
        indent, key, value = match.groups()
        quoted = re.match(r'^"((?:[^"\\]|\\.)*)"', value) or re.match(r"^'((?:[^']|'')*)'", value)
        value = quoted.group(1) if quoted else re.sub(r"\s+#.*$", "", value).strip()
        if not indent:
            parent = key if value == "" else None
        elif parent:
            key = f"{parent}.{key}"
        else:
            continue
        if value and value not in (">", ">-", "|", "|-"):
            values[key] = value
    return values


def read_front_matter(path: Path) -> dict[str, str]:
    _, front, _ = path.read_text(encoding="utf-8").split("---\n", 2)
    return read_plain_yaml(front)


def page_css() -> str:
    fonts = SITE / "assets" / "fonts"
    return f"""
    @font-face {{ font-family: "Familjen Grotesk"; font-weight: 400 700;
      src: url("{(fonts / 'familjen-grotesk-latin.woff2').as_uri()}") format("woff2"); }}
    @font-face {{ font-family: "Fragment Mono";
      src: url("{(fonts / 'fragment-mono-latin.woff2').as_uri()}") format("woff2"); }}
    * {{ box-sizing: border-box; margin: 0; }}
    html, body {{ width: {WIDTH}px; height: {HEIGHT}px; overflow: hidden; }}
    body {{ display: flex; gap: 48px; padding: 64px 72px; background: #f6f5f1; color: #1e1d1a;
      font-family: "Familjen Grotesk", sans-serif; -webkit-font-smoothing: antialiased; }}
    .text {{ flex: 1; display: flex; flex-direction: column; justify-content: space-between; }}
    .meta {{ display: flex; align-items: center; gap: 12px; color: #57544d;
      font-family: "Fragment Mono", monospace; font-size: 22px; }}
    .dot {{ width: 12px; height: 12px; border-radius: 50%; background: #1c6b52; }}
    h1 {{ font-weight: 600; line-height: 1.08; letter-spacing: -0.02em; }}
    .tagline {{ margin-top: 20px; color: #57544d; font-size: 30px; line-height: 1.3; }}
    .foot {{ display: flex; justify-content: space-between; align-items: baseline;
      padding-top: 22px; border-top: 1px solid #e5e2db; }}
    .author {{ font-size: 26px; font-weight: 600; }}
    .host {{ color: #57544d; font-family: "Fragment Mono", monospace; font-size: 20px; }}
    .figure {{ flex: none; width: 440px; display: grid; place-items: center; padding: 20px;
      background: #fff; border: 1px solid #eceae4; border-radius: 20px;
      box-shadow: 0 1px 2px rgba(30,29,26,.04), 0 10px 28px rgba(30,29,26,.06); }}
    .figure img {{ max-width: 100%; max-height: 100%; object-fit: contain; }}
    """


def title_size(title: str, with_figure: bool) -> int:
    sizes = (48, 44, 40) if with_figure else (64, 56, 50)
    if len(title) <= 60:
        return sizes[0]
    return sizes[1] if len(title) <= 80 else sizes[2]


def card_html(
    meta: str | None, title: str, tagline: str | None, author: str, host: str, figure: Path | None
) -> str:
    esc = html.escape
    meta_block = f'<p class="meta"><span class="dot"></span>{esc(meta)}</p>' if meta else "<span></span>"
    tagline_block = f'<p class="tagline">{esc(tagline)}</p>' if tagline else ""
    figure_block = f'<div class="figure"><img src="{figure.as_uri()}" alt=""></div>' if figure else ""
    size = title_size(title, figure is not None)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{page_css()}</style></head>
<body><div class="text">{meta_block}
<div><h1 style="font-size:{size}px">{esc(title)}</h1>{tagline_block}</div>
<div class="foot"><span class="author">{esc(author)}</span><span class="host">{esc(host)}</span></div>
</div>{figure_block}</body></html>"""


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as handle:
        header = handle.read(24)
    return struct.unpack(">II", header[16:24])


def render(page: str, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "card.html"
        source.write_text(page, encoding="utf-8")
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--force-device-scale-factor=1",
                f"--window-size={WIDTH},{HEIGHT}",
                "--virtual-time-budget=3000",
                f"--screenshot={out}",
                source.as_uri(),
            ],
            check=True,
            capture_output=True,
        )
    if png_size(out) != (WIDTH, HEIGHT):
        raise SystemExit(f"{out} is {png_size(out)}, expected {(WIDTH, HEIGHT)}")
    print(f"wrote {out.relative_to(SITE)}")


def main() -> None:
    config = read_plain_yaml((SITE / "_config.yml").read_text(encoding="utf-8"))
    author = config["author.name"]
    host = config["url"].removeprefix("https://").removeprefix("http://")

    kinds = set(sys.argv[1:]) or {"papers", "posts", "talks", "site"}

    for path in sorted((SITE / "_papers").glob("*.md")) if "papers" in kinds else []:
        paper = read_front_matter(path)
        if paper.get("published") == "false":
            continue
        published = date.fromisoformat(paper["date"])
        meta = f"Preprint · {paper['venue']} · {published.strftime('%B %Y')}"
        figure = SITE / paper["figure"].lstrip("/") if paper.get("figure") else None
        figure = figure if figure and figure.exists() else None
        title = paper.get("short_title") or paper["title"]
        render(card_html(meta, title, None, author, host, figure), SITE / paper["card"].lstrip("/"))

    # Blog posts that name a card get one: kind and date, the title, and the post's chart if any.
    for path in sorted((SITE / "_posts").glob("*.md")) if "posts" in kinds else []:
        post = read_front_matter(path)
        if not post.get("card") or post.get("published") == "false":
            continue
        published = date.fromisoformat(post.get("date") or path.name[:10])
        meta = " · ".join(filter(None, ["Blog", post.get("kind"), published.strftime("%B %Y")]))
        figure = SITE / post["thumb"].lstrip("/") if post.get("thumb") else None
        figure = figure if figure and figure.exists() else None
        title = post.get("short_title") or post["title"]
        render(card_html(meta, title, None, author, host, figure), SITE / post["card"].lstrip("/"))

    # Talks that name a card get one: kind, venue and date, the headline, and a photo or logo.
    for path in sorted((SITE / "_talks").glob("*.md")) if "talks" in kinds else []:
        talk = read_front_matter(path)
        if not talk.get("card"):
            continue
        when = talk.get("when")
        when = None if when and when in talk.get("venue", "") else when  # "AIM 2027 · 2027"
        meta = " · ".join(filter(None, [talk.get("kind"), talk.get("venue"), when]))
        figure = SITE / talk["figure"].lstrip("/") if talk.get("figure") else None
        figure = figure if figure and figure.exists() else None
        title = talk.get("headline") or talk["title"]
        render(card_html(meta, title, None, author, host, figure), SITE / talk["card"].lstrip("/"))

    if "site" in kinds:
        tagline = config.get("author.tagline", "")
        tagline = None if "[XIN:" in tagline else tagline
        render(card_html(None, author, tagline, "", host, None), SITE / config["site_card"].lstrip("/"))


if __name__ == "__main__":
    main()

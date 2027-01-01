"""Build standalone illustrated transcripts in a new directory."""
from html import escape
from pathlib import Path
import re
import shutil
import sys

from markdown_it import MarkdownIt

from editorial import read
from publication import reviewed


def page(path, title, body):
    (path / "index.html").write_text(f"""<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · Hadley Wickham</title>
<style>
body {{max-width: 42rem; margin: auto; padding: 2rem 5vw 5rem;
       font: 1.18rem/1.65 Georgia, serif; color: #202d35; overflow-wrap: anywhere}}
nav, h1, h2, time, footer {{font-family: system-ui, sans-serif}}
nav, time, footer {{font-size: 1rem; color: #52616c}}
h1, h2 {{line-height: 1.2; margin-top: 1.5em}}
a {{color: #006568; text-underline-offset: .18em}}
img {{display: block; width: 100%; margin-top: 2rem}}
pre {{overflow: auto}}
li, footer {{border-top: 1px solid #ccd6dc; padding: .8rem 0}}
ul {{list-style: none; padding: 0}}
time {{display: block}}
</style>
<main>{body}</main></html>
""")


def build(out):
    out.mkdir(parents=True)
    md = MarkdownIt("commonmark", {"html": False})
    rows = {Path(r["media"]).stem: r for r in read(Path("recordings/index.csv"))}
    links = []
    for slug in sorted(reviewed, key=lambda s: (rows[s]["date"], s), reverse=True):
        row = rows[slug]
        title = row["title"]
        date = escape(row["date"])
        links.append(f'<li><time>{date}</time><a href="{slug}/">{escape(title)}</a></li>')
        nav = '<nav><a href="../">All talks</a> · ' + date
        if row["url"].startswith(("https://", "http://")):
            nav += f' · <a href="{escape(row["url"])}">Watch video</a>'
        source = Path("recordings") / slug
        tokens = md.parse((source / "README.md").read_text())
        target = out / slug
        target.mkdir()
        page(target, title, nav + "</nav>" + md.renderer.render(tokens, md.options, {})
             + '<footer><a href="../">All talks</a></footer>')
        for token in tokens:
            for child in token.children or []:
                if child.type != "image":
                    continue
                src = child.attrGet("src")
                if not re.fullmatch(r"images/\d+\.jpg", src):
                    raise ValueError(f"Unexpected image in {slug}: {src}")
                (target / "images").mkdir(exist_ok=True)
                shutil.copyfile(source / src, target / src)
    page_index = "<nav>Hadley Wickham</nav><h1>Illustrated transcripts</h1>"
    page(out, "Illustrated transcripts", page_index + "<ul>" + "".join(links) + "</ul>")


if __name__ == "__main__":
    build(Path(sys.argv[1]))

"""Build standalone illustrated transcripts in a new directory."""
from html import escape
from pathlib import Path
import json
import shutil
import sys

from reviewed import apply_review, timings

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
    for asset in ("reader.css", "reader.js", "zoom.css", "zoom.js", "sections.css", "sections.js"):
        shutil.copyfile(Path("site/pilot") / asset, out / asset)
    rows = {Path(r["media"]).stem: r for r in read(Path("recordings/index.csv"))}
    links = []
    for slug in sorted(reviewed, key=lambda s: (rows[s]["date"], s), reverse=True):
        row = rows[slug]
        title = row["title"]
        date = escape(row["date"])
        links.append(f'<li><time>{date}</time><a href="{slug}/">{escape(title)}</a></li>')
        if slug not in timings:
            raise ValueError(f"Missing reviewed timings for {slug}")
        source = row["url"] if row["url"].startswith(("https://", "http://")) else ""
        talk = dict(slug=slug, source=source, paras=[], shots=[])
        apply_review(talk)
        target = out / slug
        target.mkdir()
        for shot in talk["shots"]:
            image = Path("recordings") / slug / shot["image"]
            (target / "images").mkdir(exist_ok=True)
            shutil.copyfile(image, target / shot["image"])
        (target / "talk.js").write_text("const recording = " + json.dumps(talk) + ";\n")
        watch = f'<a href="{escape(source)}">Original recording ↗</a>' if source else ""
        (target / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(talk["title"])} · Hadley Wickham</title>
<link rel="stylesheet" href="../reader.css">
<link rel="stylesheet" href="../zoom.css">
<link rel="stylesheet" href="../sections.css">
<body class="reading">
<header><strong><a href="../">Illustrated transcripts</a></strong><time>{date}</time>{watch}</header>
<main><section id="text" aria-label="Transcript"></section></main>
<script src="../reader.js"></script>
<script src="../sections.js"></script>
<script src="../zoom.js"></script>
<script src="talk.js"></script>
<script>
const root=document.querySelector('#text')
element('h1',root,recording.title)
renderTranscript(root,recording,recording.shots,t=>publicLink(recording.source,t),'')
document.getElementById(location.hash.slice(1))?.scrollIntoView()
</script>
</body></html>
""")
    page_index = "<nav>Hadley Wickham</nav><h1>Illustrated transcripts</h1>"
    page(out, "Illustrated transcripts", page_index + "<ul>" + "".join(links) + "</ul>")


if __name__ == "__main__":
    build(Path(sys.argv[1]))

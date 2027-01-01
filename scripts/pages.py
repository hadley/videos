"""Build standalone illustrated transcripts in a new directory."""
from datetime import date
from html import escape
from pathlib import Path
import json
import shutil
import sys

from editorial import read
from publication import reviewed
from reviewed import apply_review, timings


def metadata(row, info, source):
    when = row["date"]
    label = when
    if len(when) == 10:
        day = date.fromisoformat(when)
        label = f"{day:%B} {day.day}, {day.year}"
    if "estimated date" in info.get("notes", "").lower():
        label += " (approx.)"

    minutes, seconds = divmod(int(row["seconds"]), 60)
    hours, minutes = divmod(minutes, 60)
    runtime = f"{hours}:{minutes:02}:{seconds:02}" if hours else f"{minutes}:{seconds:02}"
    kind = escape(info.get("type", "talk").capitalize())
    facts = [kind, f'<time datetime="{escape(when)}">{escape(label)}</time>',
             f'<time datetime="PT{int(row["seconds"])}S">{runtime}</time>']
    details = []
    if info.get("participants"):
        details.append("With " + escape(info["participants"]))
    if source:
        details.append(f'<a href="{escape(source)}">Original recording ↗</a>')
    line = " · ".join(details)
    return (f'<div class="details"><div>{" · ".join(facts)}</div>'
            + (f'<div>{line}</div>' if line else "") + "</div>")


def build(out):
    out.mkdir(parents=True)
    for asset in ("reader.css", "reader.js", "zoom.css", "zoom.js", "sections.css", "sections.js"):
        shutil.copyfile(Path("site/pilot") / asset, out / asset)
    shutil.copyfile(Path("site/pages.css"), out / "pages.css")
    catalog = {r["url"]: r for r in read(Path("data/talks.csv")) if r["url"]}
    rows = {Path(r["media"]).stem: r for r in read(Path("recordings/index.csv"))}
    links = []
    for slug in sorted(reviewed, key=lambda s: (rows[s]["date"], s), reverse=True):
        row = rows[slug]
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
        info = catalog.get(source, {})
        event = escape(info.get("event", "").strip())
        eyebrow = f'<div class="eyebrow">{event}</div>' if event else ""
        details = metadata(row, info, source)
        title = escape(talk["title"])
        links.append(f'<li>{eyebrow}<a class="title" href="{slug}/">{title}</a>{details}</li>')
        (target / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(talk["title"])} · Hadley Wickham</title>
<link rel="stylesheet" href="../reader.css">
<link rel="stylesheet" href="../zoom.css">
<link rel="stylesheet" href="../sections.css">
<link rel="stylesheet" href="../pages.css">
<body class="reading">
<header><a href="../">← Illustrated transcripts</a></header>
<main><section id="text" aria-label="Transcript">
{eyebrow}<h1>{title}</h1>
{details}
</section></main>
<script src="../reader.js"></script>
<script src="../sections.js"></script>
<script src="../zoom.js"></script>
<script src="talk.js"></script>
<script>
const root=document.querySelector('#text')
renderTranscript(root,recording,recording.shots,t=>publicLink(recording.source,t),'')
document.getElementById(location.hash.slice(1))?.scrollIntoView()
</script>
</body></html>
""")
    (out / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Illustrated transcripts · Hadley Wickham</title>
<link rel="stylesheet" href="reader.css">
<link rel="stylesheet" href="pages.css">
<body class="reading">
<main><section class="catalog">
<div class="byline">Hadley Wickham</div>
<h1>Illustrated transcripts</h1>
<ul>{"".join(links)}</ul>
</section></main></body></html>
""")


if __name__ == "__main__":
    build(Path(sys.argv[1]))

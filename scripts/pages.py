"""Build the reviewed transcripts and their catalogs in a new directory."""
from collections import defaultdict
from dataclasses import dataclass
from html import escape
from pathlib import Path
import json
import shutil
import sys

from editorial import read
from publication import reviewed
from reviewed import apply_review, timings


SITE_TITLE = "Hadley Wickham’s Talks & Interviews"


HOME_LINK = """<a class="home" href="../" aria-label="Home" title="Home">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor"
 stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
<path d="M3 10 12 2.5 21 10v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1Z"/>
</svg></a>"""


@dataclass
class Entry:
    slug: str
    title: str
    kind: str
    event: str
    participants: str
    date: str
    seconds: int
    source: str
    shot: dict | None

    @property
    def eyebrow(self):
        return f'<div class="eyebrow">{escape(self.event)}</div>' if self.event else ""

    @property
    def credit(self):
        return f' <span class="credit">with&nbsp;{escape(self.participants)}</span>' if self.participants else ""

    def times(self, root, current_kind=None):
        badge = (f'<a class="badge" href="{root}{self.kind}s/" '
                 f'aria-label="Browse {self.kind}s">{self.kind.capitalize()}</a>')
        if self.kind == current_kind:
            badge = f'<span class="badge">{self.kind.capitalize()}</span>'
        minutes, seconds = divmod(self.seconds, 60)
        hours, minutes = divmod(minutes, 60)
        runtime = f"{hours}:{minutes:02}:{seconds:02}" if hours else f"{minutes}:{seconds:02}"
        return (f'<div class="times"><time datetime="{escape(self.date)}">{escape(self.date)}</time>'
                f'<time class="duration" title="Duration" datetime="PT{self.seconds}S">{runtime}</time>{badge}</div>')

    @property
    def original(self):
        if not self.source:
            return ""
        return f'<a class="original" href="{escape(self.source)}">Original recording ↗</a>'

    def listing(self, root, current_kind):
        url = f"{root}{self.slug}/"
        preview = ""
        if self.shot:
            image = escape(self.shot["image"])
            alt = escape(self.shot["alt"])
            preview = (f'<a class="preview" href="{url}" aria-label="Read {escape(self.title)}">'
                       f'<img loading="lazy" src="{url}{image}" alt="{alt}"></a>')
        return f"""<li>
<div class="summary">{self.eyebrow}
<div class="entry">{self.times(root, current_kind)}<a class="title" href="{url}">{escape(self.title)}</a>{self.credit}</div>
{self.original}</div>{preview}
</li>"""


def write_catalog(out, entries, kind=None):
    root = "../" if kind else ""
    title = f"{kind.capitalize()}s" if kind else SITE_TITLE
    heading = f'<h1>{title}</h1>'
    if kind:
        out = out / f"{kind}s"
        out.mkdir()
        heading = f'<div class="talk-title">{HOME_LINK}<h1>{title}</h1></div>'
    links = "\n".join(entry.listing(root, kind) for entry in entries)
    (out / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}{" · " + SITE_TITLE if kind else ""}</title>
<link rel="stylesheet" href="{root}reader.css">
<link rel="stylesheet" href="{root}pages.css">
<body class="reading">
<main><section class="catalog">
{heading}
<ul>{links}</ul>
</section></main></body></html>
""")


def write_transcript(target, entry, talk):
    target.mkdir()
    for shot in talk["shots"]:
        image = Path("recordings") / entry.slug / shot["image"]
        (target / "images").mkdir(exist_ok=True)
        shutil.copyfile(image, target / shot["image"])
    (target / "talk.js").write_text("const recording = " + json.dumps(talk) + ";\n")
    (target / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(entry.title)} · {SITE_TITLE}</title>
<link rel="stylesheet" href="../reader.css">
<link rel="stylesheet" href="../zoom.css">
<link rel="stylesheet" href="../sections.css">
<link rel="stylesheet" href="../pages.css">
<body class="reading">
<main><section id="text" aria-label="Transcript">
<div class="talk-title">
{HOME_LINK}
{entry.eyebrow}<h1>{escape(entry.title)}{entry.credit}</h1>
</div>
<div class="details">{entry.times("../")}{entry.original}</div>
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


def build(out):
    out.mkdir(parents=True)
    for asset in ("reader.css", "reader.js", "zoom.css", "zoom.js", "sections.css", "sections.js"):
        shutil.copyfile(Path("site/pilot") / asset, out / asset)
    shutil.copyfile(Path("site/pages.css"), out / "pages.css")
    catalog = {r["url"]: r for r in read(Path("data/talks.csv")) if r["url"]}
    rows = {Path(r["media"]).stem: r for r in read(Path("recordings/index.csv"))}
    entries = []
    formats = defaultdict(list)
    for slug in sorted(reviewed, key=lambda s: (rows[s]["date"], s), reverse=True):
        row = rows[slug]
        if slug not in timings:
            raise ValueError(f"Missing reviewed timings for {slug}")
        source = row["url"] if row["url"].startswith(("https://", "http://")) else ""
        talk = dict(slug=slug, source=source, paras=[], shots=[])
        apply_review(talk)
        info = catalog.get(source, {})
        kind = (info.get("type") or "talk").lower()
        if not kind.isalpha():
            raise ValueError(f"Invalid recording format for {slug}: {kind}")
        # A frame can be moved to a different paragraph during review.
        order = {p["number"]: i for i, p in enumerate(talk["paras"])}
        first = min(talk["shots"], key=lambda shot: order[shot["paragraph"]], default=None)
        entry = Entry(slug, talk["title"], kind, info.get("event", "").strip(),
                      info.get("participants", ""), row["date"], int(row["seconds"]), source, first)
        entries.append(entry)
        formats[kind].append(entry)
        write_transcript(out / slug, entry, talk)
    write_catalog(out, entries)
    for kind, group in formats.items():
        write_catalog(out, group, kind)


if __name__ == "__main__":
    build(Path(sys.argv[1]))

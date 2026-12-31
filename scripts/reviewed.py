"""Pair reviewed Markdown with the recording clock and stable paragraph IDs."""
import json
from pathlib import Path
from editorial import read

timings = {p.stem: p for p in Path("data/reviews/timings").glob("*.csv")}
inclusions = json.loads(Path("data/reviews/editorial.json").read_text())


def apply_review(talk):
    slug = talk["slug"]
    if slug not in timings:
        return
    md = Path("transcripts/markdown") / (slug + ".md")
    title, *blocks = md.read_text().strip().split("\n\n")
    if not title.startswith("# "):
        raise ValueError(f"Missing title in {md}")
    talk["title"] = title[2:]
    clock = read(timings[slug])
    paragraphs = []
    heading = None
    for block in blocks:
        if block.startswith("## "):
            if heading is not None:
                raise ValueError(f"Adjacent headings in {md}")
            heading = block[3:]
            continue
        if not block.strip() or len(paragraphs) >= len(clock):
            raise ValueError(f"Check paragraph timings for {slug}")
        row = clock[len(paragraphs)]
        p = dict(number=int(row["number"]), start=float(row["start"]),
                 end=float(row["end"]), match=float(row["match"]), text=block)
        if heading is not None:
            p["heading"] = heading
            heading = None
        paragraphs.append(p)
    if heading is not None or len(paragraphs) != len(clock):
        raise ValueError(f"Check paragraph timings for {slug}")
    retained = {p["number"] for p in paragraphs}
    if len(retained) != len(paragraphs):
        raise ValueError(f"Duplicate paragraph IDs for {slug}")
    talk["paras"][:] = paragraphs
    shots = talk["shots"]
    shots[:] = [s for s in shots if s["paragraph"] in retained]
    by_time = {s["time"]:s for s in shots}
    for time, description in inclusions.get(slug, {}).items():
        by_time[int(time)].update(keep=True, **description)

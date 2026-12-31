"""Apply transcript cuts and heading decisions to timed pilot material."""
import csv
from pathlib import Path

def read(path):
    if not path.exists(): return []
    with path.open() as f: return list(csv.DictReader(f))

def cut(slug, paragraphs, frames):
    start = next((r["first_words"] for r in read(Path("data/reviews/starts.csv")) if r["slug"]==slug),None)
    if not start: return
    first = next((i for i,p in enumerate(paragraphs) if p["text"].startswith(start)),None)
    if first is None: raise ValueError(f"Check speaker handoff for {slug}")
    del paragraphs[:first]
    frames[:] = [s for s in frames if float(s["time"]) >= float(paragraphs[0]["start"])]
    for s in frames:
        if int(s["paragraph"]) < int(paragraphs[0]["number"]):
            s["paragraph"] = paragraphs[0]["number"]

def dividers(slug, entries):
    times = {int(r["time"]) for r in entries}
    for row in read(Path("data/reviews/heading-repeats.csv")):
        if row["slug"]==slug and int(row["heading"]) in times:
            times.add(int(row["repeat"]))
    return times

def clean(talk):
    slug = talk["slug"]
    cut(slug,talk["paras"],talk["shots"])
    sections = read(Path("site/pilot")/slug/"sections.csv")
    if sections:
        titles = {int(r["paragraph"]):r["title"] for r in sections}
        for p in talk["paras"]:
            if p["number"] in titles: p["heading"]=titles[p["number"]]
        excluded = dividers(slug,sections)
        for s in talk["shots"]:
            if s["time"] in excluded: s["keep"]=False
    return talk

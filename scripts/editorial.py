"""Apply transcript cuts and heading decisions to timed pilot material."""
import csv
from pathlib import Path

def read(path):
    if not path.exists(): return []
    with path.open() as f: return list(csv.DictReader(f))

def cut(slug, paragraphs, frames):
    for edit in read(Path("data/reviews/cuts.csv")):
        if edit["slug"] != slug:
            continue
        a, b = float(edit["start"]), float(edit["end"])
        paragraphs[:] = [p for p in paragraphs if not a <= float(p["start"]) < b]
        frames[:] = [s for s in frames if not a <= float(s["time"]) < b]
        resume = next(p for p in paragraphs if float(p["start"]) >= b)
        resume["text"] = resume["text"].removeprefix(edit["resume_prefix"]).lstrip()
    start = next((r["first_words"] for r in read(Path("data/reviews/starts.csv")) if r["slug"]==slug),None)
    if not start: return
    first = next((i for i,p in enumerate(paragraphs) if spoken(p["text"]).startswith(start)),None)
    if first is None: raise ValueError(f"Check speaker handoff for {slug}")
    del paragraphs[:first]
    frames[:] = [s for s in frames if float(s["time"]) >= float(paragraphs[0]["start"])]
    for s in frames:
        if int(s["paragraph"]) < int(paragraphs[0]["number"]):
            s["paragraph"] = paragraphs[0]["number"]

def dividers(slug, entries):
    times = {int(r["time"]) for r in entries if r.get("source", "slide") == "slide"}
    for row in read(Path("data/reviews/heading-repeats.csv")):
        if row["slug"]==slug and int(row["heading"]) in times:
            times.add(int(row["repeat"]))
    return times

def clean(talk):
    slug = talk["slug"]
    cut(slug,talk["paras"],talk["shots"])
    speaker_text(slug, talk["paras"])
    sections = read(Path("site/pilot")/slug/"sections.csv")
    if sections:
        titles = {int(r["paragraph"]):r["title"] for r in sections}
        for p in talk["paras"]:
            if p["number"] in titles: p["heading"]=titles[p["number"]]
        excluded = dividers(slug,sections)
        for s in talk["shots"]:
            if s["time"] in excluded: s["keep"]=False
    return talk


def spoken(text):
    """Exclude speaker labels from alignment while retaining the spoken words."""
    import re
    return re.sub(r"(?m)^\*\*[^*\n]+:\*\* ", "", text).replace("\\\n", " ")


def transcript_blocks(path):
    return [b for b in path.read_text().strip().split("\n\n")[1:] if not b.startswith("## ")]


def speaker_text(slug, paragraphs):
    path = Path("transcripts/markdown") / (slug + ".md")
    if not path.exists():
        return
    blocks = transcript_blocks(path)
    if not any(spoken(block) != block for block in blocks):
        return
    headings = {}
    index = 0
    for block in path.read_text().strip().split("\n\n")[1:]:
        if block.startswith("## "):
            headings[index] = block[3:]
        else:
            index += 1
    # Match from the end because the original alignment may include a host intro.
    if len(blocks) > len(paragraphs):
        raise ValueError(f"Missing timed paragraphs in {slug}")
    for i, (p, block) in enumerate(zip(paragraphs[-len(blocks):], blocks)):
        if i in headings:
            p["heading"] = headings[i]
        if spoken(p["text"]).replace("— ", "—") != spoken(block).replace("— ", "—"):
            raise ValueError(f"Check speaker alignment for {slug} at {p['number']}")
        p["text"] = block

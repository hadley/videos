"""Pair reviewed Markdown with the recording clock and stable paragraph IDs."""
from pathlib import Path
from editorial import read

timings = {p.parent.name:p for p in Path("recordings").glob("*/timings.csv")}


conversations = {r["url"] for r in read(Path("data/talks.csv"))
                 if r["type"] in ("interview", "podcast", "discussion") and r["url"]}


def apply_review(talk):
    talk["compact"] = talk.get("source") in conversations
    slug = talk["slug"]
    if slug not in timings:
        return
    md = Path("recordings") / slug / "transcript.md"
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
    # Only selected frames are versioned. Retain local alternatives in the editor.
    by_time = {s["time"]:dict(s, keep=False) for s in talk["shots"]
               if s["paragraph"] in retained}
    selected = set()
    selection = md.parent/"screenshots.csv"
    if not selection.is_file():
        raise FileNotFoundError(selection)
    for shot in read(selection):
        for field in ("time", "paragraph", "anchor"):
            shot[field] = int(shot[field])
        t = shot["time"]
        if (t in selected or shot["paragraph"] not in retained or
                shot["image"] != f"images/{t:05}.jpg" or not (md.parent/shot["image"]).is_file()):
            raise ValueError(f"Invalid selected screenshot for {slug} at {t}")
        selected.add(t)
        by_time[t] = dict(shot, keep=True)
    talk["shots"][:] = [by_time[t] for t in sorted(by_time)]

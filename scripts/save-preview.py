"""Materialize a generated reader in its recording directory for Git review."""
import csv
import json
from pathlib import Path
import shutil
import sys
from regression import payload

def save(slug):
    site = Path("site/pilot") / slug
    dest = Path("recordings") / slug
    talk = payload(site/"talk.js")
    if talk["slug"] != slug or talk.get("edition") != "proofread":
        raise ValueError(f"Expected a proofread preview for {slug}")
    if any((dest/name).exists() for name in ("timings.csv","screenshots.csv","README.md","images")):
        raise ValueError(f"Already materialized: {slug}")
    work = Path("cache/previews")/slug
    state = json.loads((work/"status.json").read_text())
    if state["render"]["status"] != "ok":
        raise ValueError("Render must succeed first")
    from hashlib import sha256
    md = dest/"transcript.md"
    if sha256(md.read_bytes()).hexdigest() != state["render"]["inputs"][str(md)]:
        raise ValueError(f"Source changed since rendering: {slug}")
    parts = ["# "+talk["title"]]
    for p in talk["paras"]:
        if p.get("heading"):
            parts.append("## "+p["heading"])
        parts.append(p["text"])
    shots = [s for s in talk["shots"] if s["keep"]]
    import tempfile
    with tempfile.TemporaryDirectory(dir=work) as temp:
        stage = Path(temp)
        (stage/"transcript.md").write_text("\n\n".join(parts)+"\n")
        shutil.copyfile(site/"decisions.md", stage/"README.md")
        for name, records, fields in [
            ("timings.csv",talk["paras"],["number","start","end","match"]),
            ("screenshots.csv",shots,["image","time","paragraph","anchor","alt","caption"])
        ]:
            with (stage/name).open("w") as f:
                w = csv.DictWriter(f,fieldnames=fields,extrasaction="ignore",lineterminator="\n")
                w.writeheader()
                w.writerows(records)
        for shot in shots:
            if shot["image"] != f'images/{shot["time"]:05}.jpg':
                raise ValueError("Unexpected image path")
            (stage/"images").mkdir(exist_ok=True)
            shutil.copyfile(site/shot["image"],stage/shot["image"])
        shutil.copyfile(md,work/"before-review.md")
        for path in stage.iterdir():
            path.replace(dest/path.name)
    print(slug,len(talk["paras"]),len(shots))

if __name__ == "__main__":
    if not sys.argv[1:]:
        sys.exit("Supply one or more slugs")
    for slug in sys.argv[1:]:
        if Path(slug).name != slug or not slug[:4].isdigit():
            sys.exit("Invalid slug")
        save(slug)

"""Resume a manifest in order. Only the parent updates the offline catalog."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from download import identifier, slugs
from editorial import cut, read
from metrics import usage
from regression import payload
from publication import reviewed
from reviewed import apply_review, timings

site = Path("site/pilot")
cache = Path("cache/previews")
rows = {Path(r["media"]).stem:r for r in read(Path("recordings/index.csv"))}
sources = {slugs[identifier(r["url"])]:r for r in read(Path("data/talks.csv"))}
ids = {slug:key for key,slug in slugs.items()}
excluded = {"2019-advanced-r": "51-second book promo excluded after review"}
stages = ["transcribe", "edit", "time", "prepare", "proof", "sections", "select", "captions", "render"]


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(text)
    tmp.replace(path)


def digest(path):
    if not path.is_file():
        return None
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def plans(slug):
    folder = cache/slug
    raw = Path("recordings")/slug/"raw.txt"
    md = Path("recordings")/slug/"transcript.md"
    media = Path(rows[slug]["media"])
    timing = Path("cache/pilot")/(slug+".json")
    audio = media.suffix == ".mp3"
    paras = folder/"paragraphs.csv"
    shots = folder/"screenshots.csv"
    sections = folder/"sections.auto.csv"
    preview = folder/"preview.csv"
    review = Path("data/reviews")/(slug+".csv")
    r = ["Rscript"]
    uv = ["uv", "run"]
    if not raw.exists():
        yield "transcribe", r+["scripts/transcribe.R",slug], [media], [raw]
    if not md.exists():
        yield "edit", r+["scripts/edit.R",slug], [raw,Path("data/reviews/chunk-joins.csv")], [md]
    yield "time", uv+["scripts/pilot.py","time",slug], [media], [timing]
    yield "prepare", uv+["scripts/prepare-preview.py"], [
        raw,md,timing,Path("scripts/pilot.py"),Path("scripts/editorial.py"),
        Path("data/reviews/cuts.csv"),Path("data/reviews/starts.csv")
    ], [paras,preview if audio else shots]
    proof = folder/"proof.csv"
    yield "proof", r+["scripts/proof.R"], [paras,Path("scripts/edit.R"),Path("scripts/TRANSCRIPTS.md")], [proof]
    common = [paras,Path("scripts/compare-frames.R")] + ([] if audio else [shots])
    yield "sections", r+["scripts/sections.R"], common+[Path("data/reviews/sections")/(slug+".csv")]+[
        Path("scripts/"+name+".R") for name in ("conversation-headings","insert-sections","heading-prompt")
    ], [sections]
    if not audio:
        yield "select", r+["scripts/models-preview.R"], common+[sections,review,md], [folder/"selection.csv"]
        yield "captions", r+["scripts/models-captions.R"], [
            folder/"selection.csv",paras,Path("site/pilot/EDITORIAL.md")
        ], [preview]
    yield "render", [sys.executable,"scripts/models-preview.py"], [
        Path("data/reviews/cuts.csv"),Path("recordings/index.csv"),
        preview,paras,sections,md,proof,Path("scripts/reviewed.py"),Path("data/reviews/omissions.csv"),
        Path("data/reviews/sections")/(slug+".csv"),site/slug/"sections.csv",Path("scripts/editorial.py"),
        Path("data/reviews/headings")/(slug+".csv"),Path("data/reviews/heading-repeats.csv")
    ], [site/slug/name for name in ("decisions.html","decisions.md","talk.js")]


def publish(slug, outputs):
    build = cache/slug/"build"
    talk = payload(build/"talk.js")
    old = site/slug/"talk.js"
    if old.exists() and payload(old).get("edition") != "aligned":
        def keys(t):
            return [(p["number"],p["text"]) for p in t["paras"]]
        previous = payload(old)
        if keys(previous) != keys(talk):
            if slug in timings:
                apply_review(previous)
            elif any(r["slug"] == slug for r in read(Path("data/reviews/cuts.csv"))):
                cut(slug, previous["paras"], previous["shots"])
        if keys(previous) != keys(talk):
            raise ValueError("Review changed paragraph IDs before publishing")
    for shot in talk["shots"]:
        image = site/slug/shot["image"]
        if slug in timings and shot["keep"]:
            import shutil
            image.parent.mkdir(parents=True,exist_ok=True)
            src = timings[slug].parent/shot["image"]
            if digest(src) != digest(image):
                shutil.copyfile(src,image)
        if not image.is_file():
            raise ValueError(shot["image"])
    if slug in timings:
        write(timings[slug].parent/"README.md", (build/"decisions.md").read_text())
    for path in outputs:
        write(path, (build/path.name).read_text())


def local_draft(slug):
    folder = cache/slug
    path = site/slug/"talk.js"
    if path.exists() and payload(path).get("edition") != "aligned":
        return
    paras = read(folder/"paragraphs.csv")
    for para in paras:
        para["number"] = int(para["number"])
        for field in ("start","end","match"):
            para[field] = float(para[field])
    shots = read(folder/"screenshots.csv")
    for shot in shots:
        shot.update(time=int(shot["time"]),paragraph=int(shot["paragraph"]),keep=False)
    row = rows[slug]
    draft = dict(slug=slug, title=row["title"], source=row["url"], video=row["media"],
                 paras=paras, shots=shots, previous={}, sheets=[], edition="aligned")
    if path.exists() and payload(path)["paras"] != paras:
        raise ValueError("Review changed paragraphs before replacing draft")
    write(path,"window.recording = "+json.dumps(draft)+";")


def run(slug, args):
    if slug in excluded:
        raise ValueError(excluded[slug])
    if ids[slug] == "167119170":
        raise ValueError("Unverified archive recording")
    folder = cache/slug
    state = folder/"status.json"
    history = json.loads(state.read_text()) if state.exists() else {}
    fmt = sources.get(slug,{}).get("type","talk")
    for name, cmd, inputs, outputs in plans(slug):
        if slug in timings:
            if name != "render":
                continue
            recording = timings[slug].parent
            inputs = [recording/"transcript.md", timings[slug], recording/"screenshots.csv",
                      Path("scripts/reviewed.py"), folder/"preview.csv", *sorted((recording/"images").glob("*.jpg"))]
        if args.local and slug not in timings and name not in ("time","prepare"):
            continue
        if args.local and name == "prepare" and not all(p.exists() for p in inputs[:2]):
            print(slug,"waiting for transcript and Markdown")
            continue
        if args.stage and name != args.stage:
            continue
        if not args.dry_run:
            folder.mkdir(parents=True, exist_ok=True)
        inputs += [Path(x) for x in cmd if x.startswith("scripts/")]
        hashes = {str(p):digest(p) for p in inputs}
        hashes["format"] = fmt
        prior = history.get(name,{})
        if (not args.stage and prior.get("status") == "ok" and prior["inputs"] == hashes
                and (slug not in timings or digest(timings[slug].parent/"README.md") == digest(site/slug/"decisions.md"))
                and all(p.is_file() and digest(p) == prior["outputs"].get(str(p)) for p in outputs)):
            print(slug, name, "cached")
            continue
        if args.dry_run:
            print(slug, name, *outputs)
            continue
        start = time.monotonic()
        entry = history[name] = dict(inputs=hashes,command=cmd,status="running",usage=None)
        write(state,json.dumps(history,indent=2))
        try:
            print(slug,name,flush=True)
            env = dict(os.environ,TALK_DIR=str(folder),FORMAT=fmt)
            if args.local:
                env.update(HF_HUB_OFFLINE="1",UV_OFFLINE="1")
            subprocess.run(cmd,check=True,env=env)
            if name == "render":
                publish(slug,outputs)
            entry["outputs"] = {str(p):digest(p) for p in outputs}
            if not all(entry["outputs"].values()):
                raise ValueError("Missing stage output")
            entry["status"] = "ok"
        except Exception as exc:
            entry.update(status="failed",error=str(exc))
            raise
        finally:
            entry["usage"] = {model:d for (stage,model),d in usage(folder).items() if stage == name}
            entry["elapsed"] = round(time.monotonic()-start,2)
            write(state,json.dumps(history,indent=2))


def catalog():
    import csv
    listings = []
    queue = []
    for slug,row in rows.items():
        path = site/slug/"talk.js"
        status = "Awaiting processing" if row["status"] == "Complete" else row["status"]
        link = ""
        warnings = []
        if ids[slug] == "rEHKm3Z1zUE":
            status = "Check source"
            warnings.append("18-second musical clip with plots. Confirm inclusion.")
        if ids[slug] == "167119170":
            warnings.append("Local title card at 00:12 reads Shiny gadgets, Hadley Wickham, January 2016. Catalog date is estimated. Vimeo duration and slides unavailable.")
        images = headings = ""
        if slug in excluded:
            status = "Excluded"
            warnings.append(excluded[slug])
        elif path.exists():
            talk = payload(path)
            listings.append(dict(slug=slug,title=talk["title"],reviewed=slug in reviewed))
            status = "Reviewed" if slug in reviewed else "Needs review"
            if talk.get("edition") == "aligned":
                status = "Aligned draft"
            link = (site/"index.html").resolve().as_uri()+"?talk="+slug+"#read"
            images = sum(s["keep"] for s in talk["shots"])
            headings = sum("heading" in p for p in talk["paras"])
        paras = [] if slug in excluded else talk["paras"] if path.exists() else read(cache/slug/"paragraphs.csv")
        retained = {str(p["number"]) for p in paras}
        for p in paras:
            if float(p["match"]) < .75 or not 0 < float(p["end"])-float(p["start"]) <= 90:
                warnings.append("Check timing ¶"+str(p["number"]))
        for edit in read(cache/slug/"proof.csv"):
            if edit.get("uncertain") == "TRUE" and edit["number"] in retained:
                warnings.append("Check speaker ¶"+edit["number"])
        if paras and not link:
            status = "Aligned draft"
        state = cache/slug/"status.json"
        if state.exists():
            for stage,entry in json.loads(state.read_text()).items():
                if entry["status"] != "ok":
                    warnings.append(stage+" "+entry["status"])
        costs = usage(cache/slug)
        estimate = round(sum(d["usd"] for d in costs.values()),5) if costs else ""
        queue.append(dict(slug=slug,source_id=ids[slug],format=sources.get(slug,{}).get("type",""),
                          seconds=row["seconds"],status=status,link=link,sections=headings,
                          images=images,warnings=" | ".join(warnings),cost=estimate,review_minutes=""))
    write(site/"catalog.js","const talks = "+json.dumps(listings)+";")
    with (cache/"review.csv").open("w") as file:
        writer = csv.DictWriter(file,fieldnames=queue[0])
        writer.writeheader()
        writer.writerows(queue)


parser = argparse.ArgumentParser(description=__doc__)
group = parser.add_mutually_exclusive_group(required=True)
group.add_argument("slug",nargs="?")
group.add_argument("--manifest",type=Path)
group.add_argument("--published", action="store_true", help="Rebuild all illustrated recordings offline")
parser.add_argument("--local",action="store_true",help="Offline timing and draft alignment only")
parser.add_argument("--dry-run",action="store_true")
parser.add_argument("--resume",action="store_true",help="Reuse successful stages (default)")
parser.add_argument("--stage",choices=stages)
args = parser.parse_args()
jobs = sorted(timings) if args.published else (args.manifest.read_text().split() if args.manifest else [args.slug])
if not jobs or set(jobs)-rows.keys():
    parser.error("Expected exact recording slugs")
if not args.dry_run:
    cache.mkdir(parents=True,exist_ok=True)
failed = []
for slug in dict.fromkeys(jobs):
    try:
        run(slug,args)
        if args.local and not args.dry_run and slug not in timings and (cache/slug/"paragraphs.csv").exists():
            local_draft(slug)
    except Exception as error:
        print(slug,error,file=sys.stderr)
        failed.append(slug)
if not args.dry_run:
    catalog()
sys.exit(bool(failed))

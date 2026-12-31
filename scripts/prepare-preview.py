# /// script
# dependencies = ["opencv-python-headless","rapidfuzz","numpy"]
# ///
"""Align an edited pilot in a separate workspace, retaining the original review."""
import bisect, os, json
from editorial import read, cut
from pathlib import Path
import cv2
import pilot

folder = pilot.Path(os.environ["TALK_DIR"])
row = next(r for r in pilot.rows if pilot.Path(r["media"]).stem == folder.name)
folder.mkdir(parents=True,exist_ok=True)
original = pilot.root / folder.name
(original/"images").mkdir(parents=True,exist_ok=True)
if not (folder/"images").exists():
    (folder/"images").symlink_to((original/"images").resolve(),target_is_directory=True)
row["markdown"] = f"transcripts/markdown/{folder.name}.md"
paras = pilot.align(row)
# Retain paragraph keys and the existing review timeline across proofreading.
data = pilot.root / "data.js"
previous = []
if data.exists():
    previous = next((t["paras"] for t in json.loads(data.read_text().removeprefix("const talks = ").strip().removesuffix(";")) if t["slug"]==folder.name), [])
if len(previous)==len(paras):
    for p,old in zip(paras,previous):
        p["number"]=old["number"]
        if abs(p["start"]-old["start"]) < 10:
            p["start"]=old["start"]
starts = [p["start"] for p in paras]
assert starts == sorted(starts)
for i,p in enumerate(paras):
    p.update(number=p.get("number",i+1),end=starts[i+1] if i+1<len(starts) else int(row["seconds"]))
times = {int(s["time"]) for s in read(folder/"screenshots.csv")}
if (original/"screenshots.csv").exists():
    with (original/"screenshots.csv").open() as f:
        times.update(int(s["time"]) for s in pilot.csv.DictReader(f))
cuts = [r for r in read(Path("data/reviews/cuts.csv")) if r["slug"] == folder.name]
for edit in cuts:
    for p in paras:
        if p["start"] < float(edit["start"]) < p["end"]:
            p["end"] = float(edit["start"])
video = cv2.VideoCapture(row["media"])
for p in paras:
    a,b=p["start"],p["end"]
    if any(a<=t<b for t in times): continue
    t=round(a+.6*(b-a))
    path=folder/"images"/f"{t:05}.jpg"
    if not path.exists():
        video.set(cv2.CAP_PROP_POS_MSEC,t*1000)
        ok,frame=video.read()
        if not ok or not cv2.imwrite(str(path),frame): raise RuntimeError(path)
    times.add(t)
video.release()
frames = [dict(image=f"images/{t:05}.jpg",time=t,paragraph=paras[max(0,bisect.bisect_right(starts,t)-1)]["number"],keep=False,caption="",alt="") for t in sorted(times)]
cut(folder.name,paras,frames)
pilot.save_csv(folder/"paragraphs.csv",paras)
pilot.save_csv(folder/"screenshots.csv",frames)
print(len(frames),"candidates")

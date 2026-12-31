# /// script
# dependencies = ["opencv-python-headless","rapidfuzz","numpy"]
# ///
"""Align an edited pilot in a separate workspace, retaining the original review."""
import bisect, os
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
starts = [p["start"] for p in paras]
for i,p in enumerate(paras):
    p.update(number=i+1,end=starts[i+1] if i+1<len(starts) else int(row["seconds"]))
pilot.save_csv(folder/"paragraphs.csv",paras)
times = set()
if (original/"screenshots.csv").exists():
    with (original/"screenshots.csv").open() as f:
        times = {int(s["time"]) for s in pilot.csv.DictReader(f)}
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
pilot.save_csv(folder/"screenshots.csv",[dict(image=f"images/{t:05}.jpg",time=t,paragraph=max(1,bisect.bisect_right(starts,t)),keep=False,caption="",alt="") for t in sorted(times)])
print(len(times),"candidates")

"""Fill gaps after publishing a pilot. Run with uv run scripts/paragraph-frames.py SLUG."""
# /// script
# dependencies = ["opencv-python-headless"]
# ///
import csv
import sys
from pathlib import Path
import cv2

folder = Path("site/pilot") / sys.argv[1]
with (folder/"paragraphs.csv").open() as source:
    paragraphs = list(csv.DictReader(source))
with (folder/"screenshots.csv").open() as source:
    shots = list(csv.DictReader(source))
    covered = {int(row["paragraph"]) for row in shots}
    occupied = {int(row["time"]) for row in shots}
with (folder/"extra-frames.csv").open() as source:
    times = {int(row["time"]): row.get("paragraph","") for row in csv.DictReader(source)}
video = cv2.VideoCapture(str(next(Path("media").glob(folder.name+".*"))))
for row in paragraphs:
    if int(row["number"]) in covered:
        continue
    start,end = float(row["start"]),float(row["end"])
    second = int(start + .6*(end-start))
    second = next(t for t in sorted(range(int(start)+1,int(end)+1),key=lambda t:abs(t-second))
                  if t not in occupied and t not in times)
    path = folder/"images"/f"{second:05}.jpg"
    if not path.exists():
        video.set(cv2.CAP_PROP_POS_MSEC,second*1000)
        ok,frame = video.read()
        if not ok or not cv2.imwrite(str(path),frame):
            raise RuntimeError(path)
    times[second] = row["number"]
video.release()
with (folder/"extra-frames.csv").open("w") as output:
    output.write("time,paragraph\n")
    for t in sorted(times):
        output.write(f"{t},{times[t]}\n")

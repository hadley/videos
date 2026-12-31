"""Compare reviewed frames by timestamp and by slide identity for the 2007 talk."""
import csv
from pathlib import Path

slides = [[17,25],[33],[48,54],[60,69],[79,87],[94,100],[106,112,118],
          [126,132],[138],[150],[166,173],[180,186,192],[199,205,211],
          [219],[226,232,238],[249,255],[262],[271,277],[288],[299],[305]]
identity = {t:i for i,group in enumerate(slides) for t in group}

def read(path, field):
    with path.open() as f:
        return {int(r["time"]) for r in csv.DictReader(f) if r[field].lower()=="true"}

review = read(next(Path("data/reviews").glob("2007*.csv")), "keep")
reference = {identity[t] for t in review}
for mode in ["pair","joint","separate","slides"]:
    times = read(Path("cache/compare",mode+".csv"), "selected")
    chosen = {identity[t] for t in times}
    print(mode, len(times), len(times & review),len(chosen & reference),len(reference-chosen), len(times)-len(chosen),len(chosen-reference))

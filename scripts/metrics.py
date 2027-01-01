"""Summarize successful logged calls. Prices are USD per million tokens."""
from collections import defaultdict
from pathlib import Path
import csv
import json
from editorial import read

# Standard Terra and Decisions list prices, 2026-12-31. No retry estimates.
rates = {"gpt-6.1-terra": (1, 5, .05), "gpt-6-luna": (.10, 0, .01)}


def usage(folder):
    totals = defaultdict(lambda: dict(input=0, output=0, cached=0, usd=0.0, calls=0))
    for path in sorted((folder/"usage").glob("*.csv")):
        for row in read(path):
            model = row["model"]
            amounts = [int(row[k]) for k in ("input","output","cached")]
            bucket = totals[(row["stage"], model)]
            for k,n in zip(("input","output","cached"),amounts):
                bucket[k] += n
            bucket["calls"] += 1
            bucket["usd"] += sum(n*r for n,r in zip(amounts,rates[model])) / 1e6
    return totals


def report(manifest):
    rows = []
    for slug in manifest.read_text().splitlines():
        folder = Path("cache/previews")/slug
        state = json.loads((folder/"status.json").read_text())
        totals = usage(folder)
        for (stage,model),cost in totals.items():
            rows.append(dict(slug=slug,stage=stage,model=model,**cost))
        shots = read(Path("recordings")/slug/"screenshots.csv")
        print(slug,len(read(folder/"preview.csv")),len(shots),
              round(sum(x.get("elapsed",0) for x in state.values()),1),
              round(sum(x["usd"] for x in totals.values()),4))
    if not rows:
        raise ValueError("No usage records")
    with (Path("cache/previews")/(manifest.stem+"-usage.csv")).open("w") as file:
        writer = csv.DictWriter(file,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    for model in rates:
        print(model,round(sum(r["usd"] for r in rows if r["model"]==model),5))


if __name__ == "__main__":
    import sys
    report(Path(sys.argv[1]))

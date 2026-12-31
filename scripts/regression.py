"""Rebuild cached pilots without modifying their published data or browser keys."""
import json
from copy import deepcopy
from reviewed import apply_review, timings
import os
from pathlib import Path
import subprocess
import sys


def payload(path):
    return json.loads(path.read_text().split(" = ", 1)[1].strip().removesuffix(";"))


def check(slug, baseline):
    folder = Path("cache/previews") / slug
    subprocess.run([sys.executable, "scripts/models-preview.py"],
                   env=dict(os.environ, TALK_DIR=str(folder)), check=True)
    build = folder / "build"
    talk = payload(build / "talk.js")
    baseline = deepcopy(baseline)
    apply_review(baseline)
    for field in ["paras", "shots"]:
        if talk[field] != baseline[field]:
            old, new = baseline[field], talk[field]
            for a, b in zip(old, new):
                if a != b:
                    raise ValueError((slug, field, a.get("number"), [k for k in a.keys() | b.keys() if a.get(k) != b.get(k)]))
            raise ValueError((slug, field, len(old), len(new)))
    original = Path("site/pilot")/slug
    if slug not in timings or payload(original/"talk.js")["paras"] == baseline["paras"]:
        assert (build/"decisions.md").read_bytes() == (original/"decisions.md").read_bytes()
    for p in talk["paras"]:
        if "heading" in p:
            assert f'id="section-{p["number"]}"' in (build/"decisions.html").read_text()
    print("PASS", slug)


if __name__ == "__main__":
    baseline = {t["slug"]:t for t in payload(Path("site/pilot/data.js"))}
    failed = []
    for slug in Path("scripts/regression.txt").read_text().splitlines():
        try:
            check(slug, baseline[slug])
        except Exception as error:
            print(slug, repr(error))
            failed.append(slug)
    sys.exit(bool(failed))

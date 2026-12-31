"""Rebuild each illustrated recording and compare it with the committed reader."""
import json
import os
from pathlib import Path
import subprocess
import sys

from editorial import read
from reviewed import timings


def payload(path):
    return json.loads(path.read_text().split(" = ", 1)[1].strip().removesuffix(";"))


def check(slug):
    source = timings[slug].parent
    folder = Path("cache/previews") / slug
    subprocess.run([sys.executable, "scripts/models-preview.py"],
                   env=dict(os.environ, TALK_DIR=str(folder)), check=True)
    build = folder / "build"
    talk = payload(build / "talk.js")
    assert (build/"decisions.md").read_bytes() == (source/"README.md").read_bytes()
    selected = [s for s in talk["shots"] if s["keep"]]
    assert [s["image"] for s in selected] == [s["image"] for s in read(source/"screenshots.csv")]
    assert {source/s["image"] for s in selected} == set((source/"images").glob("*.jpg"))
    html = (build/"decisions.html").read_text()
    for p in talk["paras"]:
        if "heading" in p:
            assert f'id="section-{p["number"]}"' in html
    if slug.startswith("2016-managing-"):
        assert any(p.get("heading") == "Q&A" and p["number"] == 118 for p in talk["paras"])
    if slug.startswith("2026-analyzing-"):
        assert not any(426.16 <= p["start"] < 506.56 for p in talk["paras"])
    print("PASS", slug)


if __name__ == "__main__":
    failed = []
    for slug in sorted(set(timings) | set(Path("scripts/regression.txt").read_text().splitlines())):
        try:
            check(slug)
        except Exception as error:
            print(slug, repr(error))
            failed.append(slug)
    sys.exit(bool(failed))

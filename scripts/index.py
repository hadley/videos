"""Index retained media and check transcripts against recording durations."""
import csv
import json
import subprocess
from pathlib import Path
from download import identifier, slugs


def inspect_recording(row):
    key = row.get("local_id") or identifier(row["url"])
    archive = key == "167119170"
    key = slugs[key]
    files = [f for f in Path("media").glob(key + ".*")
             if len(f.suffixes) == 1 and f.suffix in {".webm", ".mkv", ".mp4", ".m4a", ".mp3"}]
    result = dict(date=row["date"], title=row["title"], url=row["url"],
                  media="", transcript="", markdown="", seconds="", words="", status="Missing media")
    if archive:
        result["url"] = "https://cloud.rstudio.com/resources/shiny-dev-con/building-interactive-tools-for-exploratory-data-analysis/"
    if not files:
        return result
    file = files[0]
    result["media"] = str(file)
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "format=duration:stream=codec_type", "-of", "json", str(file)],
                           capture_output=True, text=True)
    if probe.returncode:
        result["status"] = "Check media"
        return result
    info = json.loads(probe.stdout)
    seconds = round(float(info["format"]["duration"]))
    result["seconds"] = seconds
    streams = {s["codec_type"] for s in info["streams"]}
    flags = ["Check Gadgets archive match"] if archive else []
    if "audio" not in streams or ("video" not in streams and file.suffix != ".mp3"):
        flags.append("Check streams")
    if row["duration"] and abs(int(row["duration"]) - seconds) > 5:
        flags.append("Check duration")
    transcript = Path("recordings", key, "raw.txt")
    if transcript.exists():
        result["transcript"] = str(transcript)
        markdown = Path("recordings", key, "transcript.md")
        if markdown.exists():
            result["markdown"] = str(markdown)
        result["words"] = len(transcript.read_text().split())
        if not 30 < result["words"] * 60 / seconds < 260:
            flags.append("Check word count")
    else:
        flags.append("Awaiting transcript")
    result["status"] = ", ".join(flags) or "Complete"
    return result


if __name__ == "__main__":
    with open("data/talks.csv") as source:
        rows = [inspect_recording(row) for row in csv.DictReader(source)]
    for key, title in [
        ("my-research-interests", "My research interests"),
        ("creating-visualisations-with-r-and-ggplot2", "Creating visualisations with R and ggplot2"),
    ]:
        if Path("media", slugs[key] + ".mp4").exists():
            rows.append(inspect_recording(dict(local_id=key, title=title, date=slugs[key][:4], url="", duration="")))
    rows.sort(key=lambda row: row["date"])
    Path("cache").mkdir(exist_ok=True)
    with open("cache/index.csv", "w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    Path("cache/index.csv").replace("recordings/index.csv")
    from collections import Counter
    print(Counter(row["status"] for row in rows))

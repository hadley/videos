"""Download one local copy of each catalog recording. Run from the project root."""
import concurrent.futures
import csv
import subprocess
from pathlib import Path
from urllib.parse import urlsplit, parse_qs


with open("data/filenames.csv") as source:
    slugs = {row["source_id"]: row["slug"] for row in csv.DictReader(source)}


def identifier(url):
    parsed = urlsplit(url)
    return parse_qs(parsed.query).get("v", [parsed.path.rstrip("/").split("/")[-1]])[0]


def download(row):
    url = row["url"]
    key = identifier(url)
    name = slugs[key]
    if any(Path("media", name + "." + ext).exists()
           for ext in ["mp4", "webm", "mkv", "mp3", "m4a"]):
        return
    if "vimeo.com/" in url:
        url = "https://player.vimeo.com/video/" + key
    if key.startswith("sds-337-"):
        url = "https://traffic.megaphone.fm/SUPERDATASCIENCEPTYLTD3018542456.mp3"
    with open("cache/" + key + ".log", "w") as log:
        for formats in ["bv*[height<=720]+ba/b/bestvideo+bestaudio/ba",
                        "bv[ext=mp4][height<=720]+ba[ext=m4a]/b"]:
            status = subprocess.call([
                "uvx", "--from", "yt-dlp[default]", "yt-dlp", "--ignore-config",
                "--no-playlist", "--no-progress", "--no-update", "--socket-timeout", "25",
                "-f", formats, "-o", "media/" + name + ".%(ext)s", url
            ], stdout=log, stderr=log)
            if status == 0 or "youtube.com" not in url:
                break
    print(key, status, flush=True)


if __name__ == "__main__":
    for folder in ["cache/audio", "media", "transcripts"]:
        Path(folder).mkdir(exist_ok=True, parents=True)
    with open("data/talks.csv") as source, concurrent.futures.ThreadPoolExecutor(5) as pool:
        list(pool.map(download, csv.DictReader(source)))

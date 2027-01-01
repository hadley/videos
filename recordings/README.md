# Recordings

[The collection index](index.csv) lists every recording. Open a recording’s README to read its illustrated transcript. The selected images are included in Git.

## Editing a recording

- Keep `raw.txt` as the original transcription.
- Edit text, headings and speaker labels in `transcript.md`.
- Keep one row in `timings.csv` per spoken paragraph, in reading order. Times are seconds from the original recording. Keep existing paragraph IDs stable when removing paragraphs.
- Edit placements, alt text and captions in `screenshots.csv`. Each row names one selected JPEG under `images/`. The filename is the time in seconds, padded to five digits.
- Local notes and autosaves live in `review/`, which Git ignores.

From the repository root, run `sh scripts/preview.sh --published` with Python 3.11 or newer to refresh the illustrated READMEs and local readers offline. Run `python3 scripts/regression.py` to compare fresh renders against the READMEs. Open `Review.command` on macOS to start the review editor.

Recordings awaiting editing or illustration have only the available source files. Original media stays in `media/`, and unused frames stay in `cache/previews/`.

## Publishing to GitHub Pages

Select **GitHub Actions** under **Settings → Pages → Build and deployment** in the GitHub repository. Pushes to `main` publish the site. You can also run **Publish reviewed talks** from Actions on `main`.

Once a full batch is approved, add its manifest path to [publication.py](../scripts/publication.py) alongside the reviewed READMEs and images in the same commit. This also hides those talks from the default review queue. The public site includes only the illustrated transcripts, their referenced images and links to public recordings.

To preview from the repository root, choose a new output directory and run

```sh
uv run --with markdown-it-py==4.0.0 python scripts/pages.py cache/pages
python3 -m http.server 8000 --bind 127.0.0.1 --directory cache/pages
```

Open [the local site](http://127.0.0.1:8000/).

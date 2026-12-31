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

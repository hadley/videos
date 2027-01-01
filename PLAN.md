# Scaling illustrated transcripts to the full collection

Start with a small batch that tests the gaps in the pilot workflow. Once we know the cost, review time and error rate, process the rest in batches. Keep the six reviewed pilots as regression tests.

## Progress — 2027-01-01

| Status | Recordings | Evidence or next step |
|---|---:|---|
| Reviewed pilots | 6 | Regression checks passed, including the 2016 Q&A and TidyTuesday cut. |
| [Batch 1](scripts/first.txt) | 5 | Reviewed. Trimmed 20 acknowledgments in Episode 337 and removed the standalone acknowledgment at ¶94. Updated timings and kept the remaining paragraph IDs. |
| [Batch 2](scripts/second.txt) | 4 | Reviewed. Retained 144 paragraphs and 21 images. |
| [Batch 3](scripts/third.txt) | 5 | Reviewed. Retained 220 paragraphs and 113 images. |
| Excluded | 1 | Advanced R is a 51-second book promo. Kept the source and archived the preview locally. |
| [Batch 4](scripts/batches/04.txt) | 6 | Reviewed. Updated speaker names, trimmed acknowledgments, the cattle discussion and sponsor breaks. Approved 260 px caption-free interview images with desktop wrapping and mobile stacking. |
| [Batch 5](scripts/batches/05.txt) | 6 | Applied review notes and restored five openings. All six revised readers passed browser checks with 806 paragraphs and 95 images. Cuts approved. Show all changes expanded by default in future reviews, side by side, with Before on the left and After on the right. |
| [Batch 6](scripts/batches/06.txt) | 4 | Reviewed 140 screenshots. Removed the duplicate State of the Tidyverse upload and retained the alternate URL. |
| Queued | 32 | Five manifests totaling 25 h 37 min. |
| Clip on hold | 1 | Graphical inference (2018) is an 18-second musical clip with a plot overlay. Check inclusion separately from the 2013 talk. |
| Source on hold | 1 | Introducing Gadgets. The 00:12 title card identifies Hadley Wickham and January 2016. The catalog has no reference duration or slides to confirm the Vimeo match. |
| **Total** | **71** | All raw transcripts present. 36 reviewed readers with 912 images. All 36 passed regression and browser checks. |

- [x] Add [GitHub Pages publishing](.github/workflows/pages.yml) for reviewed manifests. Workflow lint passed and Chromium verified all 20 talks and 605 images locally. Pages uses the shared reader (commit `6014dad`). All 20 talks passed browser comparison with the review reader.
- [x] Resume five missing Gemini transcripts and check the joins. Corrections are in [chunk-joins.csv](data/reviews/chunk-joins.csv).
- [x] Add resumable stages, offline readers, local autosave and browser tests (commit `82e9f5f`).
- [x] Move all recordings to [per-recording directories](recordings/README.md) and track 471 selected frames. All 11 readers passed clean-checkout checks (commit `1cdf546`).
- [ ] Resolve remaining transcription uncertainties. State of the Tidyverse ¶58 matches the moderator on camera. Episode 337 ¶99 and ¶127 remain uncertain overlapping interjections. The other six timing flags match the surrounding dialogue.
- [ ] Measure usage by stage and review time. The first run logged 650,649 Decisions input tokens and 54,581 input / 33,683 output tokens for Terra proofreading. Gemini totals across the five resumed transcripts include cached chunks. Caption and heading charges and human review minutes are incomplete.
- [x] Add clickable format badges, listings for each format and screenshot previews. Verified navigation for all 26 reviewed recordings.
- [ ] Once all talks have been reviewed, add more tags beyond recording format and make them browsable from the index and transcript pages.
- [ ] Reconcile the [current index](recordings/index.csv) against reviewed outputs and unresolved issues.

### Batch 2 review

- Restored the opening questions to both conversations. Mac Slocum is identified on screen at 00:02. The R4DS video shows only Hadley in the sampled frames, so the other speaker is labeled Interviewer.
- R4DS ¶6 matches a second local pass over the audio. Verify the end of ¶54 at 27:34, marked unclear. Reduced the 14 nearly identical portraits to five.
- Replaced partially drawn slides in the S7 clip with completed examples. Retained the unused candidates locally.
- At standard list prices the logged calls cost approximately $0.156 for Terra and $0.015 for Decisions. No Gemini calls. Estimate excludes failed requests and manual review. Run `Rscript scripts/usage.R` for the original cache report or `python3 scripts/metrics.py scripts/second.txt` for the new request logs.

### Batch 3 review

- The dplyr section detector failed on repeated slides. Checked the slide sequence manually and placed Pipelines, Rcpp, NSE and Where next? at their spoken transitions. Q&A begins at ¶35. Verify who says the final thank you at ¶44.
- Rechecked all nine low-confidence paragraph starts with local speech recognition. Moved the start of Graphical Inference ¶8 to 02:14.64 and removed a second Questions heading. The first audience question is ¶50.
- Removed repeated slides, transition frames and redundant views of the same code. Added navigation to the Whole game and Cupcakes demos. The 2009 recording has no public URL and uses local playback.
- Logged list-price estimate is $0.349 for Terra and $0.046 for Decisions. No Gemini calls. Batches 2 and 3 together added about 15 MiB of recording directories. Browser checks passed on all ten new readers.

### Batch 6 review

- Rechecked the four remaining recordings and reduced 279 selected frames to 140. Preserved all explicit additions and removals. The dplyr tutorial now starts after the microphone check.
- Compared the two remaining Bilibili recordings against the 71-recording inventory using transcript overlap and sampled audio. The Future of Interactive Graphics in R (2011) and Expressing yourself with R (2017) are distinct. The latter is separate from Expressing yourself in R (2014).
- The Joy of Functional Programming and State of the Tidyverse each have one catalog entry with Bilibili as an alternate source.

### Next batches

| Manifest | Focus | Count | Duration |
|---|---|---:|---:|
| [Batch 4](scripts/batches/04.txt) | Interviews and video podcasts | 6 | 5 h 24 min |
| [Batch 5](scripts/batches/05.txt) | Discussions and extended Q&A | 6 | 5 h 45 min |
| [Batch 6](scripts/batches/06.txt) | Tutorials and recordings needing a format check | 4 | 2 h 54 min |
| [Batch 7](scripts/batches/07.txt) | Short talks | 6 | 2 h 25 min |
| [Batch 8](scripts/batches/08.txt) | Medium talks | 6 | 3 h 44 min |
| [Batch 9](scripts/batches/09.txt) | Keynotes | 7 | 5 h 36 min |
| [Batch 10](scripts/batches/10.txt) | Long talks | 6 | 5 h 27 min |
| [Batch 11](scripts/batches/11.txt) | Longest talks | 7 | 8 h 26 min |

Run `sh scripts/preview.sh --manifest scripts/batches/04.txt --dry-run` to inspect the next batch. Review the opening questions before processing. For each new recording, check the generated reader and run `python3 scripts/save-preview.py SLUG` once to move the preview into its recording directory. After editing, rerender with `sh scripts/preview.sh SLUG --stage render`. Verify with `python3 scripts/regression.py` and `node scripts/browser-check.cjs MANIFEST`. Keep working notes in the ignored review directory. Record human review time when available.

## Starting point

Inventory at commit `af2aed9`, from `transcripts/index.csv` and the local files.

| Recordings | Count | Work left |
|---|---:|---|
| Reviewed pilots | 6 | Protect existing edits, timings and links |
| Other recordings with Markdown | 60 | Apply the current editorial pass, align, illustrate and review |
| Introducing Gadgets | 1 | Verify the archive recording before using its transcript |
| Missing transcripts | 5 | Resume Gemini transcription, then run the same workflow |
| **Total** | **72** | **71 videos and one audio-only podcast** |

The 66 remaining recordings run for 44 h 40 min. Only 3 h 54 min still need transcription. Keep original recordings and raw transcripts unchanged.

## 1. Make one recording reproducible

- Use the year-prefixed slug in `recordings/index.csv` as the job key. Join metadata through `data/filenames.csv` and source IDs. The catalog has 69 entries. Two local recordings have no URL, and the Gadgets archive URL differs from its Vimeo entry. Allow local playback without a source link.
- Replace the six hard-coded prefixes in `scripts/pilot.py` and the implicit 2016 defaults with explicit recording selection. Extend `scripts/preview.sh` to run a single slug or a manifest of slugs, with a dry run, resume and a way to rerun a single stage.
- Record input hashes, prompt and model versions, stage status, elapsed time, usage, output paths and errors per recording. Reuse successful stages. A caption change should never trigger transcription.
- Write each recording into its own working directory. Validate before replacing its preview. Build the shared catalog once after each batch. The current renderer rewrites a shared `data.js`, so parallel renders can lose each other's updates. Load only the selected recording's data while preserving local file links.
- Keep reviewed Markdown, speaker labels, cuts, section placements and screenshot choices separate from generated suggestions. Merge by stable frame time and paragraph ID. Flag ambiguous matches for review. Preserve browser notes and exports before changing IDs.

## 2. Finish the source inventory

- Compare the opening, speaker, subject and duration of Introducing Gadgets against the catalog and available slides. If it is a different talk, keep the file, flag it and continue the other jobs.
- Resume only missing audio chunks for The Joy of Functional Programming, State of the Tidyverse, testthat 3.0.0, Journey through the tidyverse and the outstanding recording of I Wrote This Talk with an LLM. Use source IDs to distinguish similarly titled recordings.
- Use Gemini 3.5 Transcribe with the existing R vocabulary and terms from each recording's title and slides. Start with one transcription worker. Prior logs show rate limits. Respect retry delays, back off on repeated failures and save each successful chunk. Check for missing or repeated text across boundaries.

## 3. Run the editorial and visual stages

Follow [the transcript conventions](scripts/TRANSCRIPTS.md) and [the alt text guidance](site/pilot/EDITORIAL.md).

1. Use Terra through ellmer for proofreading. Retain technical detail, uncertainty, humor and original terminology. Apply the current opener and filler rules to older drafts. Start at the first substantive exchange, keeping the question that sets up the answer. Check code, numbers, names and substantial deletions against the source.
2. Align the edited text to local word timings. Preserve the original video clock through cuts. Flag weak matches, backwards timestamps and long unexplained gaps.
3. Check the actual format, including conversational demos and Q&A within otherwise single-speaker talks. Automate the speaker and closing-Q&A checks that required manual work in the pilots. Use transcript context and the recording, including visible name labels. Route uncertain turns to review.
4. Sample changes in the video and fill gaps so every spoken paragraph has a candidate where possible. Use Decisions for visual selection and redundancy. Prefer the earliest readable frame showing new information. Keep unused candidates available in the editor.
5. Use Terra for contextual alt text and captions on selected images. Generate the illustrated Markdown, standalone reader and review data from the same ordered paragraphs, headings and frames.

| Format | Headings and speakers | Screenshots |
|---|---|---|
| Talk, keynote or tutorial | Use slide section headings. Check every ending for audience Q&A. Insert the heading at the first question and label turns only in that section. | Keep useful plots, code, examples and demos. Drop divider slides represented by headings. |
| Interview, discussion or video podcast | Label speaker changes throughout. Use **Hadley** and known participant names. Place topic headings before the question that starts each subject. | Aim for one good frame per section, varying the composition. Without headings, aim for one every 10–15 minutes. |
| Conversational demo | Label turns throughout. Use meaningful topic changes when present. | Prioritize changes in code and output over participant portraits. |
| Audio-only podcast | Use the same conversation editing and headings. | Skip every image stage. |
| Short clip | Keep the natural structure. | Allow zero headings or images when nothing useful would be added. |

## 4. Roll out in batches

| Batch | Scope | Check before expanding |
|---|---|---|
| Regression | Six reviewed pilots, using cached results in a separate build | Compare paragraph IDs, headings, cuts, speaker labels, selected images and Markdown exports. Verify the 2016 Q&A link and the TidyTuesday audio cut. |
| First new batch | Tidy evaluation in 5 mins, An introduction to R7, What can we expect from tidyverse in 2019, the audio-only episode 337, and State of the Tidyverse | Exercise a tutorial, a talk, an interview, audio-only handling and a missing transcript. Review all five end to end. |
| Remaining 61 | Batches of 5–10, grouped by format and duration | Include a long recording and a multi-speaker discussion early. Continue independent jobs when an individual recording fails. |

Measure actual API usage, elapsed time, disk growth and human review minutes in the first batch. Forecast the remainder by format using audio minutes, transcript tokens, candidate frames and selected images. Report costs separately for Gemini, Decisions and Terra. Avoid extrapolating the screenshot density of live coding to interviews.

## 5. Review and completion

- For each recording, check the beginning, a middle transition and the end. Review all flagged alignment problems, uncertain speakers, Q&A boundaries, code changes and suspected duplicate screenshots.
- Automatically verify that every selected image loads and has alt text and a caption, every contents link reaches its heading, and editor Markdown exports match the standalone build. Test narrow and desktop layouts, zoom, direct links and reloads.
- Produce a review queue with a local link per recording, status, warnings, duration, section and image counts, and cost. Keep new outputs uncommitted until reviewed. Commit approved batches separately.
- Finish with a reconciliation against all 71 unique recordings. Each should have a reviewed output or a documented unresolved issue. List any exclusions explicitly.

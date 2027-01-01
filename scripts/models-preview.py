"""Build a separate reader for the Decisions-only selection."""
import csv, json
from reviewed import apply_review, timings
import re
from editorial import cut, dividers, speaker_text, read
import os
import html
from pathlib import Path

folder = Path(os.environ["TALK_DIR"])
output = folder / "build"
output.mkdir(parents=True,exist_ok=True)
original = Path("site/pilot") / folder.name
preview = folder / "preview.csv"
paragraphs = []
if folder.name not in timings and not preview.exists():
    raise FileNotFoundError(preview)
frames = read(preview)
if folder.name in timings:
    frames = [s for s in frames if (folder/s["image"]).is_file()]
with open("recordings/index.csv") as source:
    row = next(r for r in csv.DictReader(source) if Path(r["media"]).stem == folder.name)
url, title = row["url"], row["title"]
# Reviewed Markdown supplies headings. Slide timings still identify divider images.
sections = next((path for path in (
    Path("data/reviews/sections")/(folder.name+".csv"),
    original/"sections.csv", folder/"sections.auto.csv"
) if path.exists()), None)
entries = read(sections) if sections else []
if folder.name not in timings:
    with (folder/"paragraphs.csv").open() as source:
        paragraphs = list(csv.DictReader(source))
    original_ids = [p["number"] for p in paragraphs]
    cut(folder.name, paragraphs, frames)
    speaker_text(folder.name, paragraphs)
    if not (original/"sections.csv").exists() and any("heading" in p for p in paragraphs):
        entries = [dict(paragraph=p["number"],title=p["heading"],source="conversation",time=p["start"])
                   for p in paragraphs if "heading" in p]
    proof = folder/"proof.csv"
    if proof.exists() and not any("**" in p["text"] for p in paragraphs):
        with proof.open() as f:
            changes = list(csv.DictReader(f))
        # A cut added after proofreading can remove turns without changing their IDs.
        if [p["number"] for p in changes] == original_ids:
            retained = {p["number"] for p in paragraphs}
            changes = [p for p in changes if p["number"] in retained]
        if [p["number"] for p in paragraphs] != [p["number"] for p in changes]:
            raise ValueError("Mismatched proofread paragraph IDs")
        speaker = ""
        for p, edit in zip(paragraphs,changes):
            name = edit["speaker"].strip()
            p["text"] = edit["text"].strip()
            if not p["text"]:
                raise ValueError("Missing proofread text")
            if name and name != speaker and not p["text"].startswith("**"):
                p["text"] = f"**{name}:** " + p["text"]
            speaker = name
            if edit["qa"] == "TRUE" and not any(e["title"] == "Q&A" for e in entries):
                entries = [e for e in entries if e["paragraph"] != p["number"]]
                entries.append(dict(paragraph=p["number"],time=p["start"],title="Q&A",source="question"))
    # Repeated closing slides should not create a second Q&A section.
    if any(e.get("source") == "question" for e in entries):
        entries = [e for e in entries if e.get("source") == "question" or
                   e["title"].lower().rstrip(" ?") not in {"questions", "q&a", "questions and answers"}]
    if entries and entries[0].get("source") == "conversation":
        # Repeat the speaker name if a section opens in the middle of a turn.
        starts = {r["paragraph"] for r in entries}
        speaker = None
        for paragraph in paragraphs:
            text = paragraph["text"]
            if paragraph["number"] in starts and speaker and not text.startswith("**"):
                paragraph["text"] = speaker + " " + text
            labels = re.findall(r"(?m)^\*\*[^*\n]+:\*\*",text)
            if labels:
                speaker = labels[-1]
    overrides = Path("data/reviews/headings") / (folder.name + ".csv")
    if overrides.exists():
        with overrides.open() as source:
            moves = {}
            for r in csv.DictReader(source):
                if r.get("start"):
                    target = min(paragraphs,key=lambda p:abs(float(p["start"])-float(r["start"])))
                    moves[r["time"]] = target["number"]
                else:
                    moves[r["time"]] = r["paragraph"]
        for entry in entries:
            entry["paragraph"] = moves.get(entry["time"],entry["paragraph"])
excluded = dividers(folder.name, entries)
if folder.name in timings:
    entries = []
excluded.update(int(r["time"]) for r in read(Path("data/reviews/omissions.csv")) if r["slug"] == folder.name)
for frame in frames:
    if int(frame["time"]) in excluded: frame["keep"]="FALSE"
headings = {r["paragraph"]:r for r in entries}
assert len(headings)==len(entries) and headings.keys() <= {p["number"] for p in paragraphs}
# Publish the same text, headings and selection to the offline editor.
talk = dict(slug=folder.name,title=row["title"],source=url,video=row["media"],previous={},sheets=[])
for frame in frames:
    frame["keep"] = frame["keep"] == "TRUE"
    for field in ("time","paragraph","anchor"):
        frame[field] = int(frame[field])
for p in paragraphs:
    if p["number"] in headings:
        p["heading"] = headings[p["number"]]["title"]
    p["number"] = int(p["number"])
    for key in ("start","end","match"):
        p[key] = float(p[key])
talk.update(paras=paragraphs,shots=frames,draft=False,edition="proofread")
apply_review(talk)
title = talk["title"]
selected = [s for s in frames if s["keep"]]
assert all(s[k].strip() not in ("","NA") for s in selected for k in ("alt","caption"))
markdown = ["# "+title]
page = ['''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__ · Decisions</title>
<style>
body{background:#fcfbf7;color:#192f29;font:20px/1.55 Georgia,serif;margin:0}
main{max-width:660px;margin:auto;padding:26px 22px 90px}
nav,figcaption,small,a{font:14px/1.5 system-ui;color:#53675d}
nav{border-bottom:1px solid #d6dfd6;padding-bottom:14px}
a{color:#11634c;text-decoration:none}a:hover{text-decoration:underline}
h1{font:normal clamp(32px,5vw,46px)/1.1 Georgia;letter-spacing:-1.4px;margin:30px 0 12px}
p{position:relative}small{display:block}figure{margin:24px 0 34px}
img{width:100%;display:block;border-radius:4px}
figcaption{margin-top:7px}figcaption a{margin-right:10px}
.speaker{display:block;color:#175a48;font:600 15px/1.6 system-ui;margin-top:16px}
code{font-size:.83em}
@media(min-width:900px){small{position:absolute;right:104%;top:4px;white-space:nowrap}}
</style><link rel="stylesheet" href="../zoom.css"><link rel="stylesheet" href="../sections.css"><script defer src="../zoom.js"></script><body class="reader"><main><nav><a href="../index.html?talk=__SLUG__#read">Review editor ↗</a></nav>
<h1>__TITLE__</h1>''']
page[0] = page[0].replace("__TITLE__",html.escape(title)).replace("__SLUG__",folder.name)
def stamp(t):
    if not url or row["media"].endswith(".mp3"):
        return f'<a href="../../../{row["media"]}#t={t}">{t//60}:{t%60:02} ↗</a>'
    link = url + (f"#t={t}s" if "vimeo.com" in url else f"&t={t}s")
    return f'<a target="_blank" href="{html.escape(link)}">{t//60}:{t%60:02} ↗</a>'
page.append(f'<nav>Hadley Wickham · {row["date"][:4]} · Decisions selected {len(selected)} screenshots</nav>')
for p in paragraphs:
    n=p["number"]
    if "heading" in p:
        title=p["heading"]
        markdown.append("## "+title)
        page.append(f'<h2 id="section-{n}">{html.escape(title)}</h2>')
    markdown.append(p['text'])
    prose = ''.join('<code>'+html.escape(v)+'</code>' if i%2 else html.escape(v)
                    for i,v in enumerate(p['text'].split('`')))
    prose = re.sub(r"(?m)^\*\*([^*\n]+):\*\* ", r'<strong class="speaker">\1</strong>', prose.replace("\\\n", "\n"))
    page.append(f'<p id="p{p["number"]}"><small>{stamp(int(float(p["start"])))}</small>{prose}</p>')
    for s in selected:
        if s["paragraph"]!=p["number"]:
            continue
        t=int(s["time"])
        alt=s["alt"].replace("[",r"\[").replace("]",r"\]")
        markdown.append(f"![{alt}]({s['image']})")
        if not talk["compact"]:
            markdown.append(s["caption"])
        image_root = timings[folder.name].parent if folder.name in timings else folder
        assert (image_root/s["image"]).is_file() and s["alt"] and s["caption"]
        caption = "" if talk["compact"] else f'<figcaption>{stamp(t)}{html.escape(s["caption"])}</figcaption>'
        size = ' style="max-width:340px;margin-inline:auto"' if talk["compact"] else ""
        page.append(f'''<figure id="frame-{t}"{size}><a target="_blank" href="{s['image']}"><img loading="lazy" src="{s['image']}" alt="{html.escape(s['alt'])}"></a>{caption}</figure>''')
assert len(selected)==sum(x.startswith('<figure') for x in page)
(output/'decisions.html').write_text('\n'.join(page)+ '</main><script src="../sections.js"></script><script>addContents(document.querySelector("main"),document.querySelector("main>nav:last-of-type"))</script></html>')
(output/'decisions.md').write_text('\n\n'.join(markdown)+'\n')
print(len(selected))

(output/"talk.js").write_text("window.recording = "+json.dumps(talk)+";")

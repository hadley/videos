"""Build a separate reader for the Decisions-only selection."""
import csv
import html
from pathlib import Path

folder = next(Path("site/pilot").glob("2016-*"))
with (folder/"paragraphs.csv").open() as source:
    paragraphs = list(csv.DictReader(source))
with open("cache/models-review/preview.csv") as source:
    selected = [r for r in csv.DictReader(source) if r["keep"]=="TRUE"]
with open("transcripts/index.csv") as source:
    url = next(r["url"] for r in csv.DictReader(source) if Path(r["media"]).stem == folder.name)
# Reviewed headings take precedence over automatic suggestions.
sections = folder/"sections.csv"
if not sections.exists():
    sections = folder/"sections.auto.csv"
with sections.open() as source:
    headings = {r["paragraph"]:r for r in csv.DictReader(source)}
markdown = ["# Managing many models with R"]
page = ['''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Managing many models with R · Decisions</title>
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
code{font-size:.83em}
@media(min-width:900px){small{position:absolute;right:104%;top:4px;white-space:nowrap}}
</style><main><nav><a href="../index.html?talk=2016-managing-many-models-with-r#read">Reviewed version ↗</a></nav>
<h1>Managing many models with R</h1>''']
def stamp(t):
    return f'<a target="_blank" href="{html.escape(url)}&amp;t={t}s">{t//60}:{t%60:02} ↗</a>'
page.append(f'<nav>Hadley Wickham · 2016 · Decisions selected {len(selected)} screenshots</nav>')
page.append('<nav>'+' · '.join(f'<a href="#section-{n}">{html.escape(h["title"])}</a>' for n,h in headings.items())+'</nav>')
for p in paragraphs:
    n=p["number"]
    if n in headings:
        title=headings[n]["title"]
        markdown.append("## "+title)
        page.append(f'<h2 id="section-{n}">{html.escape(title)}</h2>')
    markdown.append(p['text'])
    prose = ''.join('<code>'+html.escape(v)+'</code>' if i%2 else html.escape(v)
                    for i,v in enumerate(p['text'].split('`')))
    page.append(f'<p id="p{p["number"]}"><small>{stamp(int(float(p["start"])))}</small>{prose}</p>')
    for s in selected:
        if s["paragraph"]!=p["number"]:
            continue
        t=int(s["time"])
        alt=s["alt"].replace("[",r"\[").replace("]",r"\]")
        markdown.extend([f"![{alt}]({s['image']})",s["caption"]])
        assert (folder/s["image"]).is_file() and s['alt'] and s['caption']
        page.append(f'''<figure id="frame-{t}"><a target="_blank" href="{s['image']}"><img loading="lazy" src="{s['image']}" alt="{html.escape(s['alt'])}"></a><figcaption>{stamp(t)}{html.escape(s['caption'])}</figcaption></figure>''')
assert len(selected)==sum(x.startswith('<figure') for x in page)
(folder/'decisions.html').write_text('\n'.join(page)+ '</main></html>')
(folder/'decisions.md').write_text('\n\n'.join(markdown)+'\n')
print(len(selected))

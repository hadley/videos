# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["parakeet-mlx", "rapidfuzz", "opencv-python-headless", "pillow"]
# ///
import csv
from editorial import clean, spoken as spoken_text, transcript_blocks
import json
import re
import subprocess
import sys
from pathlib import Path

prefixes = ('2007-', '2011-tidy-', '2014-interview-strata', '2016-managing-', '2026-analyzing-', '2025-spreadsheets-')
with open('transcripts/index.csv') as source:
    rows = [r for r in csv.DictReader(source) if Path(r['media']).stem.startswith(prefixes)]
cache = Path('cache/pilot')
cache.mkdir(parents=True, exist_ok=True)
root = Path('site/pilot')
root.mkdir(parents=True, exist_ok=True)


def timings():
    import parakeet_mlx
    model = parakeet_mlx.from_pretrained('mlx-community/parakeet-tdt-0.6b-v3')
    for row in rows:
        target = cache / (Path(row['media']).stem + '.json')
        if target.exists():
            continue
        print(target, flush=True)
        result = model.transcribe(row['media'], chunk_duration=90, overlap_duration=10)
        sentences = [[[t.text, float(t.start), float(t.end)] for t in s.tokens] for s in result.sentences]
        target.write_text(json.dumps(sentences))


if __name__ == '__main__' and 'time' in sys.argv:
    timings()


def frames(row):
    import cv2
    import numpy as np
    slug = Path(row['media']).stem
    directory = root / slug / 'images'
    directory.mkdir(exist_ok=True, parents=True)
    demo = slug.startswith('2026')
    interview = slug.startswith('2014')
    process = subprocess.Popen(['ffmpeg','-loglevel','fatal','-i',row['media'],'-an',
                                '-vf','fps=2,scale=240:136,format=gray','-f','rawvideo','-'],
                               stdout=subprocess.PIPE)
    samples = []
    while block := process.stdout.read(240*136):
        samples.append(np.frombuffer(block,dtype=np.uint8).reshape(136,240))
    if process.wait():
        raise RuntimeError(slug)
    def change(a,b):
        diff = cv2.absdiff(a,b)
        if demo:
            diff = diff[:112,:195]
        return (diff > 28).mean()
    candidates = []
    previous = -1000
    recent = []
    for i in range(4,len(samples)-4,2):
        image = samples[i]
        if image.std()<8 or change(image,samples[i+2]) > .08:
            continue
        if i-previous < (300 if interview else 24 if demo else 12):
            continue
        if recent and min(change(image,past) for past in recent[-8:]) < (.013 if demo else .047):
            continue
        recent.append(image)
        previous = i
        candidates.append(i/2)
    print(slug,len(candidates),flush=True)
    player = cv2.VideoCapture(row['media'])
    for t in candidates:
        path = directory / f'{int(t):05}.jpg'
        if not path.exists():
            player.set(cv2.CAP_PROP_POS_MSEC,t*1000)
            ok, frame = player.read()
            if not ok or not cv2.imwrite(str(path),frame):
                raise RuntimeError(path)
    player.release()
    (cache / (slug+'.frames')).write_text(json.dumps(candidates))


if __name__ == '__main__' and 'frames' in sys.argv:
    for row in rows:
        frames(row)


def words(text):
    return re.findall(r"[^\W_]+",text.casefold().replace("’","").replace("'",""))


def align(row):
    from rapidfuzz.distance import Levenshtein
    import numpy as np
    slug = Path(row['media']).stem
    sentences = json.loads((cache/(slug+'.json')).read_text())
    spoken, times, draft = [], [], []
    for sentence in sentences:
        draft.append(''.join(t[0] for t in sentence).strip())
        units = []
        for piece,start,end in sentence:
            if not units or piece.startswith(' '):
                units.append([piece,start])
            else:
                units[-1][0] += piece
        for piece,start in units:
            spoken.extend(words(piece))
            times.extend([start]*len(words(piece)))
    if row['markdown']:
        paragraphs = transcript_blocks(Path(row['markdown']))
        raw = words(Path(row['transcript']).read_text())
    else:
        paragraphs = [' '.join(draft[i:i+4]) for i in range(0,len(draft),4)]
        raw = spoken
    def matches(a,b):
        return {j+k:i+k for i,j,n in Levenshtein.opcodes(a,b).as_matching_blocks() for k in range(n)}
    anchors = matches(spoken,raw)
    edited = [words(spoken_text(p)) for p in paragraphs]
    offsets = matches(raw,[w for group in edited for w in group])
    pairs = sorted((i,times[anchors[j]]) for i,j in offsets.items() if j in anchors)
    axis,dates = zip(*pairs)
    dates = np.maximum.accumulate(dates)
    positions = set(axis)
    result = []
    start = 0
    for p,group in zip(paragraphs,edited):
        if not group:
            continue
        t = round(float(np.interp(start,axis,dates)),2)
        confidence = sum(i in positions for i in range(start,start+len(group)))/len(group)
        result.append(dict(start=t,match=round(confidence,2),text=p))
        start += len(group)
    print(slug,len(result),round(len(pairs)/start,2),dates[-1],flush=True)
    return result


if __name__ == '__main__' and 'align' in sys.argv:
    for row in rows:
        (cache/(Path(row['media']).stem+'.aligned')).write_text(json.dumps(align(row)))


def save_csv(path,records):
    with path.open('w',newline='') as file:
        writer = csv.DictWriter(file,fieldnames=records[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)


def publish(row):
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    from bisect import bisect_right
    slug = Path(row['media']).stem
    folder = root / slug
    times = json.loads((cache/(slug+'.frames')).read_text())
    extra = folder/'extra-frames.csv'
    anchors = {}
    if extra.exists():
        with extra.open() as source:
            anchors = {int(r['time']): r.get('paragraph') for r in csv.DictReader(source)}
            times = sorted(set(times).union(anchors))
    paragraphs = json.loads((cache/(slug+'.aligned')).read_text())
    starts = [p['start'] for p in paragraphs]
    for i,p in enumerate(paragraphs):
        p['end'] = starts[i+1] if i+1<len(starts) else int(row['seconds'])
        p['number'] = i+1
    save_csv(folder/'paragraphs.csv',paragraphs)
    shots = []
    recent = []
    for t in times:
        name = f'images/{int(t):05}.jpg'
        image = cv2.imread(str(folder/name),0)
        if slug.startswith('2011') and not anchors.get(t):
            small = cv2.resize(image,(200,112),interpolation=cv2.INTER_AREA)
            roi = small[10:84,38:115]
            # Compare slide detail within the projected area, away from presenter motion.
            detail = roi.astype(float) - cv2.GaussianBlur(roi,(11,11),0)
            if detail.std()<3:
                continue
            signature = cv2.resize(abs(detail),(16,10),interpolation=cv2.INTER_AREA)
            if any(np.corrcoef(signature.flatten(),prev)[0,1]>.68 for prev in recent[-6:]):
                continue
            recent.append(signature.flatten())
        paragraph = int(anchors.get(t) or max(1,bisect_right(starts,t)))
        shots.append(dict(image=name,time=int(t),paragraph=paragraph,keep=not slug.startswith('2014'),caption=''))
    print(slug,len(shots))
    # Start with a sparse selection. Keep all candidates available for review.
    previous = -100
    used = set()
    for shot in shots:
        paragraph = shot['paragraph']
        shot['keep'] = (shot['keep'] and paragraph not in used and
                        shot['time'] >= 8 and shot['time']-previous >= (20 if slug.startswith('2007') else 65))
        if shot['keep']:
            used.add(paragraph)
            previous = shot['time']
    decisions = folder/'decisions.csv'
    if decisions.exists():
        with decisions.open() as source:
            picks = {int(r['time']): r for r in csv.DictReader(source)}
        with (root/'selection-edits.csv').open() as source:
            edits = {int(r['time']): r for r in csv.DictReader(source) if r['slug']==slug}
        for shot in shots:
            t = shot['time']
            pick = picks.get(t)
            shot['previousKeep'] = shot['keep']
            shot['previousParagraph'] = shot['paragraph']
            shot['keep'] = bool(pick)
            shot['confidence'] = float(pick['confidence']) if pick else ''
            if pick:
                shot['paragraph'] = int(pick['paragraph'])
            if t in edits:
                shot['keep'] = bool(edits[t]['paragraph'])
                if shot['keep']:
                    shot['paragraph'] = int(edits[t]['paragraph'])
    editorial = root / 'editorial.csv'
    annotations = {}
    if editorial.exists():
        with editorial.open() as source:
            annotations = {int(r['time']): r for r in csv.DictReader(source) if r['slug']==slug}
    for shot in shots:
        shot['initialKeep'] = shot['keep']
        shot['initialParagraph'] = shot['paragraph']
        shot['alt'] = ''
        entry = annotations.get(shot['time'])
        if entry and shot['keep']:
            shot.update(keep=entry['keep']=='TRUE', paragraph=int(entry['paragraph']),
                        caption=entry['caption'], alt=entry['alt'])
    final_edits = folder/'final-edits.csv'
    if final_edits.exists():
        with final_edits.open() as source:
            overrides = {int(r['time']): r for r in csv.DictReader(source)}
        for shot in shots:
            override = overrides.get(shot['time'])
            if override:
                shot['keep'] = True
                shot['paragraph'] = int(override['paragraph'])
                for field in ('caption','alt'):
                    if override[field]:
                        shot[field] = override[field]
    review_path = Path('data/reviews') / (slug + '.csv')
    if review_path.exists():
        with review_path.open() as source:
            reviews = {r['image']: r for r in csv.DictReader(source)}
        for shot in shots:
            reviewed = reviews.get(shot['image'])
            shot['reviewed'] = bool(reviewed)
            if reviewed:
                shot['keep'] = reviewed['keep'].lower() == 'true'
                shot['paragraph'] = int(reviewed['paragraph'])
                for field in ('caption', 'alt'):
                    if reviewed[field].strip():
                        shot[field] = reviewed[field]
    illustrated = ['# '+row['title']]
    if not row['markdown']:
        illustrated.append('*Draft transcript from Parakeet*')
    for p in paragraphs:
        illustrated.append(p['text'])
        for shot in shots:
            if shot['keep'] and shot['paragraph']==p['number']:
                t = shot['time']
                alt = shot['alt'] or f"Frame at {t//60}:{t%60:02}"
                alt = alt.replace('[',r'\[').replace(']',r'\]')
                illustrated.append(f"![{alt}]({shot['image']})")
                if shot['caption']:
                    illustrated.append(shot['caption'])
    (folder/'index.md').write_text('\n\n'.join(illustrated)+'\n')
    save_csv(folder/'screenshots.csv',shots)
    sheets = []
    for offset in range(0,len(shots),24):
        sheet = Image.new('RGB',(1280,6*210),'#152922')
        pen = ImageDraw.Draw(sheet)
        font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
        for i,shot in enumerate(shots[offset:offset+24]):
            thumb = Image.open(folder/shot['image'])
            thumb.thumbnail((312,176))
            x,y=i%4*320,i//4*210
            sheet.paste(thumb,(x+160-thumb.width//2,y))
            t=shot['time']
            pen.text((x+8,y+179),f"{t//60}:{t%60:02}     ¶ {shot['paragraph']}",font=font)
        name = f'sheet-{offset//24+1:02}.jpg'
        sheet.save(folder/name,quality=88)
        sheets.append(name)
    video = {'2016':'cache/pilot/player/models.mp4','2026':'cache/pilot/player/demo.mp4'}.get(slug[:4],row['media'])
    previous_path = folder/'previous.json'
    previous_defaults = json.loads(previous_path.read_text()) if previous_path.exists() else {}
    return dict(slug=slug,previous=previous_defaults,title=row['title'],source=row['url'],video=video,paras=paragraphs,shots=shots,sheets=sheets,draft=not row['markdown'])


def players():
    player = cache / 'player'
    player.mkdir(exist_ok=True)
    for row, name, codec in [(rows[3], 'models', ['-c:v','copy']),
                             (next(r for r in rows if Path(r['media']).stem.startswith('2026-analyzing-')), 'demo', ['-c:v','h264_videotoolbox','-b:v','1800k'])]:
        target = player / (name+'.mp4')
        if not target.exists():
            temp = target.with_suffix('.part.mp4')
            subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',row['media'],
                            *codec,'-c:a','aac',str(temp)],check=True)
            temp.replace(target)


if __name__ == '__main__' and 'publish' in sys.argv:
    players()
    (root/'data.js').write_text('const talks = '+json.dumps([clean(publish(r)) for r in rows])+';')

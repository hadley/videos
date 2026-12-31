# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["parakeet-mlx", "rapidfuzz", "opencv-python-headless", "pillow"]
# ///
import csv
from editorial import spoken as spoken_text, transcript_blocks
import json
import re
import subprocess
import sys
from pathlib import Path

with open('recordings/index.csv') as source:
    rows = list(csv.DictReader(source))
if __name__ == '__main__':
    action, slug = sys.argv[1:]
    rows = [r for r in rows if Path(r['media']).stem == slug]
    if len(rows) != 1 or action not in ('time', 'frames', 'align'):
        sys.exit("Expected time, frames or align and one exact slug")
cache = Path('cache/pilot')
cache.mkdir(parents=True, exist_ok=True)
root = Path('site/pilot')
root.mkdir(parents=True, exist_ok=True)


def timings():
    import parakeet_mlx

    for row in rows:
        target = cache / (Path(row['media']).stem + '.json')
        if target.exists():
            continue
        model = parakeet_mlx.from_pretrained('mlx-community/parakeet-tdt-0.6b-v3')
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
    directory = Path('cache/previews') / slug / 'images'
    directory.mkdir(exist_ok=True, parents=True)
    import os
    demo = os.getenv('FORMAT') == 'demo'
    interview = os.getenv('FORMAT') in ('interview','podcast','discussion')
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

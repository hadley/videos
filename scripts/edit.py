import concurrent.futures
import subprocess
from pathlib import Path

def worker(index):
    with open(f"cache/edit-{index}.log","w") as log:
        subprocess.run(["Rscript","scripts/edit.R",str(index),"5"],stdout=log,stderr=log,check=True)

if __name__=="__main__":
    for folder in ["cache/edits","transcripts/markdown"]:
        Path(folder).mkdir(parents=True,exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        list(pool.map(worker,range(1,6)))

"""Manifests approved for the public site and hidden by default in review."""
from pathlib import Path

manifests = ["scripts/regression.txt", "scripts/first.txt", "scripts/second.txt", "scripts/third.txt", "scripts/batches/04.txt", "scripts/batches/05.txt", "scripts/batches/06.txt"]
reviewed = {slug for name in manifests for slug in Path(name).read_text().splitlines()}

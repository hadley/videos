"""Local write-only companion for the file:// review editor."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json
import os
import secrets
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
site = root / "site/pilot"
if not (site/"catalog.js").exists():
    subprocess.run([sys.executable, "scripts/batch.py", "--published"], cwd=root, check=True)
def published_slugs():
    source = (site/"catalog.js").read_text()
    catalog = json.loads(source.split(" = ",1)[1].strip().rstrip(";"))
    return {t["slug"] for t in catalog if Path(t["slug"]).name == t["slug"] and t["slug"][:4].isdigit()}


token = secrets.token_urlsafe(32)
destination = root / "recordings"


def save(data):
    slug = data["slug"]
    if slug not in published_slugs() or not all(isinstance(data[k],str) for k in ("markdown","csv","notes")):
        raise ValueError("Unknown recording or invalid files")
    folder = destination / slug / "review"
    folder.mkdir(parents=True, exist_ok=True)
    for name, key in [("transcript.md","markdown"), ("decisions.csv","csv"), ("notes.md","notes")]:
        with tempfile.NamedTemporaryFile(mode="w",dir=folder,delete=False,encoding="utf-8") as f:
            f.write(data[key])
        os.replace(f.name,folder/name)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def allowed(self):
        return self.path == "/"+token and self.headers.get("Origin") == "null"

    def reply(self, status):
        self.send_response(status)
        self.send_header("Access-Control-Allow-Origin","null")
        self.send_header("Access-Control-Allow-Methods","POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers","Content-Type")
        self.send_header("Access-Control-Allow-Private-Network","true")
        self.end_headers()

    def do_OPTIONS(self):
        self.reply(204 if self.allowed() else 403)

    def do_POST(self):
        if not self.allowed():
            return self.reply(403)
        try:
            length = int(self.headers["Content-Length"])
            if not 0 < length <= 8_000_000:
                return self.reply(413)
            save(json.loads(self.rfile.read(length)))
        except (KeyError, TypeError, ValueError):
            return self.reply(400)
        except OSError as error:
            print(error, file=sys.stderr)
            return self.reply(500)
        self.reply(204)


if __name__ == "__main__":
    config = site/"live.js"
    with HTTPServer(("127.0.0.1",0), Handler) as server:
        endpoint = f"http://127.0.0.1:{server.server_port}/{token}"
        config.write_text("window.reviewEndpoint = "+json.dumps(endpoint)+";")
        print("Review autosave is running. Leave this window open.",flush=True)
        if "--no-open" not in sys.argv:
            subprocess.run(["open",str(site/"index.html")],check=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

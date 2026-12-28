"""Check the real static entry points without installing browser dependencies."""
import posixpath
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode("utf-8").rstrip("\0").split("\0")
tracked = set(paths)
sources = [p for p in paths if not p.startswith("node_modules/") and not p.startswith("checks/")]

class References(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.page = page
        self.missing = []
        self.checked = 0
        self.external = 0

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ("href", "src") or not value:
                continue
            url = urlsplit(value)
            if url.scheme or url.netloc:
                self.external += 1
                continue
            if not url.path:
                continue
            target = unquote(url.path)
            target = posixpath.normpath(posixpath.join(posixpath.dirname(self.page), target)) if not target.startswith("/") else target.lstrip("/")
            self.checked += 1
            if target not in tracked or not (ROOT / target).is_file():
                self.missing.append(f"{self.page}:{self.getpos()[0]}: unresolved local {key} {target}")

def main():
    pages = sorted(p for p in sources if p.endswith(".html"))
    if "index.html" not in pages:
        raise SystemExit("Missing tracked index.html entry point")
    checked = external = 0
    errors = []
    for page in pages:
        parser = References(page)
        parser.feed((ROOT / page).read_text(encoding="utf-8-sig"))
        checked += parser.checked
        external += parser.external
        errors.extend(parser.missing)
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"PASS: {len(pages)} HTML pages, {checked} local links/assets (exact tracked case)")
    print(f"NOT TESTED: {external} external URLs (including CDN resources)")
    scripts = sorted(p for p in sources if p.endswith((".js", ".mjs", ".cjs")))
    for script in scripts:
        subprocess.run(["node", "--check", script], cwd=ROOT, check=True)
    print(f"PASS: {len(scripts)} project JavaScript files syntax checked")
    print("LIMIT: browser rendering and behavior require a real browser smoke test.")

if __name__ == "__main__":
    main()

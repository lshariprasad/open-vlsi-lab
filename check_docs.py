"""Audit simple inline Markdown links and image labels in tracked docs."""
from html.parser import HTMLParser
from pathlib import Path
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            values = dict(attrs)
            self.items.append((values.get("alt") or "", values.get("src") or ""))


def audit(paths, read):
    targets = set(paths)
    for name in paths:
        targets.update(p.as_posix() for p in Path(name).parents)
    errors = []
    links = images = docs = 0
    for name in sorted(paths):
        if not name.lower().endswith(".md"):
            continue
        docs += 1
        body = re.sub(r"(?ms)^```.*?^```[^\n]*", "", read(name))
        html = Images()
        html.feed(body)
        refs = re.findall(r"(!?)\[([^\]\n]*)\]\(([^)\n]*)\)", body)
        refs.extend(("!", alt, src) for alt, src in html.items)
        for image, label, url in refs:
            if image:
                images += 1
                if not label.strip():
                    errors.append(f"{name}: missing image description")
            part = urlsplit(url.strip())
            if part.scheme or part.netloc or url.startswith("#"):
                continue
            path = unquote(part.path)
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), path))
            links += 1
            if not path or target not in targets:
                errors.append(f"{name}: missing target {target}")
    print(f"{docs} documents, {links} local references, {images} images")
    return errors


if __name__ == "__main__":
    files = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    issues = audit(set(files) - {""}, lambda path: Path(path).read_text("utf-8"))
    for issue in issues:
        print(issue)
    raise SystemExit(bool(issues))

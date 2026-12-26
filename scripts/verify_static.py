"""Verify the checked-in static site without submitting forms or using a network."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]

class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.references = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if value and name == "id":
                self.ids.append(value)
            if value and name in {"href", "src"}:
                self.references.append(value)

def validate(entry):
    doc = Document()
    doc.feed(entry.read_text(encoding="utf-8"))
    duplicates = [ident for ident, count in Counter(doc.ids).items() if count > 1]
    assert not duplicates, f"{entry}: duplicate element IDs"
    for ref in doc.references:
        url = urlsplit(ref)
        if url.scheme or url.netloc:
            continue
        if url.path:
            target = (entry.parent / unquote(url.path)).resolve()
            assert target.is_relative_to(entry.parent.resolve()), "reference leaves site"
            assert target.exists(), f"{entry}: missing local resource {url.path}"
        elif url.fragment:
            assert url.fragment in doc.ids, f"{entry}: missing local section"

def main():
    validate(ROOT / "index.html")
    validate(ROOT / "dist/index.html")
    source = [ROOT / "index.html", ROOT / "robots.txt", ROOT / "sitemap.xml",
              *list((ROOT / "assets").rglob("*"))]
    for path in source:
        if path.is_file():
            published = ROOT / "dist" / path.relative_to(ROOT)
            assert published.is_file(), f"missing dist asset: {path.name}"
            assert published.read_bytes() == path.read_bytes(), f"stale dist asset: {path.name}"
    print("Both entry documents, local references, unique section IDs and source/dist parity verified.")

if __name__ == "__main__":
    main()

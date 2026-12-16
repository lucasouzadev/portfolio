"""Lista os textos traduzíveis das páginas, do mesmo jeito que src/dist/i18n.js os encontra."""
import glob
from html.parser import HTMLParser


class _Textos(HTMLParser):
    def __init__(self):
        super().__init__()
        self.keys, self.skip, self.title = [], 0, False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("script", "style", "select"):
            self.skip += 1
        if tag == "title":
            self.title = True
        for name in ("alt", "aria-label"):
            if (attrs.get(name) or "").strip():
                self.keys.append(attrs[name].strip())
        if tag == "meta" and attrs.get("name") == "description":
            self.keys.append(attrs["content"].strip())

    def handle_endtag(self, tag):
        if tag in ("script", "style", "select"):
            self.skip -= 1
        if tag == "title":
            self.title = False

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.keys.append(" ".join(data.split()) if self.title else data.strip())


def collect(root):
    keys = []
    for page in [root / "index.html", *sorted(p for p in root.glob("**/index.html") if p != root / "index.html" and "vendor" not in p.parts)]:
        parser = _Textos()
        parser.feed(page.read_text())
        keys += [k for k in parser.keys if k not in keys]
    return keys

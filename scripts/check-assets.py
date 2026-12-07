from pathlib import Path
from html.parser import HTMLParser
import struct

root = Path("dist")
class Assets(HTMLParser):
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        for key in ("src", "data-photo"):
            value = values.get(key, "")
            if value.startswith("assets/"):
                path = root / value
                if not path.is_file():
                    raise SystemExit(f"Missing website asset: {value}")

for page in root.glob("*.html"):
    Assets().feed(page.read_text())
for path in (root / "assets").glob("*.webp"):
    data = path.read_bytes()
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP" or struct.unpack("<I", data[4:8])[0] + 8 != len(data):
        raise SystemExit(f"Invalid WebP file: {path}")
print("All image references and WebP files verified.")

"""Builds the static site into public/ by filling {{PLACEHOLDERS}} from brand.json.
Rename the brand: edit brand.json and push. GitHub Actions runs this automatically."""
import json, shutil
from pathlib import Path

root = Path(__file__).parent
cfg = json.loads((root / "brand.json").read_text(encoding="utf-8"))
out = root / "public"
if out.exists():
    shutil.rmtree(out)
shutil.copytree(root / "src", out)
for f in out.rglob("*"):
    if f.suffix in {".html", ".js", ".css", ".xml", ".txt", ".webmanifest"}:
        s = f.read_text(encoding="utf-8")
        for k, v in cfg.items():
            s = s.replace("{{" + k + "}}", v)
        f.write_text(s, encoding="utf-8")
print("built", sum(1 for _ in out.rglob("*.html")), "pages into public/")

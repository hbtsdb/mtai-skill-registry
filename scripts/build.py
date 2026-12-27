"""Build the public text skill catalog. Run from the repository root."""
import json
import re
from pathlib import Path

import yaml


def build():
    skills = []
    for path in sorted(Path("skills").glob("*/SKILL.md")):
        raw = path.read_text(encoding="utf-8-sig")
        match = re.fullmatch(r"---\n(.*?)\n---\n(.+)", raw, re.S)
        if not match:
            raise ValueError(f"{path}: missing YAML front matter or body")
        metadata = yaml.safe_load(match[1])
        item = {}
        for key in ("id", "name", "description", "category", "version", "author", "license", "source"):
            value = metadata.get(key, "")
            if not isinstance(value, str) or (not value.strip() and key != "source"):
                raise ValueError(f"{path}: invalid {key}")
            if value.strip():
                item[key] = value.strip()
        slug = path.parent.name
        if item["id"] != slug or not re.fullmatch("[a-z0-9-]+", slug):
            raise ValueError(f"{path}: id must match the lowercase directory slug")
        if "source" in item and not item["source"].startswith("https://"):
            raise ValueError(f"{path}: use an HTTPS source")
        item["body"] = match[2].strip()
        if not item["body"]:
            raise ValueError(f"{path}: empty body")
        if path.with_name("cover.webp").is_file():
            item["cover"] = f"skills/{slug}/cover.webp"
        skills.append(item)
    Path("dist").mkdir(exist_ok=True)
    Path("dist/skills.json").write_text(json.dumps(skills, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build()

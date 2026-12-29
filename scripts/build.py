"""Build the public text skill catalog. Run from the repository root."""
import json
import re
from pathlib import Path

import yaml


def build():
    skills = []
    for path in sorted(Path("skills").glob("*/SKILL.md")):
        raw = path.read_text(encoding="utf-8-sig")
        match = re.fullmatch(r"---\n(.*?)\n---(?:\n|$)(.*)", raw, re.S)
        if not match:
            raise ValueError(f"{path}: missing YAML front matter")
        metadata = yaml.safe_load(match[1])
        if not isinstance(metadata, dict):
            raise ValueError(f"{path}: expected YAML mapping")
        published = metadata.get("published", False)
        if not isinstance(published, bool):
            raise ValueError(f"{path}: published must be a boolean (true or false)")
        if not published:
            continue
        featured = metadata.get("featured", False)
        if not isinstance(featured, bool):
            raise ValueError(f"{path}: featured must be a boolean (true or false)")
        priority = metadata.get("sort", 0)
        if type(priority) is not int:
            raise ValueError(f"{path}: sort must be an integer")
        item = {}
        if featured:
            item["featured"] = True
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
        files = []
        paths = set()
        for doc in sorted(path.parent.rglob("*")):
            if doc == path or doc.suffix.lower() not in (".md", ".markdown"):
                continue
            relative = doc.relative_to(path.parent)
            if any(part.startswith(".") or part == "__MACOSX" for part in relative.parts):
                continue
            name = relative.as_posix()
            if doc.is_symlink() or not doc.is_file() or doc.name.lower() == "skill.md" or re.search(r"[\\:\x00-\x1f]", name):
                raise ValueError(f"{doc}: invalid reference path")
            if name.lower() in paths:
                raise ValueError(f"{doc}: duplicate reference path")
            paths.add(name.lower())
            body = doc.read_text(encoding="utf-8-sig")
            if "\0" in body:
                raise ValueError(f"{doc}: invalid text")
            files.append({"path": name, "body": body})
        if files:
            item["files"] = files
        skills.append((featured, priority, item))
    # Stable ties preserve the directory order from the initial scan.
    skills.sort(key=lambda entry: entry[:2], reverse=True)
    skills = [item for _, _, item in skills]
    Path("dist").mkdir(exist_ok=True)
    Path("dist/skills.json").write_text(json.dumps(skills, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build()

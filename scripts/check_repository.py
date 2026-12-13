#!/usr/bin/env python3
"""Check this repository's fixed skill layout; optionally package it for installation."""

import argparse
import json
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "anti-ai-slop"
EXPECTED = {
    "README.md", "README.ru.md", "CHANGELOG.md", "CHANGELOG.ru.md",
    "CONTRIBUTING.md", "CONTRIBUTING.ru.md", "docs/usage.md", "docs/usage.ru.md",
    "evals/README.md", "evals/README.ru.md", ".github/workflows/validate.yml",
    "evals/repository-audit.md", "evals/repository-audit.ru.md",
    "skills/anti-ai-slop/references/repository-findings.json", "scripts/test_check_repository.py",
    "skills/anti-ai-slop/SKILL.md", "skills/anti-ai-slop/agents/openai.yaml",
    "skills/anti-ai-slop/references/guide.ru.md",
}
for stem in ("prose", "code", "examples", "sources", "learning"):
    EXPECTED.update(f"skills/anti-ai-slop/references/{stem}{suffix}.md" for suffix in ("", ".ru"))


REGISTRY = SKILL / "references" / "repository-findings.json"


def check_registry(data: object) -> list[str]:
    """Check evidence metadata, not the truth of claims or upstream test results."""
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        return ["Evidence registry must be an object with schema_version 1."]
    records = data.get("records")
    if not isinstance(records, list) or not records:
        return ["Evidence registry requires a nonempty records list."]
    errors = []
    seen = set()
    statuses = {"observed", "reproduced", "counterexample", "hypothesis"}
    for index, record in enumerate(records, 1):
        if not isinstance(record, dict):
            errors.append(f"Evidence record {index}: expected an object.")
            continue
        record_id = record.get("id", "")
        label = f"Evidence record {index} ({record_id})"
        if not isinstance(record_id, str) or not re.fullmatch(r"F[0-9]{2,}", record_id):
            errors.append(f"{label}: invalid ID.")
        elif record_id in seen:
            errors.append(f"{label}: duplicate ID.")
        else:
            seen.add(record_id)
        rule = record.get("rule")
        if not isinstance(rule, str) or not re.fullmatch(r"R[0-9]{2,}", rule):
            errors.append(f"{label}: invalid rule ID.")
        repository, commit, path = (record.get(key) for key in ("repository", "commit", "path"))
        valid_repository = isinstance(repository, str) and re.fullmatch(r"[\w.-]+/[\w.-]+", repository)
        valid_commit = isinstance(commit, str) and re.fullmatch(r"[0-9a-f]{40}", commit)
        valid_path = isinstance(path, str) and bool(path) and not PurePosixPath(path).is_absolute() and ".." not in PurePosixPath(path).parts and "\\" not in path
        lines = record.get("lines")
        valid_lines = isinstance(lines, list) and len(lines) == 2 and all(type(value) is int for value in lines) and 1 <= lines[0] <= lines[1]
        if not (valid_repository and valid_commit and valid_path and valid_lines):
            errors.append(f"{label}: source must pin a repository, commit, relative path and line range.")
        else:
            source = f"https://github.com/{repository}/blob/{commit}/{quote(path, safe='/')}#L{lines[0]}-L{lines[1]}"
            if record.get("source_url") != source:
                errors.append(f"{label}: source URL does not match pinned coordinates.")
        for field in ("finding", "limit"):
            translations = record.get(field)
            if not isinstance(translations, dict) or any(not isinstance(translations.get(lang), str) or not translations[lang].strip() for lang in ("en", "ru")):
                errors.append(f"{label}: {field} must have nonempty en and ru versions.")
        status = record.get("status")
        verification = record.get("verification")
        if not isinstance(status, str) or status not in statuses:
            errors.append(f"{label}: invalid status.")
        elif status == "reproduced":
            test = record.get("test")
            if not isinstance(test, dict) or type(test.get("baseline_exit")) is not int or test["baseline_exit"] == 0 or not isinstance(test.get("command"), str) or not test["command"].strip():
                errors.append(f"{label}: reproduced defects require a failing baseline and a test command.")
            elif verification == "baseline_failed_candidate_passed":
                if type(test.get("candidate_exit")) is not int or test["candidate_exit"] != 0:
                    errors.append(f"{label}: candidate pass requires a successful exit code.")
            elif verification != "baseline_failed":
                errors.append(f"{label}: reproduced defect must record a baseline outcome.")
        elif verification not in ("static_review", "not_run"):
            errors.append(f"{label}: untested observations cannot claim a tested fix.")
    return errors


def check() -> list[str]:
    errors = []
    for name in sorted(EXPECTED):
        path = ROOT / name
        if not path.is_file() or not path.stat().st_size:
            errors.append(f"Missing or empty file: {name}")

    entries = [p for p in (ROOT / "skills").rglob("*") if p.is_file() and p.name.lower() == "skill.md"]
    if entries != [SKILL / "SKILL.md"]:
        errors.append("Expected exactly one skill entrypoint.")
    if (SKILL / "SKILL.md").is_file():
        content = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        # The repository intentionally uses this simple two-field frontmatter format.
        match = re.match(r"^---\nname: ([a-z0-9-]+)\ndescription: >-\n((?:  [^\n]*\n)+)---\n", content)
        if not match or match[1] != SKILL.name:
            errors.append("Invalid name/description frontmatter or folder mismatch.")
        else:
            description = " ".join(line.strip() for line in match[2].splitlines())
            if not (0 < len(description) <= 1024) or any(c in description for c in "<>"):
                errors.append("Description must be nonempty, at most 1024 characters, and contain no angle brackets.")
            if not re.search(r"[А-Яа-яЁё]", description) or not re.search(r"[A-Za-z]", description):
                errors.append("Description must include Russian and English triggers.")

    try:
        errors.extend(check_registry(json.loads(REGISTRY.read_text(encoding="utf-8"))))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f"Invalid evidence registry: {exc}")

    for path in ROOT.rglob("*.md"):
        if any(part in {".git", "dist"} for part in path.relative_to(ROOT).parts):
            continue
        content = path.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)\s]+)\)", content):
            target = link.split("#", 1)[0]
            if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                continue
            resolved = (path.parent / unquote(target)).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                errors.append(f"Broken relative link: {path.relative_to(ROOT)} -> {link}")
    return errors


def package() -> Path:
    output = ROOT / "dist" / "skill.zip"
    output.parent.mkdir(exist_ok=True)
    files = sorted(p for p in SKILL.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, path.relative_to(SKILL.parent))
    with ZipFile(output) as archive:
        if archive.testzip() is not None or archive.namelist().count("anti-ai-slop/SKILL.md") != 1:
            raise RuntimeError("Invalid skill archive")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", action="store_true", help="Create dist/skill.zip after checking")
    args = parser.parse_args()
    errors = check()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Repository structure, bilingual files, metadata, evidence registry and relative links: OK")
    if args.package:
        print(f"Created {package().relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

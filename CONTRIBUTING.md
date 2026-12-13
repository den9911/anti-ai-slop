# Contributing

[Русский](CONTRIBUTING.ru.md) | [Home](README.md)

Keep one discoverable skill and maintain English and Russian instructions together. A rule change should update the corresponding reference in both languages and, when needed, the Russian core guide and bilingual discovery description. Prefer behavior-based examples over word blacklists.

Before proposing a change:

1. Identify the concrete failure and its impact. Distinguish a Wikipedia-derived observation from an engineering recommendation.
2. Make a narrow change. Add or revise an evaluation case when behavior changes.
3. Run `python3 scripts/check_repository.py --package` and inspect the resulting ZIP. Run relevant model evaluations separately and record what was not tested.
4. Update both changelogs. In a pull request, describe the actual behavior change, verification and remaining limitations.

For a new evidence record, pin the source commit, path and lines; include English and Russian findings and limitations. A reproduced defect needs a real failing baseline; do not mark a candidate as passing without running it. Run `python3 -m unittest discover -s scripts -p "test_*.py"` as well as the repository validator.

Do not import third-party article passages, fabricated citations, AI-detection promises or instructions to falsify authorship. Confirm the repository's licensing status before distributing modified copies.

For source or supplemental-document changes, follow the [source refresh policy](skills/anti-ai-slop/references/sources.md). Review the changed material against the previous revision, record affected rules and source dates, and keep both language versions and evaluation cases synchronized. A source change alone is not evidence that a rule improves model behavior.

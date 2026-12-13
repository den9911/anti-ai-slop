# Anti-AI Slop

[English](README.md) | [Русский](README.ru.md)

An agent skill for writing specific, natural prose and maintainable, idiomatic code. It reviews what the work says and does before changing how it looks.

The editorial rules draw on Wikipedia's community-maintained observations about AI writing. The programming rules are independent engineering guidance. Neither set is a test of authorship.

## What it covers

| Area | Review focus |
| --- | --- |
| Articles and general prose | Evidence, attribution, clarity, tone, repetition and genre |
| README and technical documentation | Real features, commands, limitations and accurate examples |
| Rust, TypeScript and JavaScript | Domain naming, contracts, architecture, errors and tests |
| HTML, CSS and UI copy | Accessibility, localization, existing design conventions and actual interactions |
| Pull requests and commits | Concrete changes, scope and verified results |

Use the skill to create new work, revise an existing artifact or audit it without making changes. It preserves required attribution and AI-use disclosures; it does not promise to evade AI detectors or identify authorship.

## Install

### ChatGPT / Codex desktop

Use the single-skill `skill.zip` bundle with the skill import flow if available in your client. If you have the full repository archive instead, first create the skill bundle with `python3 scripts/check_repository.py --package` (output: `dist/skill.zip`). Do not import the full repository ZIP as a skill. Consult the [official skill guide](https://learn.chatgpt.com/docs/build-skills) for your client.

### Codex CLI (macOS, Linux)

After publishing or obtaining the repository, open its root directory. Install the skill for all your repositories:

```sh
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/anti-ai-slop" && \
  ln -s "$(pwd)/skills/anti-ai-slop" "$HOME/.agents/skills/anti-ai-slop"
```

Keep the cloned directory in place. If that path already exists, inspect and update the previous installation rather than creating a duplicate. For an independent installation, extract the single-skill ZIP into `$HOME/.agents/skills` instead. For repository-specific installation, copy the skill folder into `.agents/skills` at that repository's root. Avoid installing multiple copies with the same name.

### Codex CLI (Windows PowerShell)

From the repository root:

```powershell
$skills = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force $skills | Out-Null
$target = Join-Path $skills 'anti-ai-slop'
if (Test-Path $target) { throw 'Inspect the existing installation first.' }
Copy-Item -Recurse 'skills/anti-ai-slop' $target
```

This copies the skill; repeat the installation after removing or safely backing up an older copy to update it. Restart Codex if the skill is not listed. See [local skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

## Usage

In Codex, invoke the skill explicitly when the output matters:

```text
$anti-ai-slop
Review this README for unsupported claims, generic wording and inaccurate commands.
Keep its language and verified facts. Return a focused diff.
```

```text
$anti-ai-slop
Refactor the selected Rust module. Preserve public interfaces, existing error
handling and behavior. Run the relevant project checks; report what actually ran.
```

Russian prompts work with the same installation:

```text
$anti-ai-slop
Проверь код и README. Убери шаблонные формулировки и лишние абстракции.
Сохрани контракты, проверь сборку и укажи непроверенные изменения.
```

The bilingual skill description also supports implicit selection. That selection is model-dependent; use an explicit mention when you need the workflow on every task. For repeated project use, add an instruction to an existing `AGENTS.md`:

```text
When writing or revising code, documentation or UI copy, apply anti-ai-slop.
Follow repository conventions, preserve contracts and report actual verification.
```

An `AGENTS.md` instruction does not install a missing skill. In ChatGPT, use the skill selector (`@`) where supported.

## How the review works

1. Identify requirements, language, audience, established facts and repository contracts.
2. Inspect relevant material and fix substantive errors before editing style.
3. Apply the writing or code guidance in the appropriate language.
4. Verify meaning, scope, attribution, behavior and the actual check results.
5. Return the requested artifact, focused patch or audit findings; disclose unresolved limitations.

Example: replacing a vague performance claim with a description of a cache and a note that latency has not been measured is useful. Inventing a faster benchmark is not.

## Learn from real repositories

The optional learning mode follows a bounded evidence cycle inspired by Harness²: propose, probe, accept and reflect. It records confirmed observations, counterexamples and reproduced defects without classifying authorship. Updates to the skill require an explicit maintenance request, bilingual rules and regression cases.

```text
$anti-ai-slop
Audit the repository at a pinned commit. Reproduce one concrete defect,
propose a minimal fix, run regression checks, and record a transferable lesson.
Update this skill's evidence registry only if requested.
```

The [first repository audit](evals/repository-audit.md) covers selected files in five repositories, with one reproduced and fixed regression in Harness². The other findings are static observations or counterexamples. No model-wide A/B results or full upstream suite are claimed.

## Repository map

| Path | Contents |
| --- | --- |
| [skills/anti-ai-slop/SKILL.md](skills/anti-ai-slop/SKILL.md) | Single discovery entrypoint and core instructions |
| [Russian guide](skills/anti-ai-slop/references/guide.ru.md) | Complete Russian workflow |
| [Prose EN](skills/anti-ai-slop/references/prose.md) / [RU](skills/anti-ai-slop/references/prose.ru.md) | Editorial rules |
| [Code EN](skills/anti-ai-slop/references/code.md) / [RU](skills/anti-ai-slop/references/code.ru.md) | Engineering rules |
| [Examples EN](skills/anti-ai-slop/references/examples.md) / [RU](skills/anti-ai-slop/references/examples.ru.md) | Original before/after examples |
| [Sources EN](skills/anti-ai-slop/references/sources.md) / [RU](skills/anti-ai-slop/references/sources.ru.md) | Research mapping and scope |
| [Learning EN](skills/anti-ai-slop/references/learning.md) / [RU](skills/anti-ai-slop/references/learning.ru.md) | Bounded evidence-driven refinement and nine review rules |
| [Evidence registry](skills/anti-ai-slop/references/repository-findings.json) | Eleven bilingual records with pinned sources and verification status |
| [Repository audit EN](evals/repository-audit.md) / [RU](evals/repository-audit.ru.md) | Real repository findings and isolated regression results |
| [Usage guide EN](docs/usage.md) / [RU](docs/usage.ru.md) | Modes, language, integration and troubleshooting |
| [Evaluation EN](evals/README.md) / [RU](evals/README.ru.md) | Manual behavioral regression cases |
| [Contributing](CONTRIBUTING.md) / [RU](CONTRIBUTING.ru.md) | Maintenance and translation policy |
| [Changelog](CHANGELOG.md) / [RU](CHANGELOG.ru.md) | Version history |

## Validate and package

Python 3.10+ and its standard library are enough to check repository structure, required language pairs, skill metadata and relative Markdown links. Run:

```sh
python3 -m unittest discover -s scripts -p "test_*.py"
python3 scripts/check_repository.py
python3 scripts/check_repository.py --package
```

The package contains exactly one installable skill. The GitHub Actions workflow runs the static check and package build on pushes and pull requests. These checks do not prove model behavior or evaluate real projects. Use the evaluation guide for that.

## Sources and further reading

- [Википедия:Признаки сгенерированности текста](https://ru.wikipedia.org/wiki/Википедия:Признаки_сгенерированности_текста)
- [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills)
- [Harness²: Recursive Agent Harnessing for an Open World](https://github.com/google-research/harness2/tree/6868817518876de8fd170c6a8354daca273b6191)
- [Agent Skills standard](https://agentskills.io/)
- [OpenAI: Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)

See the source mapping for the boundary between Wikipedia observations and original engineering rules. No Wikipedia examples or article passages are reproduced. The repository owner has not yet selected a distribution license; do not assume public visibility grants reuse rights.

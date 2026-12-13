<div align="center">

<img src="assets/cover.svg" alt="Anti-AI Slop: specific prose, maintainable code" width="100%">

# Anti-AI Slop

**Write with substance. Ship code you can maintain.**

A bilingual agent skill for improving AI-assisted writing, documentation, and software.  
Ground claims in evidence. Preserve project conventions. Verify what actually changed.

[![Validation](https://github.com/den9911/anti-ai-slop/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/den9911/anti-ai-slop/actions/workflows/validate.yml)
[![GitHub stars](https://img.shields.io/github/stars/den9911/anti-ai-slop?style=flat-square&color=527a60)](https://github.com/den9911/anti-ai-slop/stargazers)

[**Quick start**](#quick-start) · [Download skill](https://github.com/den9911/anti-ai-slop/actions/workflows/validate.yml) · [Documentation](docs/usage.md) · [Русский](README.ru.md)

</div>

---

## What changes

A small edit should make the work clearer, not merely different. For example, when the feature is real:

```diff
- Our innovative platform empowers users to streamline their workflow.
+ Create tasks locally and export them as CSV.
```

```diff
- This optimization significantly improves performance.
+ The cache avoids repeated database reads. Latency has not been measured.
```

The same principle applies to code: name the domain operation, preserve its contract, handle errors, and test the behavior. See [more examples for prose, Rust and TypeScript](skills/anti-ai-slop/references/examples.md).

**Code:** when the reader's contract is `dict | None`, parsing JSON is not enough; validate the decoded shape:

```diff
- return json.loads(raw)
+ value = json.loads(raw)
+ return value if isinstance(value, dict) else None
```

A simplified excerpt from the [Harness² audit](evals/repository-audit.md). The actual patch preserves file-read and parse-error handling.

## One skill, three ways to use it

| Write | Revise | Audit |
| :--- | :--- | :--- |
| Create concrete text or idiomatic code from the actual requirements. | Remove repetition and unnecessary complexity without losing meaning or behavior. | Identify defects, cite evidence and propose a focused fix. No edits unless requested. |

| Works with | What it reviews |
| :--- | :--- |
| **Writing and docs** | Unsupported claims, vague attribution, filler, accurate setup commands and limitations |
| **Rust · TypeScript · JavaScript** | Domain names, abstractions, public contracts, error handling and tests |
| **HTML · CSS · UI copy** | Accessibility, localization, design consistency and meaningful interactions |
| **Git and PRs** | Specific commit messages, clear scope and actual verification |

English and Russian use the same skill and share one evidence registry.

## Quick start

**Codex on macOS or Linux** — install once for all your projects:

```sh
git clone https://github.com/den9911/anti-ai-slop.git
cd anti-ai-slop
mkdir -p "$HOME/.agents/skills"
target="$HOME/.agents/skills/anti-ai-slop"
test ! -e "$target" && test ! -L "$target" && \
  ln -s "$(pwd)/skills/anti-ai-slop" "$target"
```

Keep the cloned folder in place. If the destination already exists, inspect the existing installation first instead of creating another copy.

**Windows, project-local installation or ChatGPT:** see the [installation guide](docs/install.md). For clients that support ZIP import, open a successful [GitHub Actions run](https://github.com/den9911/anti-ai-slop/actions/workflows/validate.yml), download the **anti-ai-slop** artifact and extract the enclosed `skill.zip`. GitHub login may be required.

## Try it

In Codex, invoke the skill explicitly:

```text
$anti-ai-slop
Review this README for vague claims and inaccurate instructions.
Keep the verified facts and return a focused diff.
```

```text
$anti-ai-slop
Refactor this Rust module. Preserve public interfaces and error handling.
Run the relevant checks and report their actual results.
```

For recurring use, add a short instruction to your project's existing `AGENTS.md`:

```text
Apply anti-ai-slop when writing or revising code, documentation or UI copy.
Follow repository conventions, preserve contracts and report verification.
```

This instruction does not install the skill. Automatic selection depends on the client and model; explicit invocation is more reliable. [Usage guide →](docs/usage.md)

## Learning from real code

The improvement workflow draws on [Harness²](https://github.com/google-research/harness2/tree/6868817518876de8fd170c6a8354daca273b6191):

```text
Baseline → Propose → Probe → Accept → Record evidence
```

| First audit | Evidence |
| :--- | :--- |
| 5 public repositories | Selected files inspected at pinned commits |
| 11 bilingual records | Observations, counterexamples and one reproduced defect |
| 9 review rules | Conditional guidance, not automatic rewrites |
| 24 evaluation scenarios | Defined for manual model comparisons; not yet executed |

In Harness², a valid JSON value with the wrong shape could break resume checks. A minimal patch was verified in isolation against a failing baseline. Upstream was not modified; the full upstream suite and model A/B evaluations remain unrun.

[Read the audit](evals/repository-audit.md) · [Learning workflow](skills/anti-ai-slop/references/learning.md) · [Evidence registry](skills/anti-ai-slop/references/repository-findings.json)

## Documentation

| Start here | Go deeper |
| :--- | :--- |
| [Install & update](docs/install.md) | [Skill instructions](skills/anti-ai-slop/SKILL.md) |
| [Usage & integration](docs/usage.md) | [Writing rules](skills/anti-ai-slop/references/prose.md) |
| [Before / after examples](skills/anti-ai-slop/references/examples.md) | [Engineering rules](skills/anti-ai-slop/references/code.md) |
| [Evaluation cases](evals/README.md) | [Source mapping](skills/anti-ai-slop/references/sources.md) |
| [Contributing](CONTRIBUTING.md) | [Changelog](CHANGELOG.md) |

All guidance is available in [Russian](README.ru.md) as well.

## Validate and package

```sh
python3 -m unittest discover -s scripts -p "test_*.py"
python3 scripts/check_repository.py --package
```

Requires Python 3.10+. CI validates the repository, tests the metadata validator and builds `dist/skill.zip`. These checks do not establish model quality. See [behavioral evaluations](evals/README.md).

## Sources and scope

If upstream documentation changes, follow the [source precedence and refresh policy](skills/anti-ai-slop/references/sources.md): check version-matched official documentation and pinned evidence, compare changes, synchronize both languages and validate a reviewed update. The installed skill does not update itself automatically.

The writing guidance adapts community observations from [English Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and [Russian Wikipedia](https://ru.wikipedia.org/wiki/Википедия:Признаки_сгенерированности_текста). Code guidance is independent engineering advice. The experience workflow adapts ideas from [Harness²](https://arxiv.org/abs/2610.14224). See the [source mapping](skills/anti-ai-slop/references/sources.md), [Agent Skills standard](https://agentskills.io/), [official skill guide](https://learn.chatgpt.com/docs/build-skills) and [evaluation methodology](https://developers.openai.com/blog/eval-skills).

This is a quality-focused skill, not an authorship detector or a way to bypass disclosure requirements. Distribution licensing has not yet been selected by the repository owner.

---

<div align="center">

**Have a real example worth improving?**  
[Share a reproducible case](https://github.com/den9911/anti-ai-slop/issues) · [Star the repository](https://github.com/den9911/anti-ai-slop/stargazers) · [den9911](https://github.com/den9911)

</div>

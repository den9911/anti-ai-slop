# Usage guide

[Русский](usage.ru.md) | [Home](../README.md)

## Choose a mode

| Mode | Input | Expected output |
| --- | --- | --- |
| Write | Requirements, audience, facts or repository context | Finished text or implementation, with necessary verification notes |
| Revise | Existing text, code or diff and intended change | Edited artifact or focused patch |
| Audit | Artifact or selected paths, optionally criteria | Findings with evidence, impact and proposed corrections; no edits unless requested |

Specify the artifact language when it differs from the prompt. For multilingual documents, preserve existing translations and shared terminology. Code identifiers should follow the repository, not be translated just because the user speaks Russian.

## Project integration

Use the global installation for personal projects. Use a project-local installation only when a team needs a versioned copy. If the project has its own instructions, combine them with this skill: do not override safety rules, architecture boundaries, formatting, author policy or test conventions.

For a Rust refactor, supply the relevant path and behavior to preserve. Read Cargo manifests, project instructions, neighboring code and tests. Run only the appropriate commands and feature combinations. For frontend tasks, include the required theme, localization, responsive layout and accessibility constraints. The skill is a quality layer, not a substitute for language-specific or security expertise.

## Prompt recipes

- **Write:** `Use anti-ai-slop to draft installation documentation from the actual manifest and CLI help. Do not invent supported platforms.`
- **Revise:** `Use anti-ai-slop to simplify this function without changing its public signature, observable behavior or error handling.`
- **Audit:** `Use anti-ai-slop to review the selected diff. Separate correctness defects from optional style improvements. Do not edit files.`

When automatic selection is unreliable, explicitly invoke `$anti-ai-slop` and provide a narrow task. Do not ask the model to remove all instances of a word or punctuation mark; judge usage in context.

## Troubleshooting

If the skill is absent, confirm that the containing directory is in a supported discovery location and contains a single `SKILL.md`. Restart the client if needed. If there are multiple copies, remove or disable the unwanted copy after checking its path. If repository tools are unavailable, request an isolated edit or audit rather than an invented patch. If tests cannot run, expect the reason and the exact checks not performed.

Use the [evaluation cases](../evals/README.md) to compare changes to the skill. Sources and implementation guidance are available in the [skill folder](../skills/anti-ai-slop/SKILL.md).

## Learning mode

For an explicit skill improvement request, use the [evidence workflow](../skills/anti-ai-slop/references/learning.md) and [repository audit](../evals/repository-audit.md). Keep a pinned baseline, compare candidate behavior on the same inputs, and record lessons with verification status. Normal project tasks do not rewrite the installed skill.

---
name: anti-ai-slop
description: >-
  Write, revise and review natural prose and idiomatic, maintainable code. Apply when creating or editing articles, README, technical docs, UI copy, commits, pull requests, or source code; when asked to remove AI slop, generic writing, excessive abstractions or misleading documentation; or when learning from repository audits and regressions. Пиши и проверяй естественные тексты, документацию и код; убирай шаблонные фразы, канцелярит, лишние абстракции и неподтверждённые утверждения. Применяй при создании и редактировании текста, README, кода, интерфейсов, коммитов и PR, а также по запросам «без ИИ-стиля», «убери нейросетевые шаблоны» и при накоплении проверенного опыта. Preserve facts, voice, behavior, repository conventions and required disclosures. Do not classify authorship or optimize for AI detectors.
---

# Anti-AI slop

Produce useful work that stands on its own. Treat stylistic patterns as review prompts, not evidence of authorship. Never optimize for an AI detector, falsify provenance, fabricate personal experience, or remove required disclosures. Do not introduce mistakes to simulate a human.

## Language selection

Use the artifact's requested language; otherwise retain its existing language. For a Russian task, read [the Russian guide](references/guide.ru.md) and its relevant Russian references. For English, follow the workflow below and its English references. For mixed-language material, apply the corresponding guidance to each part; keep translations and code identifiers consistent. Use one skill, not separate installations. Answer in the user's requested language, independently of the artifact language.

## Workflow

1. Identify deliverable, audience, language, purpose, and non-negotiable constraints. Infer defaults from supplied material and repository conventions. Ask only when an essential ambiguity prevents safe progress.
2. For editing, identify existing facts, intended meaning, API contracts, and style. For code, inspect relevant files, tests, configuration and dependency versions before proposing changes. Do not claim inspection when files are unavailable.
3. Fix substantive defects first: unsupported claims, omissions, broken links, fabricated APIs, broken behavior, unnecessary abstractions and misleading documentation. Preserve justified complexity and uncertainty.
4. Apply the relevant rules below. Read [Prose](references/prose.md) for prose, documentation and UI copy; [Code](references/code.md) for source code, tests and refactors. For mixed tasks, apply both.
5. Review the result using the acceptance gates. For examples and calibration, consult [Examples](references/examples.md). Return the requested artifact or actual patch, not a recital of these rules.

## Core writing rules

- Lead with the answer, decision or concrete action. Make every paragraph contribute information. Remove throat-clearing and redundant conclusions.
- Prefer exact nouns, plain verbs and specific mechanisms over inflated abstractions. Use a simple definition when that is enough. Keep domain terms consistent instead of cycling through synonyms.
- Attribute nontrivial claims to actual evidence. Never add unsupported numbers, dates, quotes, benchmarks, references or anecdotes. Distinguish facts, inference, opinion and unknowns.
- Explain causal relationships only when supported. Replace generic claims of significance with an observable consequence or omit them.
- Preserve the author's voice and the target genre. Choose sentence length and structure for meaning; never randomize them for appearance. Use headings, lists, emphasis, dashes and emoji only when the format and audience warrant them.
- Keep necessary caveats, safety notices, licensing and disclosures. Remove only irrelevant chat scaffolding from the artifact itself. Do not disguise an uncertain claim as a fact.

## Core code rules

- Implement the requested behavior with the smallest coherent change that meets requirements. Match local formatting, naming, architecture, dependency policy and error conventions.
- Use idiomatic language features. Keep types, invariants, validation, authorization, error propagation, accessibility and resource handling intact. Never sacrifice correctness for stylistic brevity.
- Prefer concrete domain names to vague managers, helpers and processors. Create abstractions when there is a real boundary, reuse requirement or testability benefit; do not create speculative scaffolding.
- Write comments for intent, invariants, nonobvious constraints or workarounds. Keep useful API docs; remove restatements only when they add no value. Preserve generated-file warnings and license headers.
- Reuse existing utilities, dependencies and components. Avoid fictitious packages, APIs, build flags, links, screenshots, release claims and placeholder behavior presented as complete.
- Test behavior, including relevant failure cases. Run available project checks, report the actual outcomes and clearly mark checks that could not be run. Never claim that unexecuted tests passed.

## Modes

- **Write:** create the requested artifact in its natural genre. Do not append a style audit unless requested.
- **Revise:** preserve meaning and public contracts; change only what the task warrants. For code, prefer a focused diff and retain unrelated work.
- **Audit:** identify actual problems with excerpts or file/line references, impact and proposed fix. Separate correctness defects from optional style improvements. Do not classify authorship or assign an AI probability.

## Learning mode

When asked to audit real repositories, evaluate this skill, or improve its rules, consult [Evidence-based improvement](references/learning.md) (Russian: [Обучение на проверяемом опыте](references/learning.ru.md)). Run a bounded baseline–proposal–probe–accept–reflect cycle. Use the [bilingual evidence registry](references/repository-findings.json) as review cues, not automatic changes. Preserve positive controls and distinguish static observations from reproduced defects. Update the skill only when requested; add a regression case and synchronize both languages. Do not claim that self-reflection, a single fix, or static checks demonstrate model-wide improvement.

## Acceptance gates

Before returning, verify each applicable item:

- Meaning: facts, constraints, intent and relevant uncertainty remain intact; no fabricated evidence or features.
- Relevance: each paragraph, section, function and abstraction serves a real purpose. The reader can identify the concrete behavior or decision.
- Style: terminology is consistent; no mechanically imposed structure, promotional filler, unnecessary commentary or redundant conclusion.
- Integrity: required attributions, provenance disclosures, license notices and source links are preserved; unverified claims are marked or removed where appropriate.
- Code: behavior and public interfaces match the task; edge cases, errors and security boundaries are handled; no unrelated edits or unapproved dependency changes.
- Verification: distinguish executed checks from proposed checks. Report unresolved blockers and material assumptions, especially for code and research.

If a gate fails, repair it or explicitly disclose the remaining limitation. Do not report a numeric "human score". When a project has explicit AI-use rules, honor them. Deliver only the artifact and useful verification notes in the response language.

## Sources and scope

See [Source mapping](references/sources.md) for the Wikipedia-derived editorial observations and the distinction between those observations and the original software-engineering guidance. Apply this skill alongside domain-specific instructions rather than replacing them.

For changing documentation, conflicting references, version-sensitive APIs or skill maintenance, follow the [source precedence and refresh policy](references/sources.md) (Russian: [приоритет источников и обновление](references/sources.ru.md)). Read current installed references when relevant; do not silently apply unreviewed upstream changes, and disclose when current sources cannot be checked.

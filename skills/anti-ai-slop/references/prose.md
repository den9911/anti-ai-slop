# Prose, documentation and interface copy

## Content review

- Identify the actual claim in each paragraph. If a sentence only labels something important, innovative, enduring or comprehensive, ask what happened and why it matters. Use a verifiable fact or delete it.
- Replace vague actors (experts, observers, industry leaders) with named sources only when available. Specify which claim the source supports. Verify identifiers and destinations, not merely URL syntax. A working link is not proof of the claim.
- Do not infer causation from association, popularity from a web presence, or quality from an award without evidence. Distinguish current behavior from plans and measured results from estimates.
- Do not write a boilerplate challenges-and-outlook paragraph. Include a limitation only when it affects the reader's decision, with its mechanism or consequence.
- Keep scope and tone appropriate: neutral reporting for articles, direct language for manuals, justified advocacy for opinion pieces, and audience-appropriate marketing when requested.

## Language review (RU / EN / other languages)

Treat the following as prompts to inspect context, never a banned-word list. The examples below are original editorial examples, not a detector dictionary.

| Pattern | Review action |
|---|---|
| RU: важную роль, новый уровень, стоит подчеркнуть, в современном мире | Ask whether the phrase adds a specific claim. |
| EN: pivotal, seamless, robust, leverage, delve, transformative | Keep precise technical senses; replace empty evaluations. |
| Negated contrast: не просто X, а Y / not just X but Y | Use a direct statement unless a real contrast matters. |
| Inflated definition: представляет собой, serves as | Prefer the ordinary definition where meaning is unchanged. |
| Automatic three-part phrases | Retain only distinct, relevant items; do not enforce a count. |
| Decorative synonyms | Use the same term for the same object. |
| Repeated connective phrases | Make the logical relationship explicit or omit the connective. |
| Repeated participial or gerund clauses | Identify actor, action and actual consequence. |
| Empty assurances | Replace with tested behavior, evidence, or remove. |

Use idiomatic grammar for the chosen language. Avoid word-for-word translation, unnecessary English calques in Russian, and unnecessary formality. For Korean or another language, preserve locale conventions and the existing terminology; do not invent a local idiom. Do not impose English punctuation rules on Russian. Do not add deliberate spelling mistakes, slang, forced contractions, fragments or invented opinions.

## Structure and typography

- Use prose for argument or narrative, lists for discrete items, tables for structured comparison, and headings for navigation. Do not force identical paragraph lengths, symmetric sections, numbered stages or a fixed pattern of bold labels.
- Preserve Markdown in Markdown documents. Use the actual target syntax (e.g. wikitext for wiki pages), not chat formatting that breaks it.
- Use emphasis sparingly where it helps scanning. Use punctuation according to grammar and existing style. Do not ban an em dash or any other legitimate character. Keep emoji when appropriate to the existing genre, rather than inserting or stripping them indiscriminately.
- End when the purpose has been met. A summary is useful for long documents or decisions, not when it repeats the previous sentence.

## Technical writing and product text

README: describe actual purpose, supported platforms, prerequisites, setup/run/test commands, and known limitations as appropriate. Verify commands against project files. Use current repository links and screenshots only if available. Do not invent badges, metrics, contributors, supported OS versions or release artifacts. Label future features as planned.

API documentation: explain inputs, outputs, side effects, errors, invariants and examples only as needed. Ensure examples agree with signatures and versioned APIs.

UI copy: name the action and object; error messages explain what failed and a realistic recovery action if one exists. Avoid promotional filler in utility interfaces. Keep translation keys and locale conventions consistent. Do not remove accessibility labels.

Commits: follow the repository's existing convention; describe the actual change, not abstract claims about clarity, quality or completeness. PRs: specify behavior changes, motivation, verification and outstanding risks. Do not claim tests were run if they were not.

## Preserve authorship integrity

Never invent first-person experience, authors, credentials, citations, edit history or human review. Keep required AI-use disclosure. Do not use this workflow to generate submissions that violate applicable authorship rules. Distinguish editorial improvements from claims about origin.

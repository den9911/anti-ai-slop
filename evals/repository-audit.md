# First repository audit (2026-12-13)

[Русский](repository-audit.ru.md) | [Evaluation guide](README.md)

Scope: selected files, not a comprehensive audit of each project. Sources are linked to immutable commits in the bilingual [registry](../skills/anti-ai-slop/references/repository-findings.json). No upstream repositories were modified. The observations describe quality and behavior; they do not establish authorship.

| Repository | Revision | Inspection |
| --- | --- | --- |
| [Traceboard](https://github.com/den9911/traceboard/tree/d6f64b0a0fd330040611fd063788bbfedd1bdbff) | `d6f64b0` | README, outbox implementation, recovery test excerpt |
| [Relay Room](https://github.com/den9911/relay-room/tree/1ee5b39dc8b2e527c6e9a81e4531b01fe7cb9a75) | `1ee5b39` | Architecture, persistence port, room actor excerpt |
| [Daily Minute](https://github.com/den9911/daily-minute/tree/684ef45f58cf8a936ce5f26f19ab7a77c882a833) | `684ef45` | Bilingual README, localization, boot, package manifest |
| [Pixel Rooms](https://github.com/den9911/pixel-rooms/tree/d9a7852b382d6c4dabcf9a49d25ca9a8c7aeec30) | `d9a7852` | Russian README, project configuration, boot, SQLite and server excerpt |
| [Harness²](https://github.com/google-research/harness2/tree/6868817518876de8fd170c6a8354daca273b6191) | `6868817` | README, experiments, ledger, selection, library, run markers and selected tests |

## Reproduced defect: invalid completion marker

Harness² [runmark.py](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/runmark.py#L125-L153) reads JSON but does not check whether the result is an object. A marker containing JSON `true` causes `is_complete()` to raise an `AttributeError` when calling `.get()`. The proposed patch checks the decoded type at the reader boundary, returning `None` for a non-object. Existing parse-error and legacy-marker semantics are unchanged.

The original file was reconstructed from retrieved source and verified against Git blob `afa1287ba597631ac4a7bb99e985ed19d18c04b4`. The container could not clone the full upstream repository (DNS/network restriction). The isolated module has no third-party imports. Under Python 3.13.5, five new `unittest` methods were run against the original and the patched file with the same cases.

| Check | Baseline | Patched |
| --- | --- | --- |
| `python -m unittest discover -s tests -p test_runmark_invalid_marker.py -v` | exit 1; 8 failing subtests | exit 0; all 5 methods pass |
| Reproduce `true` marker | `AttributeError` | rejected by reader contract |
| Missing/malformed, valid and legacy markers, unsupported version | positive controls included | pass |
| Patch applies to exact original file | not applicable | `git apply --check` passes |

The standalone patch and test logs are delivered separately with the audit. No full upstream suite, CI, API calls, or Harness² experiment was run. This is a targeted code regression, not a comparison of model outputs with and without the skill.

## Reflection

- Use a decoded-shape check at serialization boundaries. Keep compatibility controls so a stylistic or correctness change does not cause unrelated behavior changes.
- Read documentation and implementation together. Distinguish shared-template leftovers from active persistent contracts.
- Preserve examples of justified complexity and honest disclosures. A smaller artifact is not automatically better.
- Treat the remaining registry entries as static review findings or counterexamples until their proposed changes have been tested. Run model A/B evaluations on held-out tasks separately before claiming skill-wide improvement.

Method source: [Harness² experiment guide](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/docs/EXPERIMENTS.md) and [experience library](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/library.py). The review procedure is adapted in [learning.md](../skills/anti-ai-slop/references/learning.md); this repository does not run the Harness² framework.

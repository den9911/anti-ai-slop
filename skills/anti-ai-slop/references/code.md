# Code review and implementation

These are software-engineering extensions of the editorial principles, not Wikipedia findings about AI code authorship.

## Repository-first procedure

1. Read relevant project instructions (AGENTS.md, CONTRIBUTING, architecture docs), nearby code, manifests, lockfiles, tests and CI. If not available, state the assumptions and provide an isolated example rather than pretending to edit the repository.
2. Identify existing boundaries, call sites, public interfaces, domain invariants, error types and dependency versions. Confirm target platforms and runtime constraints where they matter.
3. Choose a minimal implementation consistent with the project. Reuse an existing helper only if its contract fits. Keep intentional architecture, including traits, interfaces and layers with genuine responsibilities.
4. Review the diff for correctness, scope, maintainability, security and misleading prose. Run relevant checks and inspect the results. Avoid unrelated formatting churn; follow mandated formatters.

## Common defects and remediation

| Defect | Preferred correction |
|---|---|
| Generic names without domain meaning | Use names describing the entity, event or invariant. |
| Excessive layers and single-use wrappers | Inline only if the boundary has no contractual, testing or architectural purpose. |
| Speculative plugin systems and configuration | Implement current requirements; keep existing extension points when required. |
| Narrative comments for each line | Retain why, constraints, unusual behavior and useful documentation. |
| Duplicated utilities and dependencies | Inspect existing implementations and reuse compatible ones. |
| Silent fallback, swallowed error, fake success | Propagate or handle the real failure according to the contract. |
| Unimplemented paths that look complete | Implement, or mark explicit limitations and return an appropriate error. |
| Imaginary API or dependency version | Check installed manifests, types and actual documentation. |
| Trivial tests asserting mocks or implementation details | Test observable behavior and relevant failure paths. |
| Unverified security/performance claims | Provide actual evidence or state that the claim is untested. |

Avoid false economies: do not remove checks, types, docstrings, error messages, tests, logging, metrics or accessibility just to shorten a diff. Do not change semantics under the label of cleanup. Do not replace a standard pattern with an unusual one just because the standard pattern looks common in AI output.

## Rust

- Match the edition, MSRV, dependency versions and existing module layout. Use ownership and borrowing intentionally; avoid unnecessary clones and allocations, but do not over-engineer lifetimes without a measured or contractual reason.
- Prefer domain types where meaningful, existing Result/error conventions, and ordinary iterators or loops according to clarity. Do not add `unwrap` or `expect` to fallible production paths without a documented invariant. Preserve error context and error sources.
- Use traits and generics when the boundary needs them; avoid mandatory service/repository/factory layers for trivial code. Keep `unsafe` justified and documented. Respect async cancellation, blocking I/O boundaries and concurrency safety.
- Typical checks, if compatible with project instructions: `cargo fmt --all -- --check`, `cargo check --locked` (if a lockfile is present and expected), `cargo clippy --all-targets` with project flags, `cargo test` with project features. Run supported feature sets and platform CI when available; local checks do not prove Windows/macOS compatibility. Do not change the lockfile unexpectedly.

## TypeScript / JavaScript

- Match existing package manager, framework, compiler settings and module conventions. Reuse components and domain types. Avoid using `any`, broad casts or non-null assertions to suppress real type errors; validate unknown input at boundaries.
- Do not add React hooks, memoization, context or state libraries without a concrete reason. Keep effect cleanup, error states, keyboard navigation and accessible names.
- Use project scripts for lint, typecheck, unit/integration tests and build. Inspect package.json before suggesting a command. Do not introduce a new toolchain merely to run a check.

## HTML / CSS / UI

- Use semantic elements, keyboard/focus behavior and existing design tokens. Preserve contrast, reduced-motion support, responsive behavior and localization. Default to existing UI patterns over unsolicited redesigns.
- Review decorative components for actual utility; avoid automatically adding hero badges, gradient headings, giant shadows, pointless stats, cards within cards, invented marketing copy and visual noise. Keep them if they serve the requested design and existing visual language.
- Verify interactions, loading/empty/error states, long translations and supported themes when relevant. Do not claim visual verification unless rendered or inspected.

## Tests and verification

Use the project's existing test harness. Cover the requested behavior, realistic boundary conditions and failure cases. A test should fail when the behavior it protects is broken. Avoid weakening assertions, disabling checks, changing security settings or removing tests to get a green result. Check diffs and actual tool exit status. Report pass/fail/not run with reason, not an invented guarantee.

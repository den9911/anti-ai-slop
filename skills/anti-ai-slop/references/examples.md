# Original calibration examples

All examples are fictional and illustrative. Use only facts established in the actual task.

## Russian prose

Before: «Наше инновационное решение открывает новые горизонты эффективного управления задачами, обеспечивая удобство и гибкость».

After, if supported: «Приложение хранит задачи локально и позволяет экспортировать их в CSV».

Why: names behavior rather than asserting quality. If CSV is not supported, do not add it.

## English README

Before: "A powerful and seamless platform designed to revolutionize your workflow."

After, if supported: "A desktop app for recording keyboard shortcuts and exporting them as JSON."

## Uncertainty

Before: "The new cache significantly improves performance."

After: "The cache avoids repeated database reads for the same key. Latency has not been measured."

Do not invent a benchmark or delete the measurement caveat.

## Rust: comments and domain naming

Before:

```rust
// Calculate the final result by leveraging the provided value.
fn process_value(value: u64) -> u64 {
    // Convert seconds to milliseconds.
    value * 1000
}
```

After (if overflow is possible and the caller contract allows Result/Option):

```rust
fn seconds_to_millis(seconds: u64) -> Option<u64> {
    seconds.checked_mul(1_000)
}
```

This changes the return type; do not make that change in a style-only refactor. Inspect and update authorized call sites, and test overflow. Otherwise retain the existing contract and address overflow separately.

## TypeScript: explicit failure

Before:

```ts
async function getConfig(url: string) {
  try {
    return await (await fetch(url)).json();
  } catch {
    return {};
  }
}
```

After, if the contract permits rejecting on failure:

```ts
async function getConfig(url: string): Promise<unknown> {
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`Config request failed: ${response.status}`);
  }
  return response.json();
}
```

Validate the decoded object against the real schema at the appropriate boundary. Do not silently change a deliberately documented fallback.

## Commit

Before: `Enhance overall stability and streamline user experience`

After: `fix: retain selected theme after restart` (if that is the actual diff and the repository uses conventional commits).

## UI copy

Before: `Oops! Something went wrong. We're committed to providing a seamless experience.`

After, for an actual save failure: `Could not save the file. Check the folder permissions and try again.`

Only suggest checking permissions if plausible for the known failure. Use a more specific message if the error is known.

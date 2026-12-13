# Примеры до и после

Все примеры условные и составлены для этого скила. Используй в реальной задаче лишь подтверждённые факты.

## Русский текст

До: «Наше инновационное решение открывает новые горизонты эффективного управления задачами, обеспечивая удобство и гибкость».

После, если подтверждено: «Приложение хранит задачи локально и позволяет экспортировать их в CSV».

Если CSV не поддерживается, не добавляй его.

## Английский README

До: "A powerful and seamless platform designed to revolutionize your workflow."

После, если подтверждено: "A desktop app for recording keyboard shortcuts and exporting them as JSON."

## Неопределённость

До: «Новый кеш значительно повышает производительность».

После: «Кеш исключает повторное чтение одного ключа из базы. Задержка не измерялась».

Не выдумывай результаты бенчмарка и не удаляй оговорку.

## Rust: имена и комментарии

До:

```rust
// Calculate the final result by leveraging the provided value.
fn process_value(value: u64) -> u64 {
    // Convert seconds to milliseconds.
    value * 1000
}
```

После, если возможно переполнение и контракт допускает Option/Result:

```rust
fn seconds_to_millis(seconds: u64) -> Option<u64> {
    seconds.checked_mul(1_000)
}
```

Возвращаемый тип изменился. Не меняй его при исключительно стилистическом рефакторинге. Если изменение разрешено, обнови места вызова и проверь переполнение. Иначе сохрани контракт и рассмотри переполнение отдельно.

## TypeScript: явная ошибка

До:

```ts
async function getConfig(url: string) {
  try {
    return await (await fetch(url)).json();
  } catch {
    return {};
  }
}
```

После, если контракт разрешает reject при сбое:

```ts
async function getConfig(url: string): Promise<unknown> {
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`Config request failed: ${response.status}`);
  }
  return response.json();
}
```

Проверь полученный объект по реальной схеме на соответствующей границе. Не меняй тихо документированный fallback.

## Коммит

До: `Enhance overall stability and streamline user experience`.

После: `fix: retain selected theme after restart`, если diff действительно исправляет сохранение темы и проект использует Conventional Commits.

## Сообщение интерфейса

До: «Упс! Что-то пошло не так. Мы стремимся обеспечить удобство работы».

После при соответствующей ошибке: «Не удалось сохранить файл. Проверьте права на папку и повторите попытку».

Совет проверять права уместен лишь при правдоподобной причине ошибки; если причина известна, укажи её точнее.

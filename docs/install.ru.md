# Установка

[English](install.md) · [Главная](../README.ru.md)

Выберите один путь установки скила. Глобальная установка удобна для личных проектов, локальная позволяет команде зафиксировать версию.

## ChatGPT / Codex Desktop

Откройте [последний успешный запуск проверки](https://github.com/den9911/anti-ai-slop/actions/workflows/validate.yml), скачайте артефакт **anti-ai-slop** (может потребоваться вход в GitHub), распакуйте внешний архив и импортируйте вложенный `skill.zip`, если клиент поддерживает импорт скилов. Из полного архива репозитория сначала соберите `dist/skill.zip` командой `python3 scripts/check_repository.py --package`. Не импортируйте ZIP всего репозитория как скил. Подробности для конкретного клиента: [официальная документация](https://learn.chatgpt.com/docs/build-skills).

## Codex CLI (macOS, Linux)

Клонируйте репозиторий и установите скил для всех проектов:

```sh
git clone https://github.com/den9911/anti-ai-slop.git
cd anti-ai-slop
mkdir -p "$HOME/.agents/skills"
target="$HOME/.agents/skills/anti-ai-slop"
test ! -e "$target" && test ! -L "$target" && \
  ln -s "$(pwd)/skills/anti-ai-slop" "$target"
```

Не перемещайте каталог репозитория, на который указывает ссылка. Если путь уже существует, сначала проверьте прежнюю установку. Для независимой установки распакуйте отдельный `skill.zip` в `$HOME/.agents/skills`. Для одного проекта скопируйте папку скила в `.agents/skills` в его корне. Не устанавливайте несколько копий с одинаковым именем.

## Codex CLI (Windows PowerShell)

Из корня репозитория:

```powershell
$skills = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force $skills | Out-Null
$target = Join-Path $skills 'anti-ai-slop'
if (Test-Path $target) { throw 'Inspect the existing installation first.' }
Copy-Item -Recurse 'skills/anti-ai-slop' $target
```

Команда копирует папку. Для обновления сначала удалите старую копию или сохраните её отдельно. Если скил не появился в списке, перезапустите Codex. См. [пути поиска скилов](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

## Обновление

Если скил установлен через символическую ссылку, обновите исходный клон:

```sh
git pull --ff-only
```

Для установки копированием сохраните прежнюю папку отдельно и замените её новой копией. При необходимости перезапустите клиент. Автоматический выбор зависит от клиента и модели; в важных задачах вызывайте скил явно.

## Проверка и упаковка

Из корня репозитория, с Python 3.10+:

```sh
python3 -m unittest discover -s scripts -p "test_*.py"
python3 scripts/check_repository.py --package
```

Результат — `dist/skill.zip`. Проверки подтверждают корректность метаданных и упаковки, а не поведение модели. См. [сценарии оценки](../evals/README.ru.md).

Далее — [руководство по использованию](usage.ru.md).

# Installation

[Русский](install.ru.md) · [Home](../README.md)

Choose one installation location per skill. The global location is convenient for personal use; a repository-local copy lets a team pin a version.

## ChatGPT / Codex desktop

Open the [latest successful validation run](https://github.com/den9911/anti-ai-slop/actions/workflows/validate.yml), download the **anti-ai-slop** artifact (GitHub login may be required), extract the outer archive and import the enclosed `skill.zip` if your client supports skill import. If you have the full repository archive instead, first create the skill bundle with `python3 scripts/check_repository.py --package` (output: `dist/skill.zip`). Do not import the full repository ZIP as a skill. Consult the [official skill guide](https://learn.chatgpt.com/docs/build-skills) for your client.

## Codex CLI (macOS, Linux)

Clone the repository and install the skill for all your repositories:

```sh
git clone https://github.com/den9911/anti-ai-slop.git
cd anti-ai-slop
mkdir -p "$HOME/.agents/skills"
target="$HOME/.agents/skills/anti-ai-slop"
test ! -e "$target" && test ! -L "$target" && \
  ln -s "$(pwd)/skills/anti-ai-slop" "$target"
```

Keep the cloned directory in place. If that path already exists, inspect and update the previous installation rather than creating a duplicate. For an independent installation, extract the single-skill ZIP into `$HOME/.agents/skills` instead. For repository-specific installation, copy the skill folder into `.agents/skills` at that repository's root. Avoid installing multiple copies with the same name.

## Codex CLI (Windows PowerShell)

From the repository root:

```powershell
$skills = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force $skills | Out-Null
$target = Join-Path $skills 'anti-ai-slop'
if (Test-Path $target) { throw 'Inspect the existing installation first.' }
Copy-Item -Recurse 'skills/anti-ai-slop' $target
```

This copies the skill; repeat the installation after removing or safely backing up an older copy to update it. Restart Codex if the skill is not listed. See [local skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

## Keep the skill updated

If you installed it using a symbolic link, pull updates in the original clone:

```sh
git pull --ff-only
```

For copied installations, back up the existing skill directory and replace it with a new copy. Restart the client if necessary. Automatic selection depends on the client and model; invoke the skill explicitly for important tasks.

## Verify the package

From the repository root, with Python 3.10+:

```sh
python3 -m unittest discover -s scripts -p "test_*.py"
python3 scripts/check_repository.py --package
```

The output is `dist/skill.zip`. These checks validate packaging and metadata, not model behavior. See the [evaluation guide](../evals/README.md).

Continue with the [usage guide](usage.md).

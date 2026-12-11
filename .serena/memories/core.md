# Core Map

- Project Type: Markdown kit of rules, skills and downstream doc specs, plus Python/Bash maintenance scripts.
- Key Directories:
  - `rules/`: Static agent behavior rules.
  - `skills/`: Skills (`SKILL.md` files), installed to every platform listed in `skills/README.md`.
  - Others (`docs/`, `scripts/`): see the file-responsibility table (檔案責任) in root `AGENTS.md`.
- Key Invariants:
  - Run all checks in `mem:task_completion` after any edit. Refer to `mem:conventions` for details.
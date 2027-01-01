# Start here · Начните здесь

1. **Pick one skill.** For layouts, tokens or accessibility, open [Visual design](skills/af-visual-design/SKILL.md); for writing, PDFs or slides, open [Editorial QA](skills/af-editorial-qa/SKILL.md). Follow its linked references as needed.
2. **Read-only chat?** Use the instructions for this conversation, without promising an installation. If the link cannot be opened, ask for the relevant skill folder or files. В обычном чате достаточно прочитать навык и использовать его для текущей задачи.
3. **Project workspace?** Ask which project and skill may be changed. Choose the corresponding standalone ZIP from [README.md](README.md), verify it against the release's SHA-256, inspect the filenames, and unpack into a fresh staging directory. Reject absolute paths, traversal or symlinks. When using an inspected checkout instead, take the complete `skills/<name>/` directory, including its `LICENSE`.
4. Copy the complete extracted `<name>/` directory, **not the ZIP and not just SKILL.md**, under the target below. If a target already exists, stop; do not merge or replace. Only change the chosen project, never a global account.
   - [Codex](https://developers.openai.com/codex/skills/): `.agents/skills/<name>/SKILL.md`
   - [Claude Code](https://code.claude.com/docs/en/skills): `.claude/skills/<name>/SKILL.md`
5. Verify the copied `SKILL.md`, `LICENSE` and every linked local file. If the actual client is available, check that it discovers the skill and try the example in README.md; otherwise report only the filesystem checks. No external installer, deployment or credentials are required.

Для установки извлеките архив в новую папку. Скопируйте каталог навыка целиком, **вместе с LICENSE**, в область проекта выбранного клиента. Не заменяйте существующие файлы. Установка в чате без доступа к файлам не выполняется.

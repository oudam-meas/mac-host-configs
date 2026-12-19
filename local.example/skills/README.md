# Private skills

Put a Claude Code skill here that must stay off GitHub, one folder per
skill: `local/skills/<name>/SKILL.md`. `install.sh` links each folder
into `claude/skills/<name>` and adds that path to `.git/info/exclude`,
so git never sees it.

`local/` is not backed up by git. Keep a copy somewhere private if you
want these skills on the next machine.

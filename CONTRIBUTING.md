# Contributing to Launch Kit

Fixes are welcome, most of all for out-of-date dashboard links, provider steps and platform limits.

## Rules for every skill

- Plain, simple English. Short sentences. No emoji. No marketing words.
- Never handle secret values.
- Never run destructive commands, push, deploy, publish or send anything without the user's explicit yes.
- Legal text is always labelled as a draft.
- Work without Launch Doctor installed.
- No scripts unless the skill truly needs one. If it does, standard library only, and no network unless the skill's purpose needs it and says so.

## Layout

Each skill is `skills/<name>/SKILL.md` with:

- frontmatter: `name` (same as the folder) and `description` (one line, under 1024 characters, says what it does and when to use it, no `: ` inside)
- `## When to use`
- `## Safety`
- `## Steps`, numbered
- `## Example output`, with a code block

## Never commit a key

Not even a fake one at full length. Write the prefix only, for example `sk_live_`.

## Before a pull request

```
python tests/check_skills.py
claude plugin validate .
```

When you change a link, limit or dashboard step, say in the pull request which official page you checked.

If you add a skill, add it to the list in `tests/check_skills.py` and to the table in `README.md`.

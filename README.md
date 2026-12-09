<div align="center">

# Launch Kit

**11 free Claude Code skills that get your AI-built app launched safely.**

[![License: MIT](https://img.shields.io/github/license/SHARAJ379/Launch-Kit)](LICENSE)
[![Release](https://img.shields.io/github/v/release/SHARAJ379/Launch-Kit)](https://github.com/SHARAJ379/Launch-Kit/releases)
[![Skills](https://img.shields.io/badge/skills-11-blue)](#skills)
[![Stars](https://img.shields.io/github/stars/SHARAJ379/Launch-Kit?style=flat)](https://github.com/SHARAJ379/Launch-Kit/stargazers)

</div>

Works with [Launch Doctor](https://github.com/SHARAJ379/Launch-Doctor), a free pre-launch scanner for leaked keys, open databases and more.

## What it is

You built an app with AI tools and it works on your laptop. Launch Kit is a set of skills for the rest: checking for common mistakes, legal drafts, error tracking, launch day, launch posts and the first week of reports.

It is for solo builders and small teams who ship with Claude Code and want a careful second pair of eyes before real users arrive.

## Install

**Plugin marketplace** (in Claude Code):

```
/plugin marketplace add SHARAJ379/Launch-Kit
/plugin install launch-kit@launch-kit
```

**Or copy the skills into one project** (macOS, Linux, Git Bash):

```
git clone https://github.com/SHARAJ379/Launch-Kit.git
mkdir -p your-app/.claude/skills
cp -r Launch-Kit/skills/* your-app/.claude/skills/
```

Windows PowerShell:

```
git clone https://github.com/SHARAJ379/Launch-Kit.git
New-Item -ItemType Directory -Force your-app\.claude\skills
Copy-Item -Recurse Launch-Kit\skills\* your-app\.claude\skills\
```

To use them in all your projects, copy into `~/.claude/skills/` instead. A copy replaces any skill with the same name there, so check first. Read skills before you install them, from this repo or any other. They are instructions your AI assistant will follow.

## Example

```
> Is my app ready to launch?

Not yet. Two serious problems:
1. A live Stripe key is written in src/server.js (line 2). Rotate it first.
2. The /webhook route does not verify Stripe's signature.
Not checked: git history, your live site, dashboard settings.
```

Ask in your own words, or call a skill by name.

## Skills

With the plugin install, commands start with `launch-kit:`, for example `/launch-kit:launch-check`. With a copied install, drop that part: `/launch-check`.

| Skill | What it does | Use it |
|---|---|---|
| `launch-check` | Finds launch problems and fixes them one at a time, with a re-check after each | Before a first launch or big release |
| `rotate-keys` | Steps to replace a leaked key, with each provider's dashboard and guide | When a key may have been seen |
| `privacy-policy` | Drafts a privacy policy from the services your code uses | Before launch, or after adding a service |
| `terms-and-refunds` | Drafts terms of service and a refund policy | Before taking money or sign-ups |
| `error-tracking` | Adds Sentry or PostHog and a friendly error screen | Before real users arrive |
| `launch-day` | Checklist: env vars, live payments, email DNS, backups, uptime, rollback | Launch day or the day before |
| `landing-copy` | Hero line, features, FAQ and call to action | When the app works and needs a page |
| `store-listing` | App Store and Play Store text for Expo and React Native apps | Close to submission |
| `launch-post` | Posts for Product Hunt, Reddit, X and LinkedIn | When the app is live or has a date |
| `feedback-loop` | Adds a feedback link or form and one place for reports | Before launch |
| `first-week` | Turns reports and errors into a fix list in order of priority | After launch, and as reports pile up |

## How it works

Each skill is a `SKILL.md` file: instructions Claude reads when you ask for that task. `launch-check` can use [Launch Doctor](https://github.com/SHARAJ379/Launch-Doctor), a free pre-launch scanner. With your yes, `npx` downloads and runs it. Every skill also works without it, though the manual check covers much less. Node.js is needed only for Launch Doctor and for JavaScript projects.

What the skills never do:

- Ask for, print or store a secret value.
- Run destructive commands, push, deploy, publish or send anything without your explicit yes.
- Present legal text as anything but a draft. It is not legal advice. Have it checked.
- Call your app "secure". A check only covers what it checks.

If a key is already written into your code, Claude can come across it while reading your files. Rotate any key that was in your code. These are instructions to an AI model, not a technical lock, so keep Claude Code's permission prompts on and read what it asks to run. Notes from trial runs are in [docs/trial.md](docs/trial.md).

## Contributing

Fixes are welcome, most of all for out-of-date dashboard links, provider steps and platform limits. See [CONTRIBUTING.md](CONTRIBUTING.md). Check your change with:

```
python tests/check_skills.py
```

Report security problems as described in [SECURITY.md](SECURITY.md). This project follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

MIT. Author: [SHARAJ379](https://github.com/SHARAJ379). See [LICENSE](LICENSE) and [CHANGELOG.md](CHANGELOG.md).

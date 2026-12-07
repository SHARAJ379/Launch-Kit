# Launch Kit

11 free Claude Code skills that get your AI-built app launched safely.

## Install

### 1. Plugin marketplace

In Claude Code:

```
/plugin marketplace add SHARAJ379/Launch-Kit
/plugin install launch-kit@launch-kit
```

Or from a terminal:

```
claude plugin marketplace add SHARAJ379/Launch-Kit
claude plugin install launch-kit@launch-kit
```

### 2. Copy into `.claude/skills`

For one project (macOS, Linux, Git Bash):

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

For all your projects, copy into `~/.claude/skills/` instead. If you already have a skill with the same name there, the copy replaces its files, so check first.

Uses Launch Doctor (https://github.com/SHARAJ379/Launch-Doctor) to find the problems.

You built an app with AI tools and it works on your laptop. These skills help with the rest: checking for common mistakes, legal drafts, error tracking, launch day, launch posts and the first week of reports.

## What these skills never do

- They never ask for, print or store a secret value.
- They never run destructive commands, push, deploy, publish or send anything without your explicit yes.
- Legal text is always labelled as a draft. It is not legal advice. Have it checked.
- They never call your app "secure". A check only covers what it checks.

If a key is already written into your code, Claude can come across it while reading your files. Rotate any key that was in your code.

These are instructions to an AI model, not a technical lock. Keep Claude Code's permission prompts on and read what it asks to run.

## The skills

| Skill | What it does | Example command |
|---|---|---|
| `launch-check` | Finds launch problems and fixes them one at a time, with a re-check after each | `/launch-kit:launch-check` |
| `rotate-keys` | Steps to replace a leaked key, with each provider's dashboard and guide | `/launch-kit:rotate-keys Stripe` |
| `privacy-policy` | Drafts a privacy policy from the services your code uses | `/launch-kit:privacy-policy` |
| `terms-and-refunds` | Drafts terms of service and a refund policy | `/launch-kit:terms-and-refunds` |
| `error-tracking` | Adds Sentry or PostHog and a friendly error screen | `/launch-kit:error-tracking` |
| `launch-day` | Checklist: env vars, live payments, email DNS, backups, uptime, rollback | `/launch-kit:launch-day yourdomain.com` |
| `landing-copy` | Hero line, features, FAQ and call to action | `/launch-kit:landing-copy` |
| `store-listing` | App Store and Play Store text for Expo and React Native apps | `/launch-kit:store-listing` |
| `launch-post` | Posts for Product Hunt, Reddit, X and LinkedIn | `/launch-kit:launch-post https://yourapp.com` |
| `feedback-loop` | Adds a feedback link or form and one place for reports | `/launch-kit:feedback-loop` |
| `first-week` | Turns reports and errors into a fix list in order of priority | `/launch-kit:first-week` |

You can also just ask in your own words, for example "is my app ready to launch?".

The commands above are for the plugin install. If you copy the skills instead, drop the `launch-kit:` part: `/launch-check`.

## Another way to install: ask Claude

Paste this into Claude Code:

```
Install the skills from https://github.com/SHARAJ379/Launch-Kit into this project's
.claude/skills folder. Show me what you will copy first, and do not overwrite
any skill I already have.
```

Read skills before you install them, from this repo or any other. They are instructions your AI assistant will follow.

## Launch Doctor

`launch-check` uses [Launch Doctor](https://github.com/SHARAJ379/Launch-Doctor), a free pre-launch scanner, and `launch-day` recommends it. You do not need to install it first. With your yes, `npx` downloads and runs it. Every skill also works without it, though the manual check in `launch-check` covers much less.

## Requirements

- Claude Code.
- Node.js, only for Launch Doctor and for JavaScript projects.

## Checks

```
python tests/check_skills.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md). Notes from a trial run are in [docs/trial.md](docs/trial.md).

## License

MIT. Author: [SHARAJ379](https://github.com/SHARAJ379).

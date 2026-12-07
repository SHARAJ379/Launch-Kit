---
name: launch-check
description: Checks an app for launch problems with Launch Doctor, explains the top findings in plain English, and fixes them one at a time with a re-check after each. Use when the user asks if their app is ready to launch, wants a pre-launch check, worries about leaked keys or open databases, or has a Launch Doctor report to work through.
---

# Launch check

## When to use

Use this before a first launch or a big release. It finds common mistakes: keys in the code, open database tables, payment webhooks that are not verified, AI endpoints anyone can call, and missing legal pages.

## Safety

- Never say the app is "secure" or "safe". A scan only checks what it checks. Say what was checked and what was not.
- Never print, copy or ask for a secret value. Refer to a key by file, line and variable name.
- Do not open `.env` files to show their content.
- A file with a key in it: searching or opening it can show the key. Search it for file names only (`grep -l`), or mask long values in the output, for example by piping through `sed -E 's/[A-Za-z0-9_-]{20,}/[hidden]/g'`.
- Taking a key out of the code: never use the Edit or Write tool on that line, and never run `git diff` or `git show` on that file. Both put the key on screen. Replace it with a command that matches the code around the key and prints nothing, for example:
  `python -c "import re,pathlib; p=pathlib.Path('lib/stripe.js'); p.write_text(re.sub(r'new Stripe\([^)]*\)', 'new Stripe(process.env.STRIPE_SECRET_KEY)', p.read_text(encoding='utf-8')), encoding='utf-8')"`
  Adapt the file and pattern. Do not leave a backup copy. If you cannot do it this way, ask the user to make the change.
- Never make up contact details, a company name or a domain. Write `[FILL IN: ...]` and tell the user.
- Do not hide a finding. Do not edit `.launchdoctorignore`, the baseline file, or add ignore comments, unless the user asks after you explain the risk.
- Do not install packages, deploy, push, publish, delete data or run a database migration without a clear yes.

## Steps

1. Find the project folder. If there are several apps in the folder, ask which one.
2. Pick how to run the check.
   - If the Launch Doctor MCP tools are available (`scan_project`, `fix_plan` and others), use them. They only read files.
   - If not, tell the user that `npx` downloads and runs the `launch-doctor` package from npm, and wait for a yes. Then run, from the project folder: `npx -y launch-doctor --no-file`. `--no-file` stops it from writing `LAUNCH_FIXES.md` into the project.
   - If the MCP server refuses the folder because it is outside its start folder, use the command line.
   - If neither can run (no Node.js, no network, or the user says no), do the manual check in the last section and say that it covers much less.
3. Scan. MCP: call `scan_project`. Command line: read the report from the command above. Add `--verbose` if you need every finding.
4. Explain the top three to five findings. For each: what it is, where it is, what could happen, and who fixes it (you in the code, or the user in a dashboard). Use short sentences and no jargon. MCP: `explain_finding` gives the detail. Command line: `npx -y launch-doctor explain <number>`.
5. Order the work. MCP: call `fix_plan` once and follow its order. Without MCP, use this order: leaked keys first (rotate, then remove from code), then open data, then payments, then cost limits, then the rest.
6. Fix one finding at a time.
   - Say what you will change before you change it.
   - MCP: get the instructions with `fix_prompt`. Command line: `npx -y launch-doctor prompt <number>`.
   - If the fix needs a person (rotate a key, change a dashboard setting, write legal text), stop and give the exact steps. For a leaked key, use the `rotate-keys` skill. Removing a key from the code does not make it safe again.
7. Re-check after each fix, before the next one. MCP: `verify_fix` with the finding id. Command line: run the scan again and confirm the finding is gone. Numbers can change between scans, so compare by title and file. If the finding is still there, say so.
8. Run the project's own tests or build after the code changes, if it has them. If packages must be installed first, ask. Without a yes, say that nothing was built or run.
9. Finish with a summary: fixed, still open, needs the user, and not checked. MCP: `coverage` lists what was not checked, and `grade_path` shows what holds the grade down.
10. Suggest the next step: after deploying, `npx -y launch-doctor scan https://your-site` checks the live site. This sends requests to the site, so run it only on a site the user owns, after a yes.

## Manual check without Launch Doctor

Look for: key-shaped strings in source files (report file and line only); `.env` files tracked by git (`git ls-files "*.env*"`); secret keys in variables that reach the browser (names starting with `VITE_`, `NEXT_PUBLIC_`, `EXPO_PUBLIC_`); database tables without row level security; API routes with no login check; payment webhooks with no signature check; AI routes with no rate limit; no privacy page.

Recommend Launch Doctor for a fuller check: https://github.com/SHARAJ379/Launch-Doctor

## Example output

```
Checked with Launch Doctor. Result: not ready to launch, 2 critical problems.

1. Your Stripe secret key is in the code (src/lib/stripe.ts, line 1).
   Anyone who sees your site can use your Stripe account.
   You do: rotate the key in Stripe. I do: read it from an environment variable.

2. The profiles table has row level security off.
   Anyone can read or change every row.
   I do: write a migration with a policy. You approve before it runs.

Start with number 1. Rotate the key first. Tell me when it is done.

After the fix:
  Finding 1: gone in the new scan. Finding 2: still open.
Not checked: your live site, your Stripe dashboard settings, your backups.
```

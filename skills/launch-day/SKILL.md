---
name: launch-day
description: Builds and walks through a launch day checklist for this app, covering host environment variables, live payment keys, email DNS records (SPF, DKIM, DMARC), backups, an uptime monitor and a rollback plan. Use when the user is about to launch, go live, switch to production, or asks what to check on launch day.
---

# Launch day

## When to use

Use this on the day of launch or the day before. It turns the code into a short checklist with proof for each item.

## Safety

- If you see a key written in the code, never repeat it. Give the file and line, and point to the `rotate-keys` skill.
- Never ask for or show a key value. Check that variable names are set, not what they hold.
- Do not deploy, change DNS, run migrations, switch payment mode or send email without a clear yes for that one action. Prefer that the user does these.
- Do not mark an item done unless you checked it or the user told you it is done. Write which of the two.

## Steps

1. Read the code to find: the host, the environment variables it reads, the payment provider, the email provider, the database, and any cron jobs or webhooks.
2. If Launch Doctor is available, run it first (use the `launch-check` skill, or `npx -y launch-doctor --no-file` after a yes). Critical findings block the launch. It works without Launch Doctor too.
3. Environment variables: list every name the code reads. The user compares it with the host's settings. Flag secrets that use a browser prefix.
4. Payments: live keys on the host, test keys only on local and preview. A live webhook endpoint with its own signing secret. Products and prices exist in live mode. Plan one real small payment and a refund.
5. Email: the sending domain is verified at the provider, with SPF and DKIM records, and a DMARC record at `_dmarc.yourdomain` (starting with `p=none` is fine). To check, the user can run `npx -y launch-doctor --domain yourdomain.com --no-file`, which looks up DNS records over the network. Without it, use `nslookup -type=TXT yourdomain.com` and `nslookup -type=TXT _dmarc.yourdomain.com`. Send one test email and check it is not in spam.
6. Backups: find out if the plan includes automatic backups and for how many days. Free database plans often have none. Make one manual export now. A backup nobody has tried to restore may not work.
7. Uptime: set a monitor on the home page and one health route, with alerts to a phone or email the user reads. Offer to add a small health route.
8. Errors and limits: error tracking is on (`error-tracking` skill), spending limits are set for AI and hosting, sign up and AI routes have rate limits.
9. Pages: privacy, terms, refunds and a contact way are linked and load.
10. Rollback plan, written down before launch: how to put back the last good version on this host, what to do if a database migration is involved (code rollback does not undo it), who decides, and what message users see.
11. Test as a new user on the live site, on a phone: sign up, the main action, pay, get the email, log out, reset the password.
12. Save the checklist to `LAUNCH_DAY.md` and tick items only as they are confirmed. End with the blockers.

## Example output

```
LAUNCH_DAY.md

Blockers (2)
[ ] STRIPE_WEBHOOK_SECRET is read by the code but you have not confirmed it on the host.
[ ] No DMARC record found for yourapp.com (I checked with nslookup).

Done
[x] Build passes (I ran it).
[x] Live Stripe key set on the host (you told me).

Rollback
1. Vercel: Deployments, pick the last good one, "Promote" or "Instant Rollback".
2. No database migration in this release, so no data steps.
3. If payments break: turn off the checkout button and post a note.
```

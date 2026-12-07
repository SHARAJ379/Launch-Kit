---
name: rotate-keys
description: Walks the user through replacing a leaked API key or token for Stripe, OpenAI, Anthropic, Supabase, AWS, GitHub, Resend, Clerk, Google, Twilio, SendGrid and others, with official dashboard links. Use when a key was committed, pasted into a chat, shipped in browser code, found by a scanner, or the user asks to rotate or revoke a key.
---

# Rotate keys

## When to use

Use this when a key may have been seen by someone else. Treat it as leaked if it was pushed to git, pasted into a chat or ticket, shipped in a web or mobile app, or shown in a screenshot. Removing it from the code is not enough. Only rotating it stops the old key from working.

## Safety

- Never ask the user to paste a key. If they paste one anyway, do not repeat it. Tell them to rotate that key too.
- Never print, store or write a key value. Do not open `.env` files. Do not run commands that echo environment variables.
- The user creates, copies and pastes new keys themselves.
- A file with a key in it: searching or opening it can show the key. Search it for file names only (`grep -l`), or mask long values in the output, for example by piping through `sed -E 's/[A-Za-z0-9_-]{20,}/[hidden]/g'`.
- Taking a key out of the code: never use the Edit or Write tool on that line, and never run `git diff` or `git show` on that file. Both put the key on screen. Replace it with a command that matches the code around the key and prints nothing, for example:
  `python -c "import re,pathlib; p=pathlib.Path('lib/stripe.js'); p.write_text(re.sub(r'new Stripe\([^)]*\)', 'new Stripe(process.env.STRIPE_SECRET_KEY)', p.read_text(encoding='utf-8')), encoding='utf-8')"`
  Adapt the file and pattern. Do not leave a backup copy. If you cannot do it this way, ask the user to make the change.
- Do not rewrite git history, force push, delete a key or redeploy without a clear yes.

## Steps

1. Find out which provider and which kind of key. Search the code for the variable name, not the value. The prefix helps: Stripe `sk_live_` and `rk_live_`, Anthropic `sk-ant-`, OpenAI `sk-`, GitHub `ghp_` and `github_pat_`, AWS `AKIA`, Supabase `sb_secret_`, Resend `re_`, Clerk `sk_live_`. Stripe and Clerk share a prefix, so check the variable name.
2. Check if the key is meant to be public. Publishable keys (Stripe `pk_`, Clerk `pk_`, Supabase publishable or anon) are made for the browser. They do not need rotation for being visible. For Supabase, check that row level security is on instead.
3. List every place that uses the key: local `.env`, hosting settings, CI secrets, cron jobs, other apps. List variable names and places only.
4. Warn about downtime. Where the provider allows two keys at once, do it in this order: create new, update everywhere, redeploy, test, then delete old. If the key is being abused now, delete it first and accept the downtime.
5. Give the steps for that provider from the table below. Include the guide link. Dashboards change, so if the page differs, follow the guide.
6. The user puts the new value in `.env` and in the host settings. You may add the variable name with an empty value to `.env.example`.
7. Make sure `.env` is in `.gitignore`. If it is tracked by git, `git rm --cached .env` stops tracking it. Ask first.
8. Test one real action that uses the key.
9. The user deletes or revokes the old key.
10. Check the provider's logs, usage and billing for activity the user does not recognise. If there is any, contact the provider's support.
11. Explain history: once the old key is revoked, rewriting git history is usually not needed. See https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

## Providers

Each entry gives the dashboard and the official guide. The steps were checked against the guide on 2026-12-07. Where a guide does not give a step, the entry says "see the provider's guide". Do not fill that gap from memory.

**Stripe**
Dashboard: https://dashboard.stripe.com/apikeys . Guide: https://docs.stripe.com/keys
Open the key's menu and choose "Rotate key". The old key can stay valid for up to 7 days. Choose "Now" if it is being abused.
Webhook signing secrets are separate. Guide: https://docs.stripe.com/webhooks . In the Webhooks tab, open the endpoint, then the menu, then "Roll secret". Expire the old secret at once, or after up to 7 days.

**OpenAI**
Dashboard: https://platform.openai.com/api-keys . Guide: https://developers.openai.com/api/docs/guides/api-keys
Create a replacement key, update the app, check that it works, then revoke the old key. For button names, see the provider's guide.

**Anthropic**
Dashboard: https://platform.claude.com/settings/keys . Guide: https://platform.claude.com/docs/en/manage-claude/api-keys
Create a new key and deploy it. Disable the old key (this can be undone), confirm requests still work, then delete it (this is permanent). If it leaked: https://support.claude.com/en/articles/8384961-what-should-i-do-if-i-suspect-my-api-key-has-been-compromised

**Supabase**
Dashboard: https://supabase.com/dashboard/project/_/settings/api-keys . Guide: https://supabase.com/docs/guides/security/rotate-leaked-api-keys
Secret keys: create a new one, move the app to it, delete the old one. Deleting cannot be undone.
Legacy `service_role` key: move to the new keys, then disable the legacy keys, and revoke the legacy JWT secret. Creating new keys does not turn off the old ones.

**AWS**
Dashboard: https://console.aws.amazon.com/iam/ . Guide: https://docs.aws.amazon.com/IAM/latest/UserGuide/id-credentials-access-keys-update.html
Create a second access key, update the apps, set the old key to Inactive, check that everything works, then delete it. A user can have two keys at most.

**GitHub**
Dashboard: https://github.com/settings/tokens . Guide: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
Delete the leaked token, then generate a new one. Give it only the access it needs and an expiry date. A deleted token cannot be brought back.

**Resend**
Dashboard: https://resend.com/api-keys . Guide: https://resend.com/docs/knowledge-base/how-to-handle-a-leaked-api-key
Leaked key: open "More options", then "Remove API key". This revokes it at once. Then create a new key and deploy it.
Planned change: create the new key first. Both work until you delete the old one.

**Clerk**
Dashboard: https://dashboard.clerk.com/last-active?path=api-keys . Guide: https://clerk.com/docs/guides/secure/rotate-api-keys
Pick the right instance (production or development). "Add new key", update `CLERK_SECRET_KEY`, redeploy, check "Last used", then delete the old key.
Webhook signing secret: add a new endpoint with the same address and events, use its secret, test it, then delete the old endpoint.

**Google Cloud API keys**
Dashboard: https://console.cloud.google.com/apis/credentials . Guide: https://docs.cloud.google.com/docs/authentication/api-keys
Open the key, "Rotate key", check the restrictions, "Create". Update the apps, then in "Previous key" choose "Delete the previous key".

**Gemini keys made in AI Studio**
Dashboard: https://aistudio.google.com/api-keys . Guide: https://aistudio.google.com/docs/api-key
Create a new key. Do not delete the old key until the new one is working, unless the old one is being abused: then disable or delete it first.

**Twilio Auth Token**
Dashboard: https://console.twilio.com . Guide: https://www.twilio.com/docs/iam/api/authtoken
The guide gives an API route: create a secondary token, move the app to it, then promote it. Promoting deletes the old primary token. For the steps in the Console, see the provider's guide: https://help.twilio.com/hc/en-us/articles/223136027-Auth-Tokens-and-How-to-Change-Them

**SendGrid**
Dashboard: https://app.sendgrid.com/settings/api_keys . Guide: https://www.twilio.com/docs/sendgrid/ui/account-and-settings/api-keys
The guide's order is: delete the key, create a new one, put it in the app. Calls with the old key are rejected as soon as it is deleted, so expect a short gap.

**OpenRouter**
Dashboard: https://openrouter.ai/settings/keys . Guide: https://openrouter.ai/docs/cookbook/administration/api-key-rotation
Create a new key, move the app to it, delete the old one. Both work in between. The guide uses the management API. For the dashboard steps, see the provider's guide.

**Groq**
Dashboard: https://console.groq.com/keys . Guide: https://console.groq.com/docs/production-readiness/security-onboarding
Revoke the key in the Groq Console at once if it leaked, then move to a new key and redeploy. For the exact steps, see the provider's guide.

**Hugging Face**
Dashboard: https://huggingface.co/settings/tokens . Guide: https://huggingface.co/docs/hub/security-tokens
Use "Manage" to delete or refresh the token. "New token" makes a new one.

**Lemon Squeezy**
Dashboard: https://app.lemonsqueezy.com/settings/api . Guide: https://docs.lemonsqueezy.com/guides/developer-guide/getting-started
Create and remove keys under Settings, API. For anything more, see the provider's guide. Their docs say the service shuts down on March 31, 2027.

**Any other provider, or a database password**
Do not guess a link or steps. Tell the user to see the provider's guide and find it in the provider's official docs. The general order is: create new, update, test, revoke old.

## Example output

```
Leaked: STRIPE_SECRET_KEY (live), found in src/lib/stripe.ts line 1.
Used in: your host's environment settings, local .env.

Do these in order:
[ ] 1. Open https://dashboard.stripe.com/apikeys
[ ] 2. On the secret key, open the menu, choose "Rotate key", expiry "Now"
       if you see charges you do not know, else 24 hours.
[ ] 3. Put the new key in your host settings and local .env. Do not paste it here.
[ ] 4. Redeploy (tell me when, I will not do it for you).
[ ] 5. Make one test payment.
[ ] 6. Check https://dashboard.stripe.com/logs for requests you do not know.

I will change the code to read process.env.STRIPE_SECRET_KEY. OK?
```

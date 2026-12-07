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
- Do not rewrite git history, force push, delete a key or redeploy without a clear yes.

## Steps

1. Find out which provider and which kind of key. Search the code for the variable name, not the value. The prefix helps: Stripe `sk_live_` and `rk_live_`, Anthropic `sk-ant-`, OpenAI `sk-`, GitHub `ghp_` and `github_pat_`, AWS `AKIA`, Supabase `sb_secret_`, Resend `re_`, Clerk `sk_live_`. Stripe and Clerk share a prefix, so check the variable name.
2. Check if the key is meant to be public. Publishable keys (Stripe `pk_`, Clerk `pk_`, Supabase publishable or anon) are made for the browser. They do not need rotation for being visible. For Supabase, check that row level security is on instead.
3. List every place that uses the key: local `.env`, hosting settings, CI secrets, cron jobs, other apps. List variable names and places only.
4. Warn about downtime. Where the provider allows two keys at once, do it in this order: create new, update everywhere, redeploy, test, then delete old. If the key is being abused now, delete it first and accept the downtime.
5. Give the steps for that provider from the table below. Dashboards change, so tell the user to trust what they see on the page.
6. The user puts the new value in `.env` and in the host settings. You may add the variable name with an empty value to `.env.example`.
7. Make sure `.env` is in `.gitignore`. If it is tracked by git, `git rm --cached .env` stops tracking it. Ask first.
8. Test one real action that uses the key.
9. The user deletes or revokes the old key.
10. Check the provider's logs, usage and billing for activity the user does not recognise. If there is any, contact the provider's support.
11. Explain history: once the old key is revoked, rewriting git history is usually not needed. See https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

## Providers

**Stripe**: https://dashboard.stripe.com/apikeys
Use "Rotate key" in the key's menu. The old key can stay valid for up to 7 days; choose "Now" if it is being abused. Webhook signing secrets are separate: https://dashboard.stripe.com/webhooks, open the endpoint, "Roll secret". Guide: https://docs.stripe.com/keys

**OpenAI**: https://platform.openai.com/api-keys
Create a new key, update your app, delete the old one. Check usage and set a spending limit.

**Anthropic**: https://platform.claude.com/settings/keys
Create a new key, update your app, delete the old one. Check usage and spend limits.

**Supabase**: https://supabase.com/dashboard/project/_/settings/api-keys
New secret keys: create a second one, move your app, delete the old one. This cannot be undone. Legacy `service_role` key: move to the new secret keys, then disable legacy keys, and revoke the legacy JWT secret. Creating new keys does not turn off the old ones. Guide: https://supabase.com/docs/guides/security/rotate-leaked-api-keys

**AWS**: https://console.aws.amazon.com/iam/home#/security_credentials (your own keys) or IAM, Users, Security credentials.
Create a second access key, update your apps, set the old one to Inactive, test, then delete it. Check CloudTrail: https://console.aws.amazon.com/cloudtrail/home . Guide: https://docs.aws.amazon.com/IAM/latest/UserGuide/id-credentials-access-keys-update.html

**GitHub**: https://github.com/settings/tokens
Delete the leaked token. Generate a new one with the fewest permissions and an expiry date. Check https://github.com/settings/security-log

**Resend**: https://resend.com/api-keys
Create a new key, update your app, remove the old one from its "More options" menu.

**Clerk**: https://dashboard.clerk.com/last-active?path=api-keys
Pick the right instance (production or development). "Add new key", update `CLERK_SECRET_KEY`, redeploy, check "Last used", delete the old key. Webhook secrets are rotated by adding a new endpoint and then deleting the old one. Guide: https://clerk.com/docs/guides/secure/rotate-api-keys

**Google and Gemini API keys**: https://console.cloud.google.com/apis/credentials
Open the key, "Rotate key", update your app, delete the previous key. Add restrictions to the new key. Guide: https://docs.cloud.google.com/docs/authentication/api-keys

**Twilio**: https://console.twilio.com
Create a secondary Auth Token, move your app to it, then promote it. Guide: https://www.twilio.com/docs/iam/api/authtoken

**SendGrid**: https://app.sendgrid.com/settings/api_keys
Create a new key with only the access you need, update your app, delete the old one.

**OpenRouter**: https://openrouter.ai/settings/keys . **Groq**: https://console.groq.com/keys . **Hugging Face**: https://huggingface.co/settings/tokens . **Lemon Squeezy**: https://app.lemonsqueezy.com/settings/api
Create new, update, delete old.

**Any other provider, or a database password**: find the API keys or credentials page in the official dashboard. Do not guess a link. Follow: create new, update, test, revoke old. For a database password, change it and update the connection string.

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

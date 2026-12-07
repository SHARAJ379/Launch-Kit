---
name: privacy-policy
description: Drafts a privacy policy based on the services and data the code really uses, such as payments, login, analytics, error tracking, email and AI providers. Use when the user needs a privacy policy or privacy page, an app store or payment provider asks for one, or the app has none before launch.
---

# Privacy policy

## When to use

Use this before launch, or after adding a service that handles user data. The result is a draft that matches the code. It is not legal advice.

## Safety

- If you see a key written in the code, never repeat it. Give the file and line, and point to the `rotate-keys` skill.
- The draft always starts with this note, and you tell the user the same:
  "Draft, not legal advice. Have it checked by a qualified person before you publish it."
- Never invent facts. If you do not know the company name, country, contact email or how long data is kept, write `[FILL IN: ...]`.
- Never claim compliance with a law (GDPR, CCPA, COPPA and others). Say which rules may apply and that a person must check.
- Do not go looking for secret values. From `.env` files take variable names only.
- Do not publish the page or deploy without a clear yes.

## Steps

1. Read `package.json` (or `requirements.txt`, `pyproject.toml` and similar), `.env.example`, and the source code. For `.env` files, get variable names only, for example with `grep -oE "^[A-Z0-9_]+" .env`.
2. List the services that touch user data. Look for: payments (Stripe, Paddle, Lemon Squeezy, RevenueCat), login (Clerk, Supabase Auth, Auth.js, Firebase), database and files (Supabase, Neon, Firebase, S3), analytics (PostHog, Google Analytics, Plausible, Vercel), errors (Sentry), email (Resend, SendGrid, Postmark), AI (OpenAI, Anthropic, Google, OpenRouter), and hosting.
3. Check each service is really used. A package that is installed but never imported does not go in the policy. List it for the user instead.
4. List the data the code collects: form fields, database columns, cookies, local storage, IP addresses in logs, uploaded files, and text sent to AI providers.
5. Show the user the list as a table with the file where you found each item. Ask what is missing and ask the open questions: who runs the app, contact email, countries of users, minimum age, how long data is kept, how a user asks for deletion.
6. Write the draft with these parts: the draft note; who we are; what we collect; why; who we share it with (each real service, with a link to its privacy policy that you have checked or marked `[CHECK LINK]`); AI features (what is sent and to whom); cookies and local storage; how long we keep data; your choices and rights; children; security (describe plainly, promise nothing absolute); changes; contact.
7. The README may describe plans, not the app. Do not state a price, paid plan or feature unless the code does it. Write `[FILL IN: ...]` and tell the user about the gap. Do not promise things the code does not do either. If there is no way to delete an account, say "email us" and tell the user someone must handle those emails.
8. Save it to `PRIVACY.md` or as a page at `/privacy` in the app's own style. Do not overwrite an existing policy; write `PRIVACY.draft.md` and show the differences.
9. Add a link to the page in the footer or settings screen, if the user agrees.
10. End with the list of `[FILL IN]` items and the reminder to have it checked.

## Example output

```
Services found in your code:
  Stripe   payments, card data goes to Stripe     app/api/checkout/route.ts
  Resend   sends email to the user's address      lib/email.ts
  OpenAI   user prompts are sent for replies      app/api/chat/route.ts
Installed but not used: posthog-js (not in the policy).

PRIVACY.md (start):

> Draft, not legal advice. Have it checked by a qualified person before you publish it.

# Privacy policy
Last updated: [FILL IN: date]

[FILL IN: your name or company] runs this app. Contact: [FILL IN: email].

## What we collect
- Your email address, to create your account and send receipts.
- The text you type into the chat. We send it to OpenAI to write the reply.
- Payment details. Stripe handles them. We do not see your full card number.

3 items to fill in. Please have this checked before you publish.
```

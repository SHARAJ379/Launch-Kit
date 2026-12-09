---
name: error-tracking
description: Adds Sentry or PostHog error tracking and a friendly error screen to the app's stack (Next.js, Vite React, Expo, React Native, Node, Python). Use when the user wants to know when the app breaks, has no crash reporting, shows a blank page or raw stack trace on errors, or is preparing for launch.
---

# Error tracking

## When to use

Use this before real users arrive. Without it, you only hear about errors when someone bothers to tell you.

## Safety

- If you see a key written in the code, never repeat it. Give the file and line, and point to the `rotate-keys` skill.
- The user adds the Sentry DSN or PostHog project key to `.env` and the host settings. Do not ask them to paste it into the chat. Never use a Sentry auth token or PostHog personal API key in app code.
- Ask before installing packages or running a setup wizard.
- Do not send form values, passwords, tokens, card data or message text to the error service. Turn off or limit session replay and personal data unless the user wants it and the privacy policy says so.
- Do not deploy without a clear yes.

## Steps

1. Detect the stack from `package.json`, `requirements.txt` and the folder layout.
2. Check for tracking that already exists. If Sentry or PostHog is there, finish that setup instead of adding a second one.
3. Recommend one: PostHog if the app already uses it for analytics, else Sentry. Let the user choose. Mention that both have free tiers with limits they should check.
4. Read the official guide for that stack before writing code, because the setup changes between versions: https://docs.sentry.io/platforms/ or https://posthog.com/docs/error-tracking
5. Show the plan (packages and files), then wait for a yes.
6. Install the package and add the setup. Read the key from an environment variable with the right prefix for the stack (`NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_`, or none on a server). The app must still start if the variable is empty.
7. Add the friendly error screen: Next.js `app/error.tsx` and `app/global-error.tsx`; React an error boundary; Expo or React Native an error boundary around the root; Express or another server an error handler that returns a plain message and no stack trace.
8. The screen says what happened in plain words ("Something went wrong. Please try again."), offers "Try again", and gives a way to contact the user. It shows no technical details. It must never claim the team was told. Add a line such as "We have been notified" only when the DSN or project key is actually set, and show it only when the tracker is on, for example by checking the variable. With no key set, leave that line out. Never make up a contact address. Use one the user gave or one the app already shows to users, else write `[FILL IN: contact]` and tell the user.
9. Add the variable name to `.env.example` with an empty value. Tell the user to set it on the host.
10. Test with a temporary button or route that throws an error. Run it locally, ask the user to confirm the event shows in the dashboard, then remove the test code.
11. Run the build. Tell the user to add the service to the privacy policy and to turn on email alerts for new errors.

## Example output

```
Stack: Next.js (app router). No error tracking found.
Plan, with Sentry:
  install   @sentry/nextjs
  add       Sentry setup files for server and browser
  add       app/error.tsx, app/global-error.tsx
  env       NEXT_PUBLIC_SENTRY_DSN (you add the value)
OK to go?

The error screen users will see:
  Something went wrong.
  Please try again, or write to help@yourapp.com.
  (Only when the DSN is set: We have been notified.)
  [Try again]
```

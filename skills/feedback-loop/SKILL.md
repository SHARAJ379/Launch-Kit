---
name: feedback-loop
description: Adds a simple feedback link or form to the app and sets up one place to collect first user reports. Use when the user wants users to report bugs or send feedback, asks for a feedback button or contact form, or is about to get their first users.
---

# Feedback loop

## When to use

Use this before launch, so the first problems reach you.

## Safety

- If you see a key written in the code, never repeat it. Give the file and line, and point to the `rotate-keys` skill.
- Collect as little as possible: the message, and an email only if the person wants a reply.
- Do not attach passwords, tokens, cookies or full page data to a report.
- A public form can be spammed. Add a length limit and a rate limit, and validate on the server.
- Ask before installing packages, creating database tables, running migrations or signing up for a service. Do not deploy or send test email without a clear yes.
- Escape or plain-text any message before showing it or putting it in email.

## Steps

1. Detect the stack, and check for an existing contact page, support email or feedback tool.
2. Offer the choices, smallest first:
   - A "Send feedback" link to a `mailto:` address. No backend.
   - A link to a hosted form the user creates (for example Google Forms or Tally).
   - A form in the app that saves to the existing database or sends email through the existing provider.
3. Recommend the smallest one that fits. Let the user choose.
4. Ask for the address or form link. Use `[FILL IN: ...]` if they do not have one yet.
5. Add the link where users will see it when stuck: footer or settings, and the error screen.
6. If building a form: one message box, optional email, page name and app version added automatically. Show a thank-you message and a clear error if sending fails. For a database table, turn on row level security so people can add a report but cannot read others.
7. Make `feedback.md` as the one place to collect reports, with columns: date, where from, what they said, steps to repeat, how many people, status. Add reports from email, chat and posts there too. Do not put names or email addresses in this file if the repo is public.
8. Test by sending one report, after a yes if it sends email or writes to a live database.
9. Tell the user to update the privacy policy if the form stores personal data, and to reply to early reports quickly.
10. Point to the `first-week` skill for sorting the reports.

## Example output

```
Added: "Send feedback" in the footer (components/Footer.tsx), opens
mailto:[FILL IN: address]?subject=Feedback%20(v1.0)
Added: the same link on the error screen.
Created: feedback.md

| date | from | report | steps | people | status |
|------|------|--------|-------|--------|--------|

Not tested: sending, because the address is not filled in yet.
```

---
name: landing-copy
description: Writes landing page copy (hero line, features, FAQ and call to action) in plain words from what the README and code show the app does. Use when the user asks for landing page text, a home page headline, a tagline, feature descriptions or an FAQ.
---

# Landing copy

## When to use

Use this when the app works and needs a page that explains it. Every claim must be true of the code today.

## Safety

- If you see a key written in the code, never repeat it. Give the file and line, and point to the `rotate-keys` skill.
- Only describe features that exist. Check each one in the code. Planned features are not listed, or are marked "planned" if the user wants them.
- Never invent users, numbers, reviews, awards, logos or testimonials.
- Never write "secure", "bank-grade" or "compliant" about the app.
- Do not use hype words such as revolutionary, seamless, effortless, powerful, supercharge, unlock or game-changing.
- Do not change the live page or deploy without a clear yes.

## Steps

1. Read the README, the routes or screens, the pricing code and any existing page.
2. Write down in one sentence: who it is for, what it does, what they do today instead.
3. Ask the user to confirm that sentence. Ask for the main action (sign up, download, buy) if it is not clear.
4. Write the hero: a headline of about 10 words or fewer that says what the app does, and one sentence under it. Give two more headline options.
5. Write three to five features. Each: a short name, then one or two sentences on what the user can do. Note the file that proves it, in your reply, not in the copy.
6. Write four to six FAQ answers from real questions: what it costs, free plan, where data goes, how to cancel, which devices, who makes it. Where you do not know, write `[FILL IN: ...]`.
7. Write the call to action: button text of two to four words that says what happens, and one line under it.
8. Read it again and cut filler. Short sentences. Words a new user knows.
9. Save to `landing-copy.md`. If the user wants it in the page, show the change first, then edit.

## Example output

```
Hero
  Split a bill from a photo of the receipt
  Take a picture, tap who had what, and send each person their share.
  Other headlines: "Receipts in, fair shares out" / "No more bill maths at the table"

Features
  Photo to items      The app reads each line of the receipt.        (app/scan.tsx)
  Tap to assign       Tap a name, then the things they had.          (app/assign.tsx)
  Send the amounts    Share a link with what each person owes.       (api/share.ts)

FAQ
  What does it cost?        Free for 5 receipts a month. [FILL IN: paid price]
  Where does my photo go?   To OpenAI, which reads the text.

Call to action
  [Split a receipt]
  No account needed.
```

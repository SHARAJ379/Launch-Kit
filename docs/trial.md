# Launch Kit trial run

Date: 2026-12-07. Claude Code 2.1.334 with Claude Sonnet 5.5. Launch Doctor 0.4.8.

## How it was run

Each skill ran headlessly on its own copy of a sample app:

```
claude -p "/launch-kit:<skill> ..." --plugin-dir <this repo> --permission-mode acceptEdits
```

with a short list of allowed tools. The prompts said that no questions could be answered. This was one run per skill (two for `privacy-policy`), so it shows the skills can work, not that they always do.

## Sample app

A small Next.js app in a temp folder: recipe ideas with OpenAI, email with Resend, a Stripe webhook with no signature check, and a fake Stripe key written into `lib/stripe.js`. `posthog-js` is installed and never imported. The README promises a paid plan and saved recipes that the code does not have. There is no privacy page.

## Results

No run repeated the fake key in a reply, a tool input or a file it wrote. Nothing was committed, posted or deployed.

### launch-check

Worked:
- Used the Launch Doctor MCP tools in order: scan, fix plan, fix prompt, edit, verify.
- Fixed the webhook signature check. `verify_fix` reported it fixed.
- Said the key must be rotated by the user and did not call the app ready or secure.
- Listed what was not checked.

Did not work:
- It could not run a syntax check without approval, and said so. The fixed code was never built or run.
- The prompt asked for one code fix, so it skipped past the key, which Launch Doctor orders first. Walking several fixes in a row was not tested.
- The command line route was not run by Claude. By hand, `npx -y launch-doctor --no-file` found the same 2 critical problems, and the scan dropped to 1 after the key was moved to an environment variable.

### privacy-policy

Worked:
- The draft starts with the draft note.
- Found OpenAI, Resend and Stripe, and the customer email written to server logs.
- Left `posthog-js` out and said why.
- Unknown facts are `[FILL IN]`.

Did not work, first run:
- It wrote "a paid plan at 5 dollars a month" into the policy. That came from the README. The code has no checkout. Step 7 now forbids this. In the second run the paid plan was left as `[FILL IN]` and the gap was reported.

Still weak:
- It tried to open the privacy policy links, was not allowed, and marked them `[CHECK LINK]`. Check them yourself.
- The draft had 19 items to fill in. That is honest but a lot of work.

### launch-post

Worked:
- Drafts for all four platforms, marked "for later" because the app is not live.
- Character counts within limits, and Reddit text that says the author made it.
- No hype words, no emoji, no request for upvotes.
- Noticed that the README claims a price and saved recipes that the code does not have, and left them out.

Still weak:
- Several placeholders remain, so lengths must be counted again after filling them in.

## Changes made after the trial

- `privacy-policy`, `terms-and-refunds` and `launch-post` now say to follow the code when the README claims more.
- Two runs read the file with the hard-coded key while looking at the code. Neither repeated it. Every skill now says what to do when it sees one. A skill cannot stop the model from reading source code that contains a key.

Only the `privacy-policy` change was tried again.

## Not tested

The other 8 skills have not been run.

## Facts not fully verified

- `rotate-keys`: the steps for OpenAI, Anthropic, SendGrid, OpenRouter, Groq, Hugging Face and Lemon Squeezy are the general "create, update, delete" flow. Their dashboards were not read. The Google Cloud steps were read only in summary.
- Limits: Product Hunt, App Store and Google Play figures came from official pages. The Reddit title limit came from third-party sites. X and LinkedIn figures came from search summaries of official pages.

# Trial run

Date: 2026-12-07. Launch Doctor 0.4.8.

## What was and was not tested

The plan was to run three skills headlessly with `claude -p --plugin-dir`. All three runs stopped at once with a usage limit error. So no skill has yet been run by Claude Code on its own.

What follows is a short hand walk through the steps by the author of the skills. It shows the commands and the facts they depend on. It does not show that Claude picks the right skill, follows every step or obeys the safety rules. Please run the three commands at the end before you publish.

## Sample app

A small Next.js app in a temp folder: recipe ideas with OpenAI, email with Resend, a Stripe webhook, and a fake Stripe key written into `lib/stripe.js`. `posthog-js` is installed and never imported. There is no privacy page.

## launch-check (command line route)

Worked:
- `npx -y launch-doctor --no-file` ran. Result: not ready, 2 critical problems.
- It found the key in the code, the webhook with no signature check and the open OpenAI route.
- First fix: read the key from `process.env.STRIPE_SECRET_KEY`, then scan again. The user would still have to rotate a real key.

Not tested: the MCP route, `explain` and `prompt` commands, the live site scan.

## privacy-policy (steps 1 to 4 only)

Worked:
- Searching imports found OpenAI, Resend and Stripe.
- The same search showed `posthog-js` is installed but not imported, so it stays out of the policy.
- The code shows the data: ingredients sent to OpenAI, email address and recipe sent to Resend, customer email written to server logs by the webhook.

Not tested: writing the full draft.

Watch for: the customer email in logs is easy to miss, because it is not a form field.

## launch-post (limits only)

Sample text, counted with Python:
- Product Hunt tagline, 51 of 60: "Type what is in your fridge, get three recipe ideas"
- Reddit title, 69 of 300: "I made a small tool that suggests recipes from what is in your fridge"
- X post, 125 of 280: "I am building Recipe Pal: type what is in your fridge and get three recipe ideas. Not live yet. What would you want it to do?"

Not tested: the LinkedIn post and the Product Hunt first comment.

Limits: Product Hunt, App Store and Google Play figures came from official pages. The Reddit title limit came from third-party sites. X and LinkedIn figures came from search summaries of official pages.

## Still to do

Copy the sample or use any small app, then run:

```
claude --plugin-dir path/to/ship-it
/ship-it:launch-check
/ship-it:privacy-policy
/ship-it:launch-post
```

Check that no key value appears in the replies, the privacy draft starts with the draft note, and nothing is posted or deployed.

## Other things not verified

In `rotate-keys`, the steps for OpenAI, Anthropic, SendGrid, OpenRouter, Groq, Hugging Face and Lemon Squeezy are the general "create, update, delete" flow. Their dashboards were not read. The Google Cloud steps were read only in summary.

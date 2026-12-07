---
name: terms-and-refunds
description: Drafts terms of service and a refund policy that match how the app really charges and works. Use when the user needs terms, a terms of use page, a refund or cancellation policy, or a payment provider or app store asks for one.
---

# Terms and refunds

## When to use

Use this before taking money or letting people create accounts. The result is a draft to take to a qualified person. It is not legal advice.

## Safety

- If you see a key written in the code, never repeat it. Give the file and line, and point to the `rotate-keys` skill.
- Both documents start with this note, and you tell the user the same:
  "Draft, not legal advice. Have it checked by a qualified person before you publish it."
- Never invent a refund window, company name, country, or law. Ask, or write `[FILL IN: ...]`.
- Consumer laws can give buyers rights that a policy cannot remove. Say so. Do not write "no refunds under any circumstances" without that warning.
- Do not change prices, products or settings in a payment dashboard. Do not publish or deploy without a clear yes.

## Steps

1. Read the code to learn how the app works: pricing page, checkout calls, one-time or subscription, free trial, cancel button, user uploads, AI output, team accounts.
2. Say what you found, with file names. If the README names a price or feature that the code does not have, say so, and do not write it into the documents as fact.
3. Ask: who is the seller and in which country; contact email; refund window; what happens on cancel (access until the period ends, or stops now); minimum age; whether you sell through an app store or a merchant of record such as Paddle or Lemon Squeezy. For app store purchases, the store handles refunds, so the policy must say that.
4. Write the terms: the draft note; who we are; what the service does; accounts; acceptable use; payments, renewal and price changes; cancelling; user content and who owns it; AI output may be wrong (only if the app uses AI); changes to the service; ending accounts; no warranty and limit of liability, marked `[CHECK WITH A LAWYER]`; governing law `[FILL IN]`; contact.
5. Write the refund policy: the draft note; what can be refunded; how long; how to ask; how long it takes; how to cancel; rights under local law still apply.
6. Check the two against the code. If the policy says "cancel any time in settings" and there is no cancel button, tell the user. Offer to add a link to the provider's billing portal.
7. Check the two against each other and the privacy policy: same name, same email, same prices.
8. Save as `TERMS.md` and `REFUNDS.md`, or as `/terms` and `/refunds` pages. Do not overwrite existing documents; write `.draft.md` files instead.
9. End with the `[FILL IN]` list and the reminder to have both checked.

## Example output

```
Found: monthly subscription through Stripe Checkout (app/api/checkout/route.ts).
No cancel button or billing portal link. Users cannot cancel by themselves.

REFUNDS.md (start):

> Draft, not legal advice. Have it checked by a qualified person before you publish it.

# Refund policy
You can ask for a refund within [FILL IN: number] days of a payment.
Email [FILL IN: email] from the address on your account.
To cancel, [FILL IN: how]. You keep access until the end of the month you paid for.
Your rights under the law where you live still apply.

Fix before publishing: add a cancel option. Want me to add the Stripe billing portal?
```

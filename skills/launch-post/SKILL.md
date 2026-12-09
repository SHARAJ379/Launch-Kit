---
name: launch-post
description: Writes honest launch posts for Product Hunt, Reddit, X and LinkedIn that fit each platform's limits and rules, without hype words. Use when the user wants to announce a launch, write a Product Hunt listing, share a project on Reddit or post about it on social media. It drafts only and never posts.
---

# Launch post

## When to use

Use this when the app is live or has a date, and people can try it.

## Safety

- If you see a key written in the code, never repeat it. Give the file and line, and point to the `rotate-keys` skill.
- Draft only. Never post, schedule or send anything. The user posts.
- Only claims that are true. No invented user numbers, reviews or time saved.
- No hype words: revolutionary, game-changing, seamless, effortless, powerful, supercharge, unlock, ultimate, best-in-class. No emoji.
- Never ask for upvotes, never suggest fake accounts, paid votes or vote swaps.
- Never call the app "secure".

## Platform limits and rules

| Platform | Limits | Rules |
|---|---|---|
| Product Hunt | name 40, tagline 60, description 500, first comment 5,000 | Ask for feedback, never for upvotes. |
| Reddit | title 300 (unverified, from third-party summaries) | Each subreddit has its own self-promotion rules. Read them first. Say you made it. |
| X | 280 per post on a standard account; every link counts as 23 (unverified, from third-party summaries) | One link. |
| LinkedIn | 3,000 per post (unverified, from third-party summaries) | Put the point in the first two lines; the rest is folded away. |

Limits change. Only the Product Hunt figures were checked against an official page (https://help.producthunt.com). The Reddit, X and LinkedIn figures are unverified: they come from third-party summaries. Tell the user to confirm them on the platform before posting.

## Steps

1. Read the README and code so the posts match what exists. Where the README claims more than the code does, follow the code and tell the user.
2. Ask for what you cannot know: the link, price, why they built it, what feedback they want, and any real numbers. Use `[FILL IN: ...]` until answered.
3. Check the link is the live one. If the app is not live, say the posts are for later.
4. Product Hunt: name, tagline, description, and a first comment from the maker: who they are, the problem, what works now, what is missing, one question.
5. Reddit: a title and a body written like a person, not an advert. Say what it is, that you made it, what is rough, and what you want to hear. Suggest kinds of subreddits to look at and tell the user to read each one's rules. Do not claim a subreddit allows it unless the user checked.
6. X: one post. Offer a short thread of up to three posts if needed.
7. LinkedIn: a few short paragraphs with the story and the link.
8. Count characters with code for every limited field, counting each link as 23 for X. Show the counts. Shorten anything over.
9. Read all posts again and remove hype and anything you cannot prove.
10. Save to `launch-posts.md`. Remind the user to be around to answer replies.

## Example output

```
Product Hunt
  Name (13/40):      Receipt Split
  Tagline (40/60):   Split a bill from a photo of the receipt
  First comment:     Hi, I made this after one too many dinners doing sums.
                     Photo in, tap who had what, share the amounts.
                     It struggles with handwritten receipts.
                     What would make you use it twice?

Reddit
  Title (63/300):    I built a small tool that splits a restaurant bill from a photo

X (post, 119/280 counting the link as 23)
  I made a small tool: take a photo of a receipt, tap who had what,
  send each person their share. [link]

Still to fill in: link, price.
Check each subreddit's rules before posting. I have not posted anything.
```

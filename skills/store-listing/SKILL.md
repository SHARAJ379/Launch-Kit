---
name: store-listing
description: Writes App Store and Google Play listing text (title, subtitle or short description, description, keywords and screenshot captions) for Expo or React Native apps, within each store's limits. Use when the user is preparing a mobile app submission or asks for store text, app keywords or screenshot captions.
---

# Store listing

## When to use

Use this for an Expo or React Native app that is close to submission.

## Safety

- If you see a key written in the code, never repeat it. Give the file and line, and point to the `rotate-keys` skill.
- Only describe features in the app today. Check them in the code.
- No competitor names, trademarks you do not own, fake rankings ("number 1", "best"), prices in titles, or invented reviews.
- Do not submit, upload or publish to a store, and do not run `eas submit`, without a clear yes.
- Do not read signing keys, keystores or store API keys.

## Limits

| Field | App Store | Google Play |
|---|---|---|
| Title | 30 characters | 30 characters |
| Subtitle | 30 characters | none |
| Short description | none | 80 characters |
| Promotional text | 170 characters | none |
| Description | 4,000 characters | 4,000 characters |
| Keywords | 100 characters, commas, no spaces | no field; use words naturally in the description |

Stores change rules. Tell the user to check https://developer.apple.com/app-store/product-page/ and https://support.google.com/googleplay/android-developer/answer/9898842

## Steps

1. Read `app.json` or `app.config.*`, `package.json`, the screens and the README. Confirm it is a mobile app.
2. Note the features, the permissions it asks for (camera, location and so on), logins and purchases.
3. Ask who the app is for and what it is called, if the code does not make it clear.
4. Write the title and the App Store subtitle. Write the Play short description. Do not put emoji or all capitals in titles.
5. Write the description: first two lines say what the app does, then features as a short list, then subscription or purchase facts if there are any.
6. Write App Store keywords: one comma-separated line with no spaces. Do not repeat words from the title or subtitle. No "app" and no competitor names.
7. Write five screenshot captions, each about six words or fewer, in the order a new user meets the screens. Name the screen for each.
8. Count characters for every limited field and show the count. Count with code, not by eye, for example `python -c "print(len('text'))"`. Shorten anything over.
9. List what else the stores will ask for: privacy policy link (`privacy-policy` skill), data safety and privacy answers, age rating, support link, screenshots in the required sizes, and a test account if the app needs login.
10. Save to `store-listing.md`.

## Example output

```
App Store
  Title (13/30):      Receipt Split
  Subtitle (23/30):   Share a bill from a pic
  Keywords (53/100):  divide,dinner,friends,owe,tip,roommates,group,expense

Google Play
  Title (13/30):      Receipt Split
  Short (52/80):      Take a photo of a receipt and share the bill fairly.

Screenshot captions
  1. scan screen     Snap the receipt
  2. assign screen   Tap who had what
  3. totals screen   See each share

Still needed: privacy policy link, data safety answers, test login.
```

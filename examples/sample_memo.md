# Should our app's free trial be 7 days or 30 days? (research memo, 2026-01-20)

Question: will a longer free trial raise the share of installs that become paying users?
Note: this is a format example. The app and its numbers are made up, and the external findings are shown for illustration; open and re-check each source before quoting it.
Our numbers (Example): 500 installs last month, 40% ran the core action once, 1% paid.

## How to read the labels
- Verified: read in the linked source during this session.
- Secondary: repeated in blogs or summaries; no primary data found.
- Inference: my own reasoning.

## Evidence
- A loyalty card with 2 of 10 stamps pre-filled was finished by 34% of customers, against 19% for a plain 8-stamp card needing the same 8 purchases. Nunes and Dreze, Journal of Consumer Research, 2006. Verified.
- No-card free trials: "good" conversion 4-6%, "great" 10-15%, from a survey of 200 products. [Name of benchmark report, publisher], 2026, [link]. Verified.
- In a newspaper field experiment, trial length (2 vs 4 weeks) mattered little; the renewal default mattered more. Stanford GSB summary of Miller, Sahni and Strulov-Shlain. Verified from summary, not peer reviewed.
- Reverse trials are said to lift paid conversion by 10-40%. One practitioner's experience, cited in a vendor blog. Secondary.
- Most of our users need the product about once a month, so a 7-day trial likely ends before their second real use. Inference.

## Estimate
- Moving to a 30-day trial: paid conversion of installs from 1% to 1.2-2% (Example). Confidence: low. Method: our current rate, plus the pre-filled-progress effect scaled down by half because our goal is software use, not purchases.

## Gaps I could not close
- No published trial data for apps priced under 10 dollars a month in our market.
- The reverse-trial lift has no primary source.
- The brief for this memo included the 30-day idea as an example, so the ranking below is not independent of the brief.

## Ranked decision
1. Build the 30-day trial behind a switch, off by default. Turn it on for half of new installs after one week of baseline data. Measure share reaching a second week of use and share paying by day 35.
2. Ship a guided first action now; it targets the 60% who never ran the core action (our own data, Verified from the app's event log).
3. Do not require a card upfront: the newspaper study found auto-renew brought in users who rarely used the product.

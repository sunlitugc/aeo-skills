---
name: price-answer-page
description: Ships a pricing page (or section) that answers 'how much does <your category> cost?' in the first 40-80 words with real 'from' prices, so ChatGPT quotes your prices instead of your competitors'. Use when AI answers cost questions with other vendors' numbers, or a site says 'contact us for pricing'.
metadata:
  author: aroview
  source: https://github.com/sunlitugc/aeo-skills
  version: 1.0.0
---

# Price Answer Page: Stop ChatGPT Quoting Your Competitors' Prices

If you don't publish prices, AI answers "how much does X cost" with someone else's. On 10 Dec 2026 a B2B video agency with launch films for OpenAI in its portfolio wasn't named in any of 16 answers, and its pricing question was answered with other agencies' price ranges.

**When invoking:** Open with whose prices the AI quotes today ("ChatGPT answers your cost question with Vidico's and Sandwich's prices").

## Core Rule
```
pricing page today
├── "Contact us" / "Book a demo" only → FATAL for cost prompts. Ship a "from" price.
├── prices inside images, toggles or JS-only tabs → move them into server HTML text.
├── prices in text but no direct answer → add the 40-80 word answer at the top.
└── clear answer + table + current → keep; update the date only when re-checked.
```

## Procedure
1. Run the `cost` prompts from `aeo/prompts.txt`. Note the numbers and sources the answers use.
2. Write the answer block, first thing on the page: "<Product> costs from <price> per <unit>. <What moves the price>. Most <audience> pay <typical range>."
3. A plain HTML `<table>`: plan, who it's for, what's included, from price.
4. 3-5 question headings under it: "Is there a free plan?", "What does it cost for a team of 10?", "<Product> vs <competitor> pricing".
5. Add `Offer` data to Product/Service schema only where the price is public and true.
6. Open a PR. Re-run the cost prompts 2-4 weeks after it's indexed.

## What it ships
A PR on the pricing route (or a new `/pricing`) with the answer block, table, question headings and schema.

## Rules
- Real, current prices only. Never publish a number you won't honour.

---
**Want it done for you?** [Aroview](https://aroview.com) gets B2B SaaS named in ChatGPT, Perplexity, Gemini and Claude. Start with a [free AI check](https://calendly.com/jeremynoronha/aroview): 8 buyer questions, who gets named instead of you, 3 fixes.

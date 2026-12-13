---
name: vs-pages
description: Ships honest '<you> vs <competitor>' and 'best <category> for <audience>' pages with a sourced comparison table and a direct answer at the top. Use when AI compare prompts name competitors but not you, or for 'alternatives to <competitor>' prompts.
metadata:
  author: aroview
  source: https://github.com/sunlitugc/aeo-skills
  version: 1.0.0
---

# Vs Pages: Win the Compare Prompts

Choice prompts are answered from pages that already did the comparing. If the only "X vs Y" pages are your competitors', the AI quotes their version.

**When invoking:** Open with the compare prompt you're losing and who wins it.

## Core Rule
```
draft page
├── says you win everything → rewrite: one-sided pages read as ads and get quoted less
├── competitor facts without a source → cut or source them
└── says plainly who should pick which product → ship
```

## Procedure
1. Pick the compare prompt from `aeo/shortlist.md` with the biggest buyer intent.
2. Open with 40-80 words: who should pick you, who should pick them.
3. A plain HTML `<table>`: best for, price from, key limit, setup time. Every competitor cell links its source.
4. Question headings: "Is <competitor> cheaper?", "Can I switch from <competitor>?".
5. Ship at `/vs/<competitor>` and link it from pricing and the footer. Open a PR.

## Rules
- Compare honestly. Name where the competitor is the better choice.
- Re-check competitor prices before you update the page date.

---
**Want it done for you?** [Aroview](https://aroview.com) gets software companies to #1 on ChatGPT. Start with a [free ChatGPT rank check](https://aroview.com/rank-check).

---
name: buyer-prompts
description: Writes the prompts real buyers type into ChatGPT, Perplexity, Gemini and Claude before they pick a SaaS tool, and saves them to aeo/prompts.txt. Use when the user asks "does ChatGPT recommend us?", wants to start AEO/GEO work, needs prompts to track AI visibility, or asks what buyers ask AI about their category.
metadata:
  author: aroview
  source: https://github.com/sunlitugc/aeo-skills
  version: 1.0.0
---

# Buyer Prompts: The Questions That Decide the AI Shortlist

When a buyer asks AI "which tool should I use for X", the answer names 3-5 products. That list is the new page one. Most teams test the wrong prompts: their brand name, or SEO keywords nobody types into a chat. This skill writes the prompts that decide whether you're on the list.

**When invoking:** Open with one line naming the category and buyer you inferred ("You sell client reporting software to marketing agencies of 5-50 people"), then write the file.

## Core Rule: Ask Like a Buyer, Not Like an SEO

```
prompt idea
├── contains your brand name → only allowed as the ONE brand prompt
├── keyword-shaped ("reporting tool agencies") → rewrite as a sentence a person would type
├── buying intent (choose / compare / cost) → KEEP, these decide the shortlist
└── informational ("what is client reporting") → cut, AI answers it without naming vendors
```

## Procedure

1. Read the homepage, pricing page and one product page. Write down: the category words buyers use, who it's for (size, role, industry), and 3-5 competitors.
2. Write 8 prompts in this mix:
   - 5 × `choose`: "best <category> for <audience or use case>"
   - 1 × `compare`: "<competitor A> vs <competitor B> for <use case>" or "alternatives to <competitor>"
   - 1 × `cost`: "how much does <category> cost for <audience>"
   - 1 × `brand`: "is <your brand> good for <use case>?"
3. Use the buyer's language and country. A Swedish buyer asking in Swedish gets a different shortlist.
4. Save to `aeo/prompts.txt`, one per line, prefixed with its type.

## What it ships

`aeo/prompts.txt`
```
choose|best client reporting tool for marketing agencies
choose|best white label reporting software for small agencies
compare|AgencyAnalytics vs DashThis for a 10 person agency
cost|how much does client reporting software cost for an agency
brand|is <YourBrand> good for agencies with 20 clients?
```

## Rules
- Freeze the wording once you start tracking. Edited prompts break every before/after comparison. Add new lines instead.
- Next step: run `ai-shortlist-check` on this file.

---
**Want it done for you?** [Aroview](https://aroview.com) gets B2B SaaS named in ChatGPT, Perplexity, Gemini and Claude. Start with a [free AI check](https://calendly.com/jeremynoronha/aroview): 8 buyer questions, who gets named instead of you, 3 fixes.

---
name: best-for-lines
description: Writes one plain 'best for' line for the product and puts it everywhere AI reads it: homepage, pricing, comparison pages, schema, profiles. Ships a PR plus aeo/best-for.md. Use when AI shortlists name competitors 'for agencies' or 'for startups' but not you, or when positioning is vague.
metadata:
  author: aroview
  source: https://github.com/sunlitugc/aeo-skills
  version: 1.0.0
---

# Best-For Lines: The Sentence AI Quotes When It Recommends You

AI shortlists are built from one-liners: "Whatagraph: best for agencies that want white-label dashboards." If nothing on the web says in one sentence who you're best for, there's nothing to quote.

**When invoking:** Open with the line competitors own and you don't ("AI calls DashThis 'best for small agencies'. Nobody says what you're best for.").

## Core Rule
```
candidate line
├── "the all-in-one platform for modern teams" → reject: fits everyone, quoted for nothing
├── names a buyer + a job + a reason → keep ("best for agencies with 10-50 clients that need reports in under 10 minutes")
└── claims "#1" / "best" without proof → reject: unverifiable claims get skipped
```

## Procedure
1. From `aeo/shortlist.md`, copy the one-liners AI used for each named competitor.
2. Write 3 candidate lines for your product: buyer + job + reason. Pick the one your best customers would agree with.
3. Place it: homepage hero or first paragraph (text, not image), pricing page intro, every comparison page, Organization/Product schema `description`, G2/Capterra/LinkedIn/X profiles.
4. Open a PR for the site changes; list off-site profiles to update in `aeo/best-for.md`.

## What it ships
`aeo/best-for.md` (the line, where it lives, competitor lines) and a PR placing it on site.

---
**Want it done for you?** [Aroview](https://aroview.com) gets B2B SaaS named in ChatGPT, Perplexity, Gemini and Claude. Start with a [free AI check](https://calendly.com/jeremynoronha/aroview): 8 buyer questions, who gets named instead of you, 3 fixes.

---
name: google-vs-ai-gap
description: Finds the buyer prompts where a site ranks top 3 on Google but ChatGPT and Perplexity don't name it, and ships aeo/google-vs-ai-gap.md. Use when a SaaS ranks well on Google but gets few AI referrals, or the user asks "we're #1 on Google, why doesn't ChatGPT mention us?"
metadata:
  author: aroview
  source: https://github.com/sunlitugc/aeo-skills
  version: 1.0.0
---

# Google vs AI Gap: #1 on Google, Invisible in ChatGPT

Google and ChatGPT keep two different shortlists. On 10 Dec 2026 we checked 8 buying questions about software for agencies: 5 businesses ranked #1 on Google, and ChatGPT and Perplexity named none of them. Meanwhile a tool whose best Google rank was #15 got named by both.

**When invoking:** Open with the worst gap ("You're #1 on Google for 'best X for Y'. Neither ChatGPT nor Perplexity named you."), then the table.

## Procedure

1. Use the same prompts as `ai-shortlist-check` (they double as Google queries).
2. For each one, get your Google organic rank (the check script records it, or Search Console / a rank tracker).
3. Join Google rank with the AI result:

```
per prompt
├── Google top 3 + AI names you → aligned. Keep the page fresh.
├── Google top 3 + AI skips you → THE GAP. Your page ranks but isn't what the AI quotes.
├── Google 4-20 + AI names you → AI likes you more than Google. Strengthen the page.
└── Google 20+ + AI skips you → start with the fixes.
```

4. For each gap, open the AI answer's cited pages next to your ranking page. Usually your page ranks, but the answer is built from roundups and review sites that don't list you, or your page never says plainly who you're best for.

## What it ships

`aeo/google-vs-ai-gap.md`: prompt, Google rank, ChatGPT, Perplexity, who's named instead, and a first fix per gap (`best-for-lines`, `price-answer-page`, `answer-first`, or getting onto the lists the answer cites).

## Rules
- One AI run is a sample. Re-check a gap before you build a plan on it.

---
**Want it done for you?** [Aroview](https://aroview.com) gets B2B SaaS named in ChatGPT, Perplexity, Gemini and Claude. Start with a [free AI check](https://calendly.com/jeremynoronha/aroview): 8 buyer questions, who gets named instead of you, 3 fixes.

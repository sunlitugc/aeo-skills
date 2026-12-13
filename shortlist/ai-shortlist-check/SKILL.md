---
name: ai-shortlist-check
description: Asks ChatGPT (with web search) and Perplexity your buyer prompts and records who gets named, whether you're on the shortlist, and which pages the answers cite. Ships aeo/shortlist.md. Use for "does ChatGPT recommend us", "who does AI recommend for X", a free AI visibility check, or a baseline before AEO work.
metadata:
  author: aroview
  source: https://github.com/sunlitugc/aeo-skills
  version: 1.0.0
---

# AI Shortlist Check: Are You One of the 3-5 Names?

**When invoking:** Open with the score in one line ("Named in 1 of 8 ChatGPT answers, 2 of 8 on Perplexity"), then the table.

## Two ways to run it

**By hand (free, ~20 min):** ChatGPT with web search on, in a fresh chat, and Perplexity. Paste each prompt from `aeo/prompts.txt`. Record every product named, in order, and every cited URL.

**By API (~$0.25 per 8 prompts, DataForSEO):**
```bash
export DATAFORSEO_LOGIN=... DATAFORSEO_PASSWORD=...
python3 shortlist/ai-shortlist-check/scripts/check.py aeo/prompts.txt \
  --brand "YourBrand,yourbrand.com" --country US --language en --out aeo/raw.json
```
It prints, per prompt: your Google rank, named on ChatGPT, named on Perplexity, and who was named instead. Plus the most-named competitors and most-cited domains.

## Read it

```
result per prompt
├── named on both → you're on the shortlist. Protect it.
├── named on one → the engines disagree. Look at what the other one cites.
├── named on neither, competitor named → you lost this buyer. Top priority.
└── nobody clear → open field. A good page can win it fastest.
```

## What it ships

`aeo/shortlist.md`: date, engines, country; score per engine; the per-prompt table; the 5 most-named competitors; the 10 most-cited domains.

## Rules
- One answer is a sample, not a ranking. Answers change from run to run, so never call a single run a win or a loss. Serious tracking needs repeat runs across engines.
- Every number gets the engine, date, country and sample size next to it.
- Next: `google-vs-ai-gap` if you rank on Google; the fixes in `fixes/` for the prompts you lost.

---
**Want it done for you?** [Aroview](https://aroview.com) gets B2B SaaS named in ChatGPT, Perplexity, Gemini and Claude. Start with a [free AI check](https://calendly.com/jeremynoronha/aroview): 8 buyer questions, who gets named instead of you, 3 fixes.

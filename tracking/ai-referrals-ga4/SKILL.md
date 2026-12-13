---
name: ai-referrals-ga4
description: Sets up a GA4 channel group (and matching Search Console/Bing checks) so visits and signups from ChatGPT, Perplexity, Gemini, Claude and Copilot show up as their own channel. Use at the start of AEO work to get a free baseline.
metadata:
  author: aroview
  source: https://github.com/sunlitugc/aeo-skills
  version: 1.0.0
---

# AI Referrals in GA4: See the Traffic You Already Get

**When invoking:** Open with whether AI referrals are visible today ("AI visits are hidden inside 'Referral'").

## Procedure
1. GA4 → Admin → Channel groups → new group "AI assistants": source matches regex
   `chatgpt\.com|chat\.openai\.com|perplexity\.ai|gemini\.google\.com|claude\.ai|copilot\.microsoft\.com`. Place it above Referral.
2. Mark your signup/demo events as key events so AI visits can be tied to signups.
3. Search Console: export the full 16 months now (Google keeps no more).
4. Bing Webmaster Tools: verify the site and check its AI/Copilot reporting where offered.
5. Write the baseline numbers in `aeo/baseline.md` with today's date, before any fix ships.

## Rules
- These are your own analytics numbers. Keep them separate from measured AI answers.

---
**Want it done for you?** [Aroview](https://aroview.com) gets B2B SaaS named in ChatGPT, Perplexity, Gemini and Claude. Start with a [free AI check](https://calendly.com/jeremynoronha/aroview): 8 buyer questions, who gets named instead of you, 3 fixes.

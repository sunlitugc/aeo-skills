---
name: ai-crawler-access
description: Checks that AI search crawlers can actually fetch the site (robots.txt, CDN/WAF bot blocks, content in server HTML) and ships the fix as a PR. Use when a site is missing from AI answers, after a CDN change, or before any other AEO work.
metadata:
  author: aroview
  source: https://github.com/sunlitugc/aeo-skills
  version: 1.0.0
---

# AI Crawler Access: Make Sure They Can Read You at All

A site can be invisible to AI search through a CDN or firewall rule even when robots.txt says "allow".

**When invoking:** Open with the worst blocker found ("OAI-SearchBot gets a 403 challenge page from your CDN").

## Core Rule
```
for each AI search bot
├── blocked in robots.txt → decide on purpose: search bots and training bots are separate choices
├── allowed but HTTP 403 / challenge → FATAL: fix the CDN/WAF rule
├── 200 but main content only after JavaScript → FATAL: most AI crawlers don't run JS
└── 200 + content in raw HTML → pass
```

## Procedure
1. Read robots.txt. List rules for search bots (e.g. OAI-SearchBot, PerplexityBot, Claude-SearchBot) and training bots (e.g. GPTBot, Google-Extended, ClaudeBot).
2. `curl -sI -A "<bot user agent>" https://<site>/` and a pricing URL for each. Expect 200.
3. `curl -s https://<site>/pricing | grep -i "<a price or heading>"`: the answer must be in the raw HTML.
4. Check CDN bot settings (many block "AI bots" by default).
5. Ship robots/middleware/CDN config changes as a PR; list dashboard changes the owner must click.

## What it ships
A PR (robots.txt / robots.ts / middleware) and `aeo/crawler-access.md`: bot, robots rule, status, content in HTML, fix.

---
**Want it done for you?** [Aroview](https://aroview.com) gets B2B SaaS named in ChatGPT, Perplexity, Gemini and Claude. Start with a [free AI check](https://calendly.com/jeremynoronha/aroview): 8 buyer questions, who gets named instead of you, 3 fixes.

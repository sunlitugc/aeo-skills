<h1 align="center">AEO Skills for Claude Code, Cursor &amp; AI Agents</h1>

<p align="center">
  <strong>14 open-source <code>SKILL.md</code> workflows that get your SaaS on ChatGPT's shortlist. They end in a shipped page or a merged PR, not a screenshot.</strong>
</p>

<p align="center">
  <a href="https://github.com/sunlitugc/aeo-skills/stargazers"><img src="https://img.shields.io/github/stars/sunlitugc/aeo-skills?style=flat-square&logo=github&color=ffc93c" alt="GitHub Stars" /></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/spec-SKILL.md%20(Agent%20Skills)-3a2fe8?style=flat-square" alt="Agent Skills Specification" /></a>
  <a href="https://calendly.com/jeremynoronha/aroview"><img src="https://img.shields.io/badge/free-AI%20check-0e1033?style=flat-square" alt="Free AI check" /></a>
  <a href="#license"><img src="https://img.shields.io/badge/license-MIT-zinc?style=flat-square" alt="MIT License" /></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#all-14-aeo-skills">Skills</a> ·
  <a href="#end-to-end-workflows">Workflows</a> ·
  <a href="#built-by-aroview">Built by Aroview</a> ·
  <a href="#faq">FAQ</a>
</p>

![A buyer asks AI for the best client reporting tool for marketing agencies. ChatGPT and Perplexity name Whatagraph, DashThis and AgencyAnalytics. The #1 Google result isn't named.](assets/aeo-skills-hero.png)

## Why AEO is its own game

When a buyer asks ChatGPT "what's the best tool for X?", the answer names 3-5 products. That list is the new page one, and it's not the same list as Google's.

On 10 Dec 2026 we asked ChatGPT (with web search) and Perplexity 8 buying questions about software for agencies:

- **5** businesses ranked **#1 on Google** for those questions. ChatGPT and Perplexity named **0** of them.
- **15** businesses ranked in Google's top 3. ChatGPT named **2**.
- A tool whose best Google rank was **#15** got named by **both**.

These skills measure the AI shortlist and ship the fixes that get you onto it.

## Install

```bash
# All 14 skills
npx skills add sunlitugc/aeo-skills

# One skill
npx skills add sunlitugc/aeo-skills --skill ai-shortlist-check

# List what's available
npx skills add sunlitugc/aeo-skills --list
```

Each skill is a folder with one `SKILL.md` that follows the [Agent Skills specification](https://agentskills.io). The agent reads only the `name` and `description` at startup and opens the full file when your prompt matches.

| Environment | Where `SKILL.md` lives | Install |
| --- | --- | --- |
| Claude Code | `.claude/skills/` or `~/.claude/skills/` | `npx skills add sunlitugc/aeo-skills -a claude-code` |
| Cursor | `.cursor/skills/` or `.agents/skills/` | `npx skills add sunlitugc/aeo-skills -a cursor` |
| Codex, OpenCode, Windsurf, Cline | `.agents/skills/` | `npx skills add sunlitugc/aeo-skills` |
| ChatGPT, Claude.ai, Perplexity | Paste the Markdown | Copy any `SKILL.md` from this repo |

## What you get

- **A real shortlist check:** your buyer prompts on ChatGPT and Perplexity, who gets named instead of you, and which pages the answers cite. By hand for free, or about $0.25 per 8 prompts with the included DataForSEO script.
- **The Google vs AI gap:** the prompts where you rank on Google but AI skips you. Usually the fastest wins.
- **Fixes you can merge:** a price page AI can quote, one "best for" line everywhere, honest vs pages, a plain entity statement, answer-first rewrites, AI crawler access, schema.
- **Free tracking:** AI referrals as their own GA4 channel, Bing indexing and IndexNow.

## All 14 AEO skills

### Find out where you stand

| Skill | What it ships | Example prompt |
| --- | --- | --- |
| [`buyer-prompts`](shortlist/buyer-prompts/SKILL.md) | `aeo/prompts.txt`: 8 prompts buyers type into AI before they pick a tool (choose, compare, cost, brand) | *"Write `buyer-prompts` for our client reporting tool for agencies"* |
| [`ai-shortlist-check`](shortlist/ai-shortlist-check/SKILL.md) | `aeo/shortlist.md`: named on ChatGPT? on Perplexity? who instead, what got cited. Includes `scripts/check.py` | *"Run `ai-shortlist-check` on aeo/prompts.txt for acme.com"* |
| [`google-vs-ai-gap`](shortlist/google-vs-ai-gap/SKILL.md) | `aeo/google-vs-ai-gap.md`: prompts where you're top 3 on Google but AI doesn't name you, with a first fix each | *"We rank #1 on Google. Run `google-vs-ai-gap` and tell me why ChatGPT skips us"* |
| [`ai-brand-description`](shortlist/ai-brand-description/SKILL.md) | `aeo/brand-description.md`: how AI describes you vs your competitors, with wrong facts traced to their source | *"Run `ai-brand-description` for acme.com vs DashThis"* |

### Ship the fixes

| Skill | What it ships | Example prompt |
| --- | --- | --- |
| [`price-answer-page`](fixes/price-answer-page/SKILL.md) | A PR: pricing page with a 40-80 word "from" answer, a plain table and question headings, so AI quotes your prices, not a competitor's | *"ChatGPT quotes our competitors' prices. Ship a `price-answer-page`"* |
| [`best-for-lines`](fixes/best-for-lines/SKILL.md) | `aeo/best-for.md` + a PR: one "best for <buyer> who <job>" line on homepage, pricing, schema and profiles | *"Write our `best-for-lines` and put them on the site"* |
| [`vs-pages`](fixes/vs-pages/SKILL.md) | A PR: honest `/vs/<competitor>` pages with a sourced table and a direct answer up top | *"Ship `vs-pages` for us vs AgencyAnalytics"* |
| [`entity-statement`](fixes/entity-statement/SKILL.md) | A PR: one plain sentence of what you are, who for, where, the same everywhere | *"AI calls us an analytics platform. Fix our `entity-statement`"* |
| [`answer-first`](fixes/answer-first/SKILL.md) | A PR: the page's answer in the first 40-80 words, question headings, one table | *"Run `answer-first` on /blog/best-reporting-tools"* |
| [`ai-crawler-access`](fixes/ai-crawler-access/SKILL.md) | A PR + `aeo/crawler-access.md`: robots rules, CDN/WAF blocks, content in server HTML, per AI bot | *"Check `ai-crawler-access` for our site and fix what blocks OAI-SearchBot"* |
| [`aeo-schema`](fixes/aeo-schema/SKILL.md) | A PR: Organization with sameAs, SoftwareApplication, Person, FAQPage only where visible | *"Add `aeo-schema` to the homepage and pricing page"* |
| [`llms-txt`](fixes/llms-txt/SKILL.md) | A PR: an honest `/llms.txt` in five minutes (hygiene, not a ranking lever) | *"Write our `llms-txt`"* |

### Track it (free data)

| Skill | What it ships | Example prompt |
| --- | --- | --- |
| [`ai-referrals-ga4`](tracking/ai-referrals-ga4/SKILL.md) | A GA4 "AI assistants" channel group + `aeo/baseline.md` before any fix ships | *"Set up `ai-referrals-ga4` so we can see ChatGPT signups"* |
| [`bing-indexnow`](tracking/bing-indexnow/SKILL.md) | A PR: IndexNow key + deploy hook, and a Bing index check of your key URLs | *"Run `bing-indexnow` for our pricing and vs pages"* |

## End-to-end workflows

1. **Free AI check in 30 minutes.** `buyer-prompts` → `ai-shortlist-check` → `google-vs-ai-gap`.
2. **Win the cost prompts.** `ai-shortlist-check` (cost prompts) → `price-answer-page` → `aeo-schema` → `bing-indexnow`.
3. **Get described right.** `ai-brand-description` → `entity-statement` → `best-for-lines` → `aeo-schema`.
4. **Win the compare prompts.** `ai-shortlist-check` (compare prompts) → `vs-pages` → `answer-first`.
5. **Before anything else.** `ai-crawler-access` → `ai-referrals-ga4`, so you can see what changes.

## Built by Aroview

MIT-licensed and maintained by [Aroview](https://aroview.com), an AEO agency in Stockholm that gets B2B SaaS named when buyers ask ChatGPT, Perplexity, Gemini and Claude which tool to use. Run by [Jeremy Noronha](https://x.com/JeremyNoronha), 10+ years in SEO.

| | What it is |
| --- | --- |
| [Free AI check](https://calendly.com/jeremynoronha/aroview) | We ask ChatGPT and Perplexity 8 questions your buyers ask. One page: who gets named instead of you, which pages the AI cited, 3 fixes. Free. |
| [Aroview](https://aroview.com) | Done-for-you AEO: repeat measurement across ChatGPT, Perplexity, Gemini and Claude, getting you onto the pages AI cites, and the fixes shipped. We only call it a win when it beats normal run-to-run noise. |

## FAQ

### What is AEO?

Answer engine optimization: getting your product named in the answers ChatGPT, Perplexity, Gemini, Claude and Google's AI give when buyers ask what to use. Some call it GEO or LLM SEO.

### Is ranking #1 on Google enough?

No. In our 10 Dec 2026 check, 5 businesses that ranked #1 on Google for agency-software questions were named 0 times by ChatGPT and Perplexity. The AI builds its shortlist from what other pages (roundups, reviews, comparisons) say about you.

### How accurate is one check?

It's a sample. AI answers change from run to run, so one answer is never proof. Use a check to find gaps, not to declare wins.

### Can I use these in ChatGPT or Claude.ai?

Yes. Open any `SKILL.md`, copy it into the chat, and add your site.

### What does the check script cost?

About $0.25 per 8 prompts on ChatGPT, Perplexity and Google through [DataForSEO](https://dataforseo.com) (your own account). The by-hand version is free.

## License

MIT © [Aroview](https://aroview.com)

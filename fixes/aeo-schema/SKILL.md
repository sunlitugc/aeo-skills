---
name: aeo-schema
description: Ships the structured data that helps AI identify a company and what it sells: Organization with sameAs, Product/SoftwareApplication, Person, Article, and FAQPage only where FAQs are visible. Use when auditing or adding schema for AI search.
metadata:
  author: aroview
  source: https://github.com/sunlitugc/aeo-skills
  version: 1.0.0
---

# AEO Schema: An Unambiguous Record of Who You Are

**When invoking:** Open with the biggest schema gap ("No Organization node, so nothing ties your site to your LinkedIn, G2 and X").

## Procedure
1. Homepage: one Organization node with name, url, logo, `description` (= your entity statement), `sameAs` to real profiles. One `@id`, emitted once.
2. Product pages: SoftwareApplication or Product with name, description, category, offers only if the price is public.
3. Founder/author pages: Person with name, jobTitle, sameAs. Articles link to them as author.
4. FAQPage only where the same Q&A is visible on the page, word for word. Omit rather than mismatch.
5. Validate (Rich Results Test, validator.schema.org) and confirm the JSON-LD is in the raw HTML.
6. Open a PR.

## Rules
- Schema states only facts the page states. No fake reviews or ratings.

---
**Want it done for you?** [Aroview](https://aroview.com) gets B2B SaaS named in ChatGPT, Perplexity, Gemini and Claude. Start with a [free AI check](https://calendly.com/jeremynoronha/aroview): 8 buyer questions, who gets named instead of you, 3 fixes.

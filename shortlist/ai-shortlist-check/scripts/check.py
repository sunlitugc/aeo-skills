#!/usr/bin/env python3
"""AEO check: ask ChatGPT (web search), Perplexity and Google the same buyer questions via DataForSEO.

Usage:
  export DATAFORSEO_LOGIN=... DATAFORSEO_PASSWORD=...
  python3 check.py questions.txt --brand "Acme,acme.com" [--country US] [--language en] [--location "United States"] [--out results.json]

questions.txt: one question per line, optional "type|" prefix (choose|compare|cost|brand).
Cost: roughly $0.03 per question for all three engines (DataForSEO list prices, Dec 2026).
"""
import argparse, base64, collections, json, os, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

API = "https://api.dataforseo.com/v3/"


def call(auth, path, task):
    req = urllib.request.Request(API + path, data=json.dumps([task]).encode(),
                                 headers={"Authorization": "Basic " + auth, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        t = json.load(r)["tasks"][0]
    if t.get("status_code") != 20000:
        return {"error": t.get("status_message"), "cost": t.get("cost", 0)}
    return {"result": t["result"][0], "cost": t.get("cost", 0)}


def answer(res):
    text, urls = [], []
    for it in (res.get("result") or {}).get("items") or []:
        for sec in it.get("sections") or []:
            text.append(sec.get("text") or "")
            urls += [a.get("url") for a in sec.get("annotations") or [] if a.get("url")]
    return "\n".join(text), urls


def named(text):
    skip = r"\b(best|why|price|cost|pros|cons|note|tip|option|summary|bottom line|quick|considering|searching|for most|rule of thumb)\b"
    out = []
    for b in re.findall(r"\*\*([^*\n]{2,40})\*\*", text):
        b = b.strip(" .:")
        if not re.search(skip, b, re.I) and b not in out:
            out.append(b)
    return out


def host(u):
    h = re.sub(r"^https?://", "", u or "").split("/")[0].lower()
    return h[4:] if h.startswith("www.") else h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("questions")
    ap.add_argument("--brand", required=True, help="comma-separated names and domain, e.g. 'Acme,Acme App,acme.com'")
    ap.add_argument("--country", default="US")
    ap.add_argument("--language", default="en")
    ap.add_argument("--location", default="United States", help="Google location name")
    ap.add_argument("--out", default="results.json")
    a = ap.parse_args()
    try:
        auth = base64.b64encode(f"{os.environ['DATAFORSEO_LOGIN']}:{os.environ['DATAFORSEO_PASSWORD']}".encode()).decode()
    except KeyError:
        sys.exit("Set DATAFORSEO_LOGIN and DATAFORSEO_PASSWORD")
    terms = [t.strip().lower() for t in a.brand.split(",") if t.strip()]
    domain = next((t for t in terms if "." in t), None)
    qs = [l.split("|", 1)[-1].strip() for l in open(a.questions) if l.strip() and not l.startswith("#")]
    sysmsg = f"Answer directly in locale {a.language}-{a.country}."
    jobs = []
    for q in qs:
        jobs.append((q, "google", "serp/google/organic/live/advanced", {"keyword": q, "location_name": a.location, "language_code": a.language, "depth": 20}))
        jobs.append((q, "chatgpt", "ai_optimization/chat_gpt/llm_responses/live", {"user_prompt": q, "model_name": "gpt-6-luna", "web_search": True, "web_search_country_iso_code": a.country, "system_message": sysmsg, "max_output_tokens": 2048}))
        jobs.append((q, "perplexity", "ai_optimization/perplexity/llm_responses/live", {"user_prompt": q, "model_name": "sonar", "web_search_country_iso_code": a.country, "system_message": sysmsg, "max_output_tokens": 2048}))
    raw = collections.defaultdict(dict)
    with ThreadPoolExecutor(6) as ex:
        for (q, eng, _, _), res in zip(jobs, ex.map(lambda j: call(auth, j[2], j[3]), jobs)):
            raw[q][eng] = res
    json.dump(raw, open(a.out, "w"), indent=1)

    cost = sum(r.get("cost", 0) for v in raw.values() for r in v.values())
    score = collections.Counter(); winners = collections.Counter(); cited = collections.Counter()
    print(f"{'question':55} {'Google':>6} {'ChatGPT':>8} {'Perplx':>7}  named instead")
    for q in qs:
        g = raw[q].get("google", {}).get("result") or {}
        rank = next((it.get("rank_group") for it in g.get("items") or [] if it.get("type") == "organic" and domain
                     and host((it.get("breadcrumb") or it.get("url") or "").split(" ")[0]).endswith(domain)), None)
        row, others = {}, []
        for eng in ("chatgpt", "perplexity"):
            text, urls = answer(raw[q].get(eng, {}))
            hit = any(t in text.lower() for t in terms) or any(domain and host(u).endswith(domain) for u in urls)
            row[eng] = "yes" if hit else "-"
            score[eng] += hit
            for n in named(text):
                if not any(t in n.lower() for t in terms):
                    winners[n] += 1; others.append(n)
            for u in urls:
                cited[host(u)] += 1
        print(f"{q[:55]:55} {str(rank or '-'):>6} {row['chatgpt']:>8} {row['perplexity']:>7}  {', '.join(dict.fromkeys(others))[:70]}")
    n = len(qs)
    print(f"\nNamed: ChatGPT {score['chatgpt']}/{n}, Perplexity {score['perplexity']}/{n}  (one run each: a sample, not a ranking)")
    print("Named most instead:", ", ".join(f"{k} ({v})" for k, v in winners.most_common(8)))
    print("Most-cited domains:", ", ".join(f"{k} ({v})" for k, v in cited.most_common(10)))
    print(f"Cost: ${cost:.2f}. Raw answers: {a.out}")


if __name__ == "__main__":
    main()

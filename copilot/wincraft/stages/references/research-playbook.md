<!-- Wincraft v0.4.0 · Created 2026-11-26 13:26 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License -->
# Research playbook

How to research a riskiest assumption from public sources. Aim for 3 to 8 good sources per assumption, not 30 weak ones. Stop when more searching wouldn't change the confidence rating.

## Where to look, by risk

| Risk | Question | Look for | Where |
|---|---|---|---|
| **Value: is it real?** | Do people actually have this problem? | People describing it in their own words; workarounds; complaints about current tools; "is there a tool that…" posts | Reddit and niche forums, Stack Exchange, Hacker News, Quora; app store reviews; G2, Capterra, Trustpilot reviews of competitors; competitor community forums and feature-request boards; YouTube comments on tutorials |
| **Value: is it painful?** | Does it cost them time, money, or risk? | Frequency, severity, money spent on workarounds, "I'd pay for…" | Same as above, plus job postings that hire people to do the workaround, freelance marketplaces offering it as a service |
| **Value: how big?** | How many people or companies? | Counts of the target segment, growth trends | Government statistics (census, labor, trade data), industry associations, public summaries of analyst reports, public company filings, search-interest trends |
| **Viability: will they pay?** | What do they pay today? | Competitor pricing, pricing models, free alternatives, complaints about price | Competitor pricing pages, product directories, review sites mentioning price, public pricing discussions |
| **Viability: can we win?** | Who else solves this, and how well? | Competitors, their positioning, gaps users complain about, recent funding or shutdowns | Competitor sites, product directories (Product Hunt etc.), funding news, review comparisons, "alternatives to X" articles |
| **Viability: any blockers?** | Legal, regulatory, platform, or partner constraints | Regulations, platform rules, licensing | Regulator sites, platform policies (app stores, payment providers, marketplaces), official guidance |
| **Feasibility** | Can it be built with what exists? | APIs, libraries, data sources, technical precedent | Official docs, open-source projects, engineering blogs; and the project's own codebase |
| **Usability** | Will people manage to use it? | Patterns that work in similar products; known usability problems | Competitor UX, published UX research (e.g., Nielsen Norman Group), design pattern libraries |

## Search technique

- **Search for the problem, not the solution.** "losing track of auction end times" finds pain; "auction reminder app" finds competitors. You need both, separately.
- **Use the customer's words.** After the first few results, reuse the phrases real people use.
- **Look for disconfirming evidence too.** Search for "X is fine", "don't need X", or why a competitor shut down. Report it.
- **Prefer recent sources.** Note the date; anything older than ~3 years is flagged as possibly outdated.
- **Independent sources count more.** Five posts from one thread is one source.
- **Open the page before citing it.** Search results often show only titles. Fetch the page and check it says what you claim.
- **Weigh who's talking.** Vendor posts, sponsored content, and tools pitching their own product are biased: label them "(vendor claim)" and never let them carry an assumption alone.
- **Dates.** Many forums show only relative dates ("3 months ago"). Record them as "~3 months before found" with the date found, or "date not shown".
- **SEC-01:** generic terms only. Nothing confidential in any query.

## Recording findings

Each finding in `discovery.md` §3:

```
- <What it shows, in one sentence> · **External signal** · [<Source title>](<url>) (<publisher>, <date published if known>; found <YYYY-MM-DD>)
```

For counts or sizes, show the method:

```
- ~120k–180k small online sellers in the US · **External signal** · method: <source A> reports 150k registered sellers in 2025; <source B> estimates 20% churn; range reflects both · confidence Medium
```

Market sizes are always ranges with their method (INT-06). Never produce a "TAM" figure without a traceable basis.

## Rating confidence from external signal alone

| Pattern | Rating |
|---|---|
| Many independent, recent sources describe the same problem in similar words, with signs of pain (workarounds, money spent) | Medium (the most external signal can reach) |
| A few sources, or old ones, or mixed signals | Low |
| Nothing found after a fair search | Low, with "Nothing found" recorded |
| Strong disconfirming evidence | Low, and say so at the top of the gate summary |

Only customer evidence moves an assumption to High.

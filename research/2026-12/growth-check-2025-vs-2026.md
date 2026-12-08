# UAGC growth check: 2025 report baselines vs. December 2026

As of Dec 8, 2026. Sources: the 2025 reports in UAGC-Strategic-Intelligence, Semrush (US database, monthly snapshots), and Contentsquare (project 39856, Sep 7 – Dec 7, 2026). Search Console couldn't be checked: the Google account in the browser doesn't have access to the uagc.edu property.

## Headline

Organic search didn't grow. It shrank. Semrush estimates uagc.edu's US organic traffic fell 54% between July 2025, when the audit was written, and November 2026 (335K to 156K a month). Ranking keywords fell 72% (140K to 40K). Peers did better over the same period: SNHU held flat on traffic (+0.2%) and Purdue Global fell 24%, so the market and AI Overviews explain part of this, but not all of it. The program pages (/online-degrees/) held steady on traffic (6.4K to 6.9K a month) while their keyword count halved. None of the generic head terms the audit targeted ("online degrees", "online master's degrees", "online bachelor's degrees", "business degree online") rank in the top 100 now.

The audit's CTR and click goals can't be scored yet, because they need Search Console. Its baseline numbers also don't match the Search Console export saved next to it (details below).

On-site behavior and lead conversion look better than the 2025 baselines. They come from a different tool, though, so treat them as directional only.

## 1. Search goals from seo-cro-audit-uagc.html and the 2025 roadmap

| Metric | 2025 baseline | Goal | Now | Status | Comparable? |
|---|---|---|---|---|---|
| Annual impressions | 45.7M (GSC, "2024") | Grow (discovery target 15M+) | Not measured | Unknown | Needs GSC |
| Annual clicks | 25.8K (2.15K/mo) | 15–25K/mo by month 12 | Not measured | Unknown | Needs GSC |
| Overall CTR | 0.056% | 0.5% by 90 days, 1% by 6 months, 1.5–2% by 12 months | Not measured | Unknown | Needs GSC |
| Masters page avg position | 11.61 (GSC) | 7 | "online master's degree(s)" not in top 100. Best masters term: "online masters degree psychology" at #34 | Worse | Partly: GSC average vs Semrush single-keyword rank |
| "online degrees" (18K/mo searches) | Position 60+ | Page 1 | Not in top 100 | Worse | Partly: same caveat |
| Bachelor's page | Avg position 9.43, CTR 0.09% | Higher | "ba programs online" #37, "university degree ba" #25 | Worse for generic terms | Partly |
| Business page CTR | 0.01% (473 clicks / 4.32M impressions) | 0.5% | Not measured. "business degree online" not in top 100 | Unknown | Needs GSC |
| Brand-term CTR ("uagc") | 0.14% | 2% | "uagc" ranks #1 (myuagc portal) and #2 (/online-degrees) | Ranking is fine; CTR unknown | Needs GSC |
| Organic traffic | — | +20–35% | Semrush: −54% sitewide (Jul 2025 → Nov 2026); /online-degrees/ +8% | Missed sitewide; flat on program pages | Yes: Semrush vs Semrush |

### The baseline itself is inconsistent

The GSC export in the repo (Dates.csv, filtered to pages containing /online-degrees/, Jul 12 2024 – Jul 11 2025) shows **56,239 clicks, 28.25M impressions and a 0.20% CTR**, which is about 4.7K clicks a month. The report's 25.8K clicks, 45.7M impressions and 0.056% CTR come from a different scope that isn't documented. The goal also doesn't add up: at 3.8M impressions a month, a 1.5–2% CTR would mean 57–76K clicks a month, not 15–25K. The rewrite should set one documented GSC baseline (property, filter and date range) and restate the goals from it.

The reputation report (updated Jan 2026) quotes GSC at 47K clicks and 9.6M impressions for 28 days, a 0.49% CTR. That is probably sitewide, including the student portal and branded traffic, so it isn't comparable to the 2025 baseline either. If it is right, though, sitewide clicks were well above the audit's 2.15K a month by early 2026.

## 2. Semrush trend (US, monthly)

| Metric | Jul 2024 | Jul 2025 (audit) | Apr 2026 (peak) | Nov 2026 | Change Jul 2025 → Nov 2026 |
|---|---|---|---|---|---|
| Organic traffic (est.) | 387K | 335K | 292K | 156K | −54% |
| Ranking keywords | 118K | 140K | 81K | 40K | −72% |
| Keywords in positions 1–3 | 4,758 | 4,968 | 3,925 | 2,314 | −53% |
| Keywords in positions 4–10 | 8,189 | 10,395 | 8,659 | 4,256 | −59% |
| Keywords with an AI Overview | 0 | 83K (59%) | 56K | 37K (93%) | Most remaining keywords now show an AI Overview |
| Semrush rank (lower is better) | 6,813 | 7,305 | 8,227 | 13,336 | Worse |
| Paid keywords | 539 | 153 | 113 | 11 | Paid search almost gone |

**/online-degrees/ subfolder**

| Metric | Jul 2025 | Nov 2026 | Change |
|---|---|---|---|
| Keywords | 10,781 | 5,078 | −53% |
| Positions 1–3 | 253 | 130 | −49% |
| Positions 4–10 | 460 | 273 | −41% |
| Traffic (est.) | 6,390 | 6,884 | +8% (monthly swings from 4.1K to 12.2K) |

**Peers, Jul 2025 → Nov 2026**

| Site | Traffic | Keywords |
|---|---|---|
| uagc.edu | −54% | −72% |
| snhu.edu | +0.2% (2.17M → 2.18M) | −49% |
| purdueglobal.edu | −24% (560K → 428K) | −34% |

The biggest drops came in Dec 2025 (−38% traffic month over month) and May 2026 (−29%). Those dates are worth checking against site releases, migrations or program-page changes.

Most of UAGC's remaining organic traffic is the student portal (myuagc), the writing center, and a handful of blog posts ("phd vs doctorate", "love languages"). These are not prospective-student pages.

## 3. On-site and conversion (Contentsquare, Sep 7 – Dec 7, 2026)

| Metric | 2025 baseline (source) | Target | Now (Contentsquare) | Comparable? |
|---|---|---|---|---|
| Visits | GA4 Jan 2026: 941K sessions/mo | — | 922.5K over 92 days (~300K/mo) | No: different tool and session rules, and possibly partial tagging |
| Pages per session | 2.9 (GA4) | 3.8 | 3.68 | Directional only |
| Avg session duration | 3.1 min (GA4) | 4.2 min | 5.3 min | Directional only |
| Bounce rate | — | — | 32.0% | New baseline |
| RFI conversion | 4.8% (baseline report) or 6.2% (success-metrics doc) | 6.5–8.5% | 7.2% of visits viewed the RFI thank-you page (66.5K) | Directional only: page views, not unique leads |
| Mobile share of traffic | 85% | — | 55% (mobile 510K, desktop 391K) | Directional only |
| Device conversion | Desktop converted 17.6% better | — | Mobile 10.9% vs desktop 2.5% | Reversed. Desktop probably includes student and portal visits |

## 4. Other 2025 numbers not re-measured

- **Core Web Vitals:** In Jul 2025, 34 of 1,114 mobile URLs were "good" (the report says 8.5%; the goal was 50%+). Re-check in GSC's Core Web Vitals report or PageSpeed Insights.
- **Reputation and outcomes:** enrollment, graduation rate, retention, review scores and the Reddit sentiment split are not search metrics, and the reports already contradict each other. For example, enrollment appears as 51K, 23K and 19.9K active. Refresh these from Student Facts or IPEDS, not from search tools.
- **Attribution and UTM targets** (UTM capture 78% → 92%, cross-device attribution 72% → 88%) need GA4 or the lead system.

## 5. Search Console and lead data from the weblayout repo (added after first draft)

These numbers come from the brainstorming-weblayout repo, as summarized in [weblayout-project-map.md](weblayout-project-map.md). That repo has no data after April 2026.

- **GSC, whole uagc.edu domain, Apr 8 2025 – Apr 8 2026:** 1.73M clicks, 165.8M impressions, 1.04% CTR, average position 15.0. This covers the whole site, including the student portal, so it is a different scope from the audit's 0.056%. Don't present the move from 0.056% to 1.04% as growth.
- **GSC clicks, Apr–Oct 2025 vs Oct 2025–Apr 2026:** homepage −41.6%, Writing Center −31.8%, management blog −49.7%. This matches the Semrush drop starting in Dec 2025.
- **Leads, Oct 2025 – Mar 2026 vs Apr – Sep 2025:** undergraduate leads −45% (149K) and enrollments −32% (2,629). Graduate leads −13% (26.5K) and enrollments −30% (698).
- **Implication:** Semrush, GSC and the lead data all point the same way. Organic visibility and lead volume fell from late 2025. The higher RFI rate in Contentsquare (section 3) more likely reflects fewer, higher-intent visitors than real growth.

## What's directly comparable

- **Comparable:** Semrush then vs. Semrush now, for traffic, keywords, positions and peers.
- **Not comparable without a same-scope GSC export:** every CTR, click and impression goal in the audit. The whole-site 1.04% CTR is a different scope.
- **Directional only:** Contentsquare engagement and conversion vs. GA4-based 2025 baselines.

## To close the gaps

Export GSC Performance data for the last 16 months twice: once for the whole site and once filtered to /online-degrees/. Then re-score the CTR and click goals against Dates.csv, which uses the same filter.

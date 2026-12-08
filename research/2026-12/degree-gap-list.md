---
title: UAGC degree catalog gap list
checked: 2026-12-08
---

# UAGC degree catalog gap list (Dec 8, 2026)

**Sources used**
- Live uagc.edu, checked in a browser on Dec 8, 2026: the bachelor's, master's and doctoral listing pages, plus about 25 program URLs tested one by one.
- UAGC press releases (six programs relaunched Nov 10, 2025; MPS Leadership Apr 28, 2026; DPS Apr 7, 2026) and the 2026–27 catalog addendum and supplements.
- `brainstorming-weblayout`: `prototypes/src/lib/program-data.ts`, `rfi-form-data.ts`, `organic-online-degrees-data.ts`, `data/lightcast-embed-codes.csv` and `data/lead-funnel/program_data.json`.
- `UAGC-Strategic-Intelligence`: the 2025 roadmap, the priority list, the 2026 PDF, and `Pages.csv` (GSC page clicks, Jul 2024 to Jul 2025).

This builds on `weblayout-project-map.md` §4 and doesn't repeat it.

## 1. Headline

1. **The strategy docs have no program-level plan.** The 2025 roadmap and priority list name only a few programs in passing: MBA, Nursing (its CTR is cited as a model), Psychology, Criminal Justice, Cyber, MPH and military. The 2026 PDF has one generic "content hub" line ("What can I do with an X degree", "X vs Y"). It says new programs get reviewed "as they become available" but lists none. So **all 57 current programs lack a content plan**, and so do the 10 programs launched or renamed since summer 2025.
2. **The live catalog matches the prototype's 57.** The live site shows 4 associate, 33 bachelor's, 19 master's and 1 doctoral program, plus the Post-Bacc Teaching Certificate. The listing pages still say "29 degree programs" (bachelor's) and "17 degree programs" (master's). Those counts are stale on uagc.edu itself.
3. **Doctoral is now DPS only.** /online-degrees/doctoral lists only the Doctor of Professional Studies in Organizational Leadership, with four specializations and the next start on Jan 12, 2027. Every PhD and the PsyD is gone. Content built on "PhD" (the PhD vs doctorate post is the top blog page, with 5,042 clicks and 714K impressions) now points to programs UAGC no longer offers.

## 2. Program changes since the strategy docs (summer 2025)

| Program | Change | Date | Lead data (Oct 2025–Mar 2026) |
|---|---|---|---|
| BA Business Economics | Relaunched | Classes Jan 6, 2026 | 838 leads, 11 enrollments |
| BA Communication Studies | Relaunched | Jan 6, 2026 | 604 / 11 |
| BA Health and Wellness | Relaunched | Jan 6, 2026 | 3,095 / 31 |
| BA Social Science → **BA Applied Social Science** | Relaunched, then renamed | Jan 2026; renamed Nov 2026 | 296 / 5 |
| BA Supply Chain Management | Relaunched | Jan 6, 2026 | 746 / 33 (best conversion of the new programs) |
| MA Teaching and Learning with Technology | Relaunched | Jan 6, 2026 | 277 / 1 |
| **DPS Organizational Leadership** | New | Starts Jul 7, 2026 | Not in the data yet |
| **MPS Leadership** | New | Starts Jul 7, 2026 | Not in the data yet |
| **MPS Community Health** | New, replaces the MPH | Nov 2026 | MPH had 1,337 / 26 |
| BA Psychology → **BA Applied Psychology** | Renamed | Nov 2026 | 8,571 / 146 (4th-largest undergrad program) |
| BA Liberal Arts → **BA Applied Liberal Arts** | Renamed | Nov 2026 | 2,212 / 27 |
| BA Business Leadership → **BA Leadership** | Renamed | Nov 2026 | 3,276 / 71 |
| BA Sociology | Retired | Nov 2026 | 1,519 / 28 (still drawing leads) |
| Master of Public Health | Retired (see MPS above) | Nov 2026 | — |
| PhD Ed, PhD Human Services, PhD ODL, PsyD, MSN | Gone from the live catalog | By 2026 | 22–25 leads each |

## 3. Live URL problems (checked Dec 8)

| Old or used URL | What it does now | 2024–25 GSC clicks | Fix |
|---|---|---|---|
| /masters/public-health | **403** | 493 (0.85% CTR) | 301 to /masters/community-health |
| /bachelors/sociology | Redirects to /sociology-archived, which returns **403** | 211 | 301 to /bachelors/social-science (Applied Social Science) |
| /bachelors/psychology | 200, serves Applied Psychology | 758 + 164 (-v2) | OK. Update title and meta for "applied psychology" queries |
| /bachelors/liberal-arts, /social-science, /business-leadership | 200, serve the renamed programs | 430 / – / 445 | OK. The slugs keep their equity |
| /bachelors/criminal-justice | 200 | 344 | OK |

**Wrong hrefs in `program-data.ts`** (the Program Explorer links to these):

| Program | Prototype href | Live result | Correct URL |
|---|---|---|---|
| BS Nursing | /bachelors/nursing-rn-bsn | 404 | /bachelors/nursing |
| BA Homeland Security & EM | /bachelors/homeland-security | 404 | /bachelors/homeland-security-emergency-management |
| MBA | /masters/mba | 404 | /masters/business-administration |
| MISM | /masters/information-systems | 404 | /masters/information-systems-management |
| MPS Community Health | /masters/public-health | 403 | /masters/community-health |
| Master of Accountancy | /masters/accounting-v2 | Redirects | /masters/accounting |
| BA Social & Criminal Justice | /bachelors/social-criminal-justice | Redirects | /bachelors/criminal-justice |

**Other stale data in the prototype**
- MPS Community Health shows "42 credits, ~21 months". That matches the old MPH and needs checking against the new program page.
- `rfi-form-data.ts` still offers "Master of Public Health".
- `organic-online-degrees-data.ts` and `design-system/pages/online-degrees-hub.md` still say "BA in Business Leadership".
- The Lightcast CSV has no embeds for Communication Studies, Health and Wellness, MATLT, MPS Leadership, MPS Community Health, DPS or the "Applied" names. It still has PhD ×3, PsyD, MSN, Sociology and MPH.
- Post-Bacc Teaching Certificate isn't in `program-data.ts`, but it's live and had 490 clicks at 1.35% CTR, among the best CTRs of any program page.

## 4. Suggested content per gap

Priority is set by lead volume, organic traffic at risk and how new the program is.

**P1: fix now (traffic or leads at risk)**
- **MPS Community Health:** set the 301 from the MPH URL. Write "MPH vs MPS in Community Health" (this captures MPH searchers honestly; the old MPH wasn't CEPH-accredited), plus "What can you do with a community health master's" and "Community health worker to manager career path".
- **BA Applied Psychology (largest renamed program):** "Applied psychology vs psychology degree", "What can you do with an applied psychology degree", then a path into the MA Psychology. Add the missing career and salary rows.
- **DPS Organizational Leadership:** refresh the PhD vs doctorate post so it leads to the DPS. Write "DPS vs PhD vs EdD", "What is a Doctor of Professional Studies", and one page per specialization (Organizational Effectiveness, Education Innovation, Performance Psychology, Human Services Leadership). Update the blog doctoral list, which still shows EdD and PhD.
- **BA Sociology (retired):** set the 301. Rewrite or redirect any sociology "what can I do" posts toward Applied Social Science and Applied Behavioral Science.

**P2: new programs with no content at all**
- **MPS Leadership:** "MPS vs MBA vs MA Org Management". Lean on the "AI-ready leadership" angle from the page copy.
- **BA Leadership:** "Leadership vs business administration degree". Explain the name change.
- **BA Supply Chain Management** (best conversion of the relaunches): "What can you do with a supply chain degree", "Supply chain vs operations management".
- **BA Health and Wellness** (most leads of the relaunches): "Health and wellness degree careers", "Health and wellness vs health care administration".
- **BA Business Economics, BA Communication Studies:** one "What can you do with…" piece each, plus "Economics vs finance degree".
- **MA Teaching and Learning with Technology:** "MATLT vs MS Instructional Design & Technology". These two overlap and need clear positioning.
- **BA Applied Liberal Arts, BA Applied Social Science:** explain what "applied" means. These are degree-completion options for transfer students.

**P3: programs that exist but have no plan in the strategy docs**
- High lead volume with weak organic presence (avg position 45–60): BA Business Admin, BA Health Care Admin, BA Social & Criminal Justice, BA Homeland Security, BS Cyber, AA Business, AA Early Childhood Education, MA Health Care Admin, MS Criminal Justice. Each needs a "What can you do with…" piece and an "X vs Y" piece, per the 2026 PDF content-hub format.
- Associate programs moved to 60 credits. Refresh any "how long is an associate degree" content.

## 5. What I couldn't verify
- The blog's own URLs for retired degrees. Neither repo tracks blog URLs, so this needs a blog sitemap crawl. The old `blog-sitemap.xml` in the strategy repo is from 2025.
- Credits and length for MPS Community Health and MPS Leadership. The press release gives 30 credits and 15–18 months for MPS Leadership.
- GSC data after Apr 2026, so traffic on the new program pages is unknown.

# UAGC Unified Digital & Content Strategy 2027

> **Status:** Draft for review (Dec 8, 2026). Consolidates and replaces three earlier documents:
> [Strategic-Content-Roadmap-2025.md](Strategic-Content-Roadmap-2025.md),
> [UAGC-Content-Strategy-Priority-List.md](UAGC-Content-Strategy-Priority-List.md), and
> [Content-Strategy_2026_Roadmap.pdf](Content-Strategy_2026_Roadmap.pdf).
> Numeric 2027 targets wait on a fresh Search Console export (see 2.1 and 6.1).

---

## 1. Executive summary

The 2025 plan aimed to turn huge search visibility into clicks with about 23 new SEO content pieces. That plan largely became **Project Groundwork**, a conversion redesign (7 templates, 49 modules, A/B test live since Dec 1, 2026) that turned many planned articles into page modules. On-site conversion improved, but **organic search shrank**: estimated traffic is down 54% and ranking keywords down 72% since July 2025, and undergrad leads fell 45%. The degree catalog changed substantially (57 programs, several renames and removals), and **uagc.edu is moving to the University of Arizona brand**. The 2027 strategy is therefore about protecting and rebuilding search visibility through the migration, filling the editorial gaps Groundwork left (expert content, content hub, research), and setting honest, measurable baselines.

**2025 baseline (SEO/CRO audit, July 2025):** 45.7M impressions, 25.8K clicks, 0.056% CTR; goal +15–25K clicks/mo and 1.5–2% CTR. This baseline doesn't match its own GSC export (28.3M impressions, 56.2K clicks, 0.20% CTR), so it is retired. See 2.1.

**Current state (Dec 2026):** ~156K organic visits/mo (Semrush est.), 40K ranking keywords, 93% of them showing an AI Overview; program pages holding at ~6.9K visits/mo; 7.2% of visits reach the RFI thank-you page.

**2027 goals:**
1. **Migrate without losing the business:** move uagc.edu to the Arizona brand with clean redirects and recover non-brand organic traffic to the pre-migration level by month 6 after cutover.
2. **Stop the organic decline:** get the program pages and new degrees ranking, starting with the P1 and P2 programs in 4.2.
3. **Fill the editorial gap:** stand up the content hub, SME bylines and AI-answer visibility work that Groundwork did not cover.
4. **Measure honestly:** one documented GSC baseline in Q1, with numeric targets set from it (6.1).

---

## 2. What changed since 2025

### 2.1 Scorecard: 2025 plan vs. what happened
Source: growth check, Dec 8, 2026 ([research/2026-12/growth-check-2025-vs-2026.md](research/2026-12/growth-check-2025-vs-2026.md)): Semrush US monthly, Contentsquare Sep 7–Dec 7 2026, and GSC/lead data from Groundwork (through Apr 2026).

**Headline: organic search shrank, it didn't grow.**

| Metric (Semrush, US) | Jul 2025 (audit) | Nov 2026 | Change |
|---|---|---|---|
| Organic traffic (est./mo) | 335K | 156K | −54% |
| Ranking keywords | 140K | 40K | −72% |
| Keywords in positions 1–3 | 4,968 | 2,314 | −53% |
| Keywords in positions 4–10 | 10,395 | 4,256 | −59% |
| Share of keywords with an AI Overview | 59% | 93% | |
| Paid keywords | 153 | 11 | Paid search almost gone |
| /online-degrees/ traffic | 6.4K | 6.9K | +8% (keywords −53%) |

- Steepest drops: **Dec 2025 (−38% MoM)** and **May 2026 (−29% MoM)**. Check these against site releases and program-page changes.
- Peers over the same period: SNHU traffic flat (+0.2%), Purdue Global −24%. AI Overviews explain part of UAGC's decline, but not all of it.
- None of the audit's generic head terms ("online degrees", "online master's degrees", "online bachelor's degrees", "business degree online") rank in the top 100.
- Most remaining organic traffic is the student portal, Writing Center and a few off-audience blog posts, not prospective-student pages.
- GSC (Groundwork): clicks Apr–Oct 2025 vs. Oct 2025–Apr 2026 fell on the homepage (−41.6%), Writing Center (−31.8%) and management blog (−49.7%).
- **Leads**, Oct 2025–Mar 2026 vs. Apr–Sep 2025: undergrad leads −45% (149K), enrollments −32% (2,629); grad leads −13% (26.5K), enrollments −30% (698). Brand/navigational traffic drove about 44% of enrollments.

**2025 goals scored:**

| 2025 goal | Status |
|---|---|
| CTR 1.5–2%, +15–25K clicks/mo | **Can't score yet**: needs a same-scope GSC export (see baseline note) |
| Masters page avg. position 11.6 → 7 | Worse: "online master's degree(s)" not in top 100 |
| "online degrees" from 60+ to page 1 | Worse: not in top 100 |
| Organic traffic +20–35% | Missed: −54% sitewide; program pages flat |
| Brand-term ranking | Fine: "uagc" ranks #1–2 |
| Pages per session 2.9 → 3.8 | 3.68 (directional, different tool) |
| Session duration 3.1 → 4.2 min | 5.3 min (directional) |
| RFI conversion 6.5–8.5% | 7.2% of visits reached the RFI thank-you page (directional; likely fewer, higher-intent visitors) |
| Core Web Vitals 50%+ mobile URLs good | Not re-measured |

**The 2025 baseline was wrong.** The report's 45.7M impressions / 25.8K clicks / 0.056% CTR doesn't match its own GSC export (Dates.csv, /online-degrees/, Jul 2024–Jul 2025: **28.3M impressions, 56.2K clicks, 0.20% CTR**). The goal didn't add up either: 1.5–2% CTR on 3.8M impressions/mo would be 57–76K clicks, not 15–25K. The whole-site GSC figure (1.04% CTR, Apr 2025–Apr 2026) includes the portal and is not comparable. **Do not present 0.056% → 1.04% as growth.**

**To close the gap:** export 16 months of GSC Performance data twice (whole site, and filtered to /online-degrees/) and set one documented baseline for 2027.

### 2.2 What the 2025 roadmap turned into: Project Groundwork
Source: [brainstorming-weblayout](https://github.com/omac049/brainstorming-weblayout) ("Project Groundwork"), commit bb6fb64, Dec 8, 2026. Full map: [research/2026-12/weblayout-project-map.md](research/2026-12/weblayout-project-map.md).

The 2025 plan was an SEO content machine (about 23 standalone articles, studies and tools). The 2026 PDF was a set of editorial programs. Groundwork went a third way: a **conversion and landing-page redesign** built on analytics.

- **7 templates:** three paid landing pages (request-info-v5, degree-programs-v7, online-college-courses-v5), organic homepage, online degrees hub, blog article, and a personalized post-RFI thank-you page.
- **49 reusable modules** (catalog in `design-system/GLOBAL-COMPONENTS.md`), plus Drupal and back-end handoff specs. Drupal build phases are not started, and 14 back-end decisions are open (Lead API schema, program and start-date data sources, Lightcast mapping, newsletter ESP, video hosting, canonical tuition rates).
- **Writer-ready copy docs** for all templates and all 57 programs, with every claim tagged Verified / Update needed / Needs source / Conflict / Illustrative.
- **Live A/B test** (Optimizely 50/50, started Dec 1, 2026, about 28 days): content-rich "optimized" pages vs. current pages. KPI: inquiry to app start and 14-day decision rate. Scorecard due early Jan 2027.

**What this means for the strategy:** many old roadmap items now exist as **page modules** rather than articles (see section 4). The editorial work the 2026 PDF planned (SME articles, research, webinars, alumni stories, content hub, partnerships) has not started, and it is now the main content gap.

### 2.2.1 Facts to correct before any copy ships
- **Tuition:** copy docs (verified Jul 2026) say $460 per undergrad credit and grad "from $600". Back-end spec says $485 / $625, and the cost estimator hard-codes $295 / $485. Pick one canonical source.
- **Aid:** "86% receive financial aid" should be "94% receive grant/scholarship aid" (2023–24 IPEDS).
- **Transfer:** "up to 90 credits" for bachelor's, up to 9 (not 12) for master's. Drop "41.5 average" and "no cap".
- **$250** is the Liberty Grant, not tuition assistance.
- **"95,000+ alumni"** needs a source. **"Around the clock" support** conflicts with listed hours.
- **"50+ programs"**: catalog now has 57.

### 2.3 Degree portfolio changes
Catalog synced Nov 25, 2026 (`prototypes/src/lib/program-data.ts` in Groundwork): **57 programs** (4 associate, 33 bachelor's, 19 master's, 1 doctoral). By area: Business 21, Education 12, Health Care 8, Social & Behavioral Science 5, Criminal Justice 4, IT 4, Liberal Arts 3.

**Approved changes (Nov 24, 2026):**

| Was | Now |
|---|---|
| BA Business Leadership | BA Leadership |
| BA Liberal Arts | BA Applied Liberal Arts |
| BA Psychology | BA Applied Psychology |
| BA Social Science | BA Applied Social Science |
| BA Sociology | Removed |
| Master of Public Health | MPS Community Health |
| AA Business, AA Early Childhood Ed, AA Military Studies, AA Organizational Management | Moved to 60 credits |

The sync also shows about 24 programs added and 21 dropped versus the earlier prototype catalog (for example: added MS Finance, MS Health Informatics and Analytics, BS Cyber & Data Security Technology, DPS Organizational Leadership; dropped BS Cybersecurity, MS Accounting, MBA Healthcare Management, PhD Organizational Leadership). **Confirm against the live catalog** before treating these as real launches and retirements.

**Known content gaps from the degree changes:**
- Renamed programs still link to old URLs (for example BA Leadership → /bachelors/business-leadership). Needs a redirect map (ties into section 2.4).
- AA Military Studies, AA Organizational Management and BA Applied Psychology have no career or salary data.
- Lightcast data and the hub's integrative-learning list use retired names; no Lightcast embeds for new names.
- The blog's doctoral list still shows EdD and PhD; only the DPS exists.
- Content-hub posts ("What can I do with an X degree", "X vs Y") for retired or renamed degrees need redirects or rewrites, and new programs need new hub posts. Blog URL inventory still to do.

**Confirmed against live uagc.edu (Dec 8, 2026):** the live catalog matches these 57 programs, plus the Post-Bacc Teaching Certificate. Full list: [research/2026-12/degree-gap-list.md](research/2026-12/degree-gap-list.md).
- **None of the 57 programs has a content plan** in the old strategy docs, including the 10 launched or renamed since summer 2025.
- **Doctoral is now DPS only** (four specializations, next start Jan 12, 2027). Every PhD and the PsyD is gone, but the top blog page ("PhD vs doctorate", 5K clicks, 714K impressions) still points to PhD programs.
- **Broken live URLs:** /masters/public-health (MPH) and /bachelors/sociology both return 403. They need 301s to Community Health and Applied Social Science.
- **Stale counts on uagc.edu:** listing pages say "29" bachelor's and "17" master's programs.
- **Top new or renamed programs by leads (Oct 2025–Mar 2026):** BA Applied Psychology (8,571 leads), BA Leadership (3,276), BA Health and Wellness (3,095), BA Applied Liberal Arts (2,212). BA Supply Chain Management has the best conversion of the relaunches (746 leads, 33 enrollments). BA Sociology is retired but still drew 1,519 leads.

### 2.4 Brand and domain migration: uagc.edu to the Arizona brand
UAGC is being retired as a brand and relaunched under the University of Arizona brand, with uagc.edu content moving to an Arizona domain or subdomain. This reshapes the whole strategy: brand-confusion content from 2025 (for example the "University of Arizona vs. UAGC" explainer) becomes migration messaging, and every content and SEO target below has to survive the move.

Full plan: [UAGC-Domain-Migration-SEO-Plan.md](https://github.com/omac049/UAGC-Strategic-Intelligence/blob/claude/project-thread-0h8i0x/UAGC-Domain-Migration-SEO-Plan.md) ([PR 3](https://github.com/omac049/UAGC-Strategic-Intelligence/pull/3)). The destination is not confirmed yet. The plan assumes a dedicated arizona.edu subdomain with a 1:1 move, and covers merging into online.arizona.edu or a www.arizona.edu subfolder as alternatives.

uagc.edu is not just a website move, it is a **domain change plus a brand retirement**, which is the riskiest kind of migration. Redirects can carry rankings for non-brand pages, but they cannot carry demand for a name people stop searching for.

**What is at stake (Semrush US, Nov 2026):**
- ~40,000 ranking keywords and ~156,000 estimated monthly organic visits across uagc.edu and its subdomains.
- 6,162 referring domains and ~109,000 backlinks (Authority Score 57), including Wikipedia, Forbes, US News, NIH, Britannica, Healthline and wikiHow.
- About 62% of Search Console clicks in the top 1,000 queries are branded ("uagc", "university of arizona global campus", "ashford") (GSC export, Jul 2024 to Jul 2025).

**Non-negotiables:**
1. One-hop 301 redirects for every URL that has traffic, links or is indexed, page-to-equivalent-page, on every uagc.edu subdomain (and on the legacy ashford.edu chain), kept for **at least 3 years**, ideally permanently.
2. Change of Address in Search Console for **every** uagc.edu variant (www, apex and each subdomain), as Google's guidance now requires.
3. Move content 1:1 first, redesign and consolidate later. Never change domain, templates, URL structure and brand on the same day if it can be avoided.
4. A dual-brand bridge period ("UAGC is now [new name], part of the University of Arizona") on page, in titles and in structured data, so search engines and AI answer engines connect the old and new entity.
5. Benchmarks captured before launch and a monitored, staged cutover with a rollback plan.

**Expected impact:** plan for a 10% to 30% dip in non-brand organic traffic for 2 to 4 months after cutover, recovering by month 6 if redirects are clean. Branded "uagc" traffic will decline permanently as the name fades; the goal is to have the new brand capture that intent, not to keep it.

**Timeline:** ~6 months from decision to cutover, plus 12 months of post-move monitoring (section 12 of the migration plan).

---

## 3. Strategic pillars

Carried forward from the 2026 proposal, with the 2025 funnel model mapped onto them.

| Pillar | Goal | Funnel stage | Carried from |
|---|---|---|---|
| 1. Authority and AI answer visibility | SME/faculty bylines, original research and consistent brand facts so search engines and AI answer engines cite us (93% of our keywords now show an AI Overview) | Discovery | 2026 PDF, 2025 Tier 1 research studies, growth check |
| 2. Competitive clarity | Win comparison shoppers (Arizona brand transition, competitor and accreditation comparisons) | Research | 2025 roadmap Sprint 1 |
| 3. Program discoverability | Every one of the 57 degrees has a current page plus "What can I do with…" and "X vs Y" hub content, prioritized P1–P3 (4.2) | Research / Decision | 2026 content hub project, degree gap list |
| 4. Conversion paths | Application guide, start dates, financial aid tools, RFI flow | Decision | 2025 Sprint 3 |
| 5. Humanize the brand | Student and faculty stories, one story to many assets | All | 2025 humanization, 2026 PDF |
| 6. Rich media and reach | Webinars, video, media refresh, newsletter, social, partners | Discovery | 2026 PDF |
| 7. Personalization | Persona paths, personalized post-RFI, channel-specific landing variants (built in Groundwork); extend with cookie/UTM data | All | 2026 PDF (was blank), cookie/ project, Groundwork |
| 0. Migration (overrides all) | Move uagc.edu to the Arizona brand without losing search visibility or leads: 1:1 move, one-hop 301s, dual-brand bridge, staged cutover | All | Migration plan (2.4) |
| 8. SEO health | Quarterly audit and refresh, annual compliance review, blog redesign | All | 2026 PDF |

---

## 4. Content portfolio and status

The 23 audit recommendations, now with a status column.

Status from the Groundwork map (Dec 8, 2026). "Module" means the idea now lives as a reusable page section, not a standalone page.

| # | Content piece | Stage | 2025 est. volume | Status | Notes |
|---|---|---|---|---|---|
| D1 | Future of Work Skills 2030 study | Discovery | 34K/mo | Not addressed | |
| D2 | Online vs Traditional Education employer study | Discovery | 42K/mo | Not addressed | |
| D3 | Online College Rankings analysis | Discovery | 45K/mo | Not addressed | |
| D4 | University of Arizona system explainer | Discovery | 17K/mo | Module (ACCR-01, trust strips, FAQ) | |
| D5 | Adult learner success analysis | Discovery | 21K/mo | Not addressed | |
| D6 | 6-week intensive courses research | Discovery | 9K/mo | Changed: format fact (5-wk UG / 6-wk grad) | |
| D7 | True cost of online college | Discovery | 15K/mo | Changed: cost estimator + salary modules | |
| D8 | Military education benefits guide | Discovery | 26K/mo | Module (military persona path, RFI field) | |
| R1 | UAGC vs SNHU vs WGU comparison | Research | 10K/mo | Changed, not shipped (COMPARE strip dropped) | |
| R2 | IACBE vs AACSB accreditation | Research | 6K/mo | Mostly dropped | |
| R3 | Online vs on-campus MBA employer study | Research | 20K/mo | Not addressed | |
| R4 | IACBE accredited business programs guide | Research | 3.5K/mo | Mostly dropped | |
| R5 | No GRE required graduate programs | Research | 19K/mo | Module (trust point, FAQ) | |
| R6 | Transfer credit maximization tool | Research | 13K/mo | Changed: time-to-graduation calculator | |
| R7 | Graduate outcomes 5-year study | Research | 6K/mo | Not addressed | |
| R8 | Employer hiring survey | Research | 2.3K/mo | Not addressed | |
| R9 | ROI calculator | Research | 6K/mo | Changed: cost estimator + career/salary | |
| C1 | How to apply: step-by-step guide | Decision | 5K/mo | Changed: HUB-JOURNEY, thank-you next steps | |
| C2 | Start dates and deadlines hub | Decision | 8K/mo | Module (START-01) | |
| C3 | Financial aid navigator | Decision | 12K/mo | Changed: cost estimator, tuition band, ways to save | |
| C4 | Admissions FAQ hub | Decision | 6K/mo | Changed: FAQ-01 with schema on every template | |
| C5 | Advisor scheduler | Decision | 3K/mo | Changed: four-path contact CTA, no scheduler | |
| C6 | Student success stories collection | Decision | 4K/mo | Module (TRUST-01 video testimonials); repurposing system not built | |

### 4.1 2026 PDF programs: status

| Program | Status |
|---|---|
| SME articles | Not addressed (blog byline still "UAGC Staff Member") |
| Research publications | Not addressed |
| Webinar series | Not addressed |
| Media refresh part 2 | Not addressed |
| Student/alumni stories program | Not addressed (video testimonials only) |
| Content audit and refresh | Changed: audit found organic clicks down 32–50% on key pages, likely AI Overviews; no response plan yet |
| Content hub ("What can I do with…") | Not addressed, **now urgent** due to degree changes |
| Compliance reviews | Changed: claim-by-claim source audit in copy docs (Jul 2026) |
| Newsletter | Changed: blog module exists, ESP undecided |
| Social media, referral partners | Not addressed |
| Blog redesign | **Built** (TOC, contextual CTA, program filter, related articles) |
| Personalization | **Built** (persona paths, personalized thank-you page, channel variants) |

### 4.2 Degree program content plan
Priority by lead volume, organic traffic at risk, and how new the program is.

| Priority | Program | Content to create or fix |
|---|---|---|
| **P1** | MPS Community Health (replaces MPH) | 301 from MPH URL; "MPH vs MPS in Community Health"; "What can you do with a community health master's" |
| **P1** | BA Applied Psychology | "Applied psychology vs psychology degree"; "What can you do with an applied psychology degree"; path to MA Psychology; add career/salary data; update title/meta |
| **P1** | DPS Organizational Leadership | Refresh "PhD vs doctorate" to lead to the DPS; "DPS vs PhD vs EdD"; "What is a Doctor of Professional Studies"; one page per specialization; fix blog doctoral list |
| **P1** | BA Sociology (retired) | 301 to Applied Social Science; redirect or rewrite sociology hub posts |
| **P2** | MPS Leadership | "MPS vs MBA vs MA Org Management" (AI-ready leadership angle) |
| **P2** | BA Leadership | "Leadership vs business administration degree"; explain the rename |
| **P2** | BA Supply Chain Management | "What can you do with a supply chain degree"; "Supply chain vs operations management" |
| **P2** | BA Health and Wellness | "Health and wellness degree careers"; "Health and wellness vs health care administration" |
| **P2** | BA Business Economics, BA Communication Studies | One "What can you do with…" each; "Economics vs finance degree" |
| **P2** | MA Teaching and Learning with Technology | "MATLT vs MS Instructional Design & Technology" |
| **P2** | BA Applied Liberal Arts, BA Applied Social Science | What "applied" means; degree-completion angle for transfer students |
| **P3** | BA Business Admin, BA Health Care Admin, BA Social & Criminal Justice, BA Homeland Security, BS Cyber, AA Business, AA Early Childhood Ed, MA Health Care Admin, MS Criminal Justice | High leads, weak organic (avg. position 45–60): one "What can you do with…" and one "X vs Y" piece each |
| **P3** | Associate programs (now 60 credits) | Refresh "how long is an associate degree" content |

**Data fixes in Groundwork before launch:** 7 wrong program links in `program-data.ts` (BS Nursing, BA Homeland Security, MBA, MISM, MPS Community Health, Master of Accountancy, BA Social & Criminal Justice); "Master of Public Health" still in the RFI form; "Business Leadership" still in hub data; Lightcast embeds missing for 7 new or renamed programs and still listing retired ones; Post-Bacc Teaching Certificate missing from the explorer (it has one of the best program CTRs, 1.35%).

**Still to verify:** blog URLs for retired degrees (needs a fresh blog sitemap crawl); credits and length for MPS Community Health and MPS Leadership.

---

## 5. 2027 roadmap

Keep the 30-day sprint cadence inside each quarter. The migration timeline (about 6 months from decision to cutover) sets the shape of the year; if the cutover date moves, shift Q3 and Q4 with it.

| Quarter | Focus | Key deliverables |
|---|---|---|
| **Q1 2027** | Fix, measure, decide | GSC exports (whole site + /online-degrees/) and one documented baseline. P1 degree fixes: MPH and Sociology 301s, PhD vs doctorate refresh to DPS, Applied Psychology content. Correct tuition, aid and transfer facts across Groundwork copy. Read the A/B test scorecard (early Jan) and pick winning templates. Confirm migration destination; start URL inventory and benchmarks. Investigate the Dec 2025 and May 2026 traffic drops. |
| **Q2 2027** | Build for the new brand | P2 content for new programs (MPS Leadership, BA Leadership, Supply Chain, Health and Wellness, MATLT, Business Economics, Communication Studies). Launch SME byline program with faculty Person schema. Full redirect map, dual-brand messaging and new-domain GSC/analytics ready. Drupal build of winning Groundwork templates. Decide newsletter ESP. |
| **Q3 2027** | Migrate (target window, if decision lands in Q1) | Staged cutover with one-hop 301s and Change of Address for every subdomain. Move content 1:1; no redesign on cutover day. Daily monitoring and rollback plan. Pause net-new content launches during cutover weeks. |
| **Q4 2027** | Recover and grow | Post-migration fixes and recovery (expect a 10–30% non-brand dip for 2–4 months). P3 content-hub pieces for high-lead, low-ranking programs. First research publication and webinar pilot. Plan the program-page consolidation that was held back from cutover. |

---

## 6. Measurement

KPIs by funnel stage (carried from the 2025 roadmap): discovery (organic traffic, branded search, backlinks, rankings), research (comparison and program page traffic, engagement, assisted conversions), decision (application starts and completions, RFIs, advisor bookings, enrollments).

### 6.1 Targets
Set numeric 2027 targets once a same-scope GSC baseline exists (2.1). Constraints the targets must respect:
- **Migration dip:** allow a 10–30% non-brand organic dip for 2–4 months after cutover, recovering by month 6.
- **Brand decline:** about 62% of top-query clicks are branded ("uagc", "university of arizona global campus", "ashford"). That demand will fall as the name retires. Track new-brand capture of that intent, not "uagc" traffic.
- **Measure from the new property:** set up GSC and analytics for the new domain before cutover and report old + new combined through the transition.
- **A/B test:** use the Groundwork test scorecard (early Jan 2027) to set inquiry to app start and 14-day decision rate targets.

### 6.2 Tooling: SEO Intelligence Platform and its brand system
Brand monitoring and AI-answer visibility (brand facts, wrong-facts tracking, AI visibility prompts) are tracked in the SEO Intelligence Platform. Its `brand-system` skill sets how reports are branded:
- **Client brand only where the client is the subject.** Report headers, PDF covers, emails and Excel exports carry the client's brand from `config/clients.yaml`, with the platform mark as a "generated by" footer. Platform chrome stays in the product brand (ink `#14343C`, signal `#2FB98C`, DM Sans).
- **Migration impact:** UAGC's brand in the platform (seed `#AB0520` red, `#0C234B` blue, `#001C48` navy, UAGC logo) lives in one `clients.yaml` entry. When the Arizona brand goes live, update that entry once, and every UAGC report, PDF and email follows. Never hardcode UAGC colours anywhere.
- **Status words in reports:** use exactly three, "Connected", "Needs attention" and "Not set — optional", so stakeholders read status the same way everywhere.
- **Brand-fact tracking through the migration:** add the new Arizona brand name and the bridge wording ("UAGC is now …") to the platform's brand facts and AI-visibility prompts before cutover. That way AI answers that still describe UAGC, or describe it wrongly, show up in monitoring.

---

## 7. Operating model

- **Cadence:** 30-day sprints (plan, create, launch and measure)
- **Workflow:** topic ideation, editorial calendar 2 to 3 months ahead, draft, review (editor, SEO, MAC, legal when needed), publish, distribute
- **Stakeholders:** Academics, DX, Brand and Content, email marketing, MAC
- **Recurring:** quarterly SEO refresh list, annual compliance review

---

## 8. Open questions
- Referral/syndication partners: do we have any? (open since the 2026 proposal)
- Blog redesign: status of the Dentsu tactical plan
- Newsletter: launched or still TBD? (Groundwork has a module; ESP undecided)
- Migration destination: dedicated arizona.edu subdomain (assumed), online.arizona.edu, or a www.arizona.edu subfolder?

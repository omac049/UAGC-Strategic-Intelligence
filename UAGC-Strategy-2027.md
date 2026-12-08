# UAGC Unified Digital & Content Strategy 2027

> **Status:** DRAFT skeleton (Dec 2026). Consolidates and replaces three earlier documents:
> [Strategic-Content-Roadmap-2025.md](Strategic-Content-Roadmap-2025.md),
> [UAGC-Content-Strategy-Priority-List.md](UAGC-Content-Strategy-Priority-List.md), and
> [Content-Strategy_2026_Roadmap.pdf](Content-Strategy_2026_Roadmap.pdf).
> Sections marked `TODO(...)` are waiting on research that is in progress.

---

## 1. Executive summary

`TODO(metrics)`: one paragraph on where UAGC stood in mid-2025, where it stands now, and the goal for 2027.

**2025 baseline (from the SEO/CRO audit, July 2025):**
- 45.7M annual impressions, 25.8K clicks, 0.056% CTR
- Goal set then: +15K to 25K monthly clicks in 12 months, 1.5 to 2% CTR
- Proof point: Nursing pages at 24.75% CTR

**Current state:** `TODO(metrics)`

**2027 goals:** `TODO(metrics)` (targets reset from measured growth, not carried over from 2025)

---

## 2. What changed since 2025

### 2.1 Scorecard: 2025 plan vs. what happened
`TODO(metrics)`: table of each 2025 target (CTR, clicks, RFIs, enrollments, content pieces) with baseline, target, and actual.

**Early numbers from Groundwork (to be confirmed by the metrics research):**
- GSC, whole uagc.edu, Apr 2025–Apr 2026: 1.73M clicks, 165.8M impressions, 1.04% CTR, avg. position 15.0. *Not comparable* to the 2025 0.056% baseline, which used a narrower scope (the new figure includes portal and login traffic).
- Organic clicks, Apr–Oct 2025 vs. Oct 2025–Apr 2026: homepage −41.6%, Writing Center −31.8%, management blog −49.7%. AI Overviews are the likely cause.
- Leads, Oct 2025–Mar 2026 vs. Apr–Sep 2025: undergrad 149,356 (−45%), enrollments 2,629 (−32%); grad 26,467 (−13%), enrollments 698 (−30%). Brand/navigational traffic drove about 44% of enrollments, which makes the brand migration (2.4) high-risk.
- GA4, 12 months: about 11.1M sessions, 348K conversions, 60% mobile; organic 1.57M sessions and 27.7K conversions; AI referral traffic 21.5K sessions.

### 2.2 What the 2025 roadmap turned into: Project Groundwork
Source: [brainstorming-weblayout](https://github.com/omac049/brainstorming-weblayout) ("Project Groundwork"), commit bb6fb64, Dec 8, 2026. Full map: `strategy-refresh/weblayout-project-map.md` in project files.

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

`TODO(degrees)`: confirmed program-by-program gap list from the degree research.

### 2.4 Brand and domain migration: uagc.edu to the Arizona brand
UAGC is being retired as a brand and relaunched under the University of Arizona brand, with uagc.edu content moving to an Arizona domain or subdomain. This reshapes the whole strategy: brand-confusion content from 2025 (for example the "University of Arizona vs. UAGC" explainer) becomes migration messaging, and every content and SEO target below has to survive the move.

`TODO(migration)`: target domain/subdomain structure, timeline, URL mapping and 301 plan, preserving rankings and backlinks, branded-search transition, Search Console and analytics continuity, structured data and AI-answer (LLM) brand facts, and risk/rollback checkpoints.

---

## 3. Strategic pillars

Carried forward from the 2026 proposal, with the 2025 funnel model mapped onto them.

| Pillar | Goal | Funnel stage | Carried from |
|---|---|---|---|
| 1. Authority | SME/faculty articles and research that set UAGC apart from generic AI content | Discovery | 2026 PDF, 2025 Tier 1 research studies |
| 2. Competitive clarity | Win comparison shoppers (Arizona brand transition, competitor and accreditation comparisons) | Research | 2025 roadmap Sprint 1 |
| 3. Program discoverability | Every degree has complete, current pages plus "What can I do with…" and "X vs Y" hub content | Research / Decision | 2026 content hub project, `TODO(degrees)` |
| 4. Conversion paths | Application guide, start dates, financial aid tools, RFI flow | Decision | 2025 Sprint 3 |
| 5. Humanize the brand | Student and faculty stories, one story to many assets | All | 2025 humanization, 2026 PDF |
| 6. Rich media and reach | Webinars, video, media refresh, newsletter, social, partners | Discovery | 2026 PDF |
| 7. Personalization | Persona paths, personalized post-RFI, channel-specific landing variants (built in Groundwork); extend with cookie/UTM data | All | 2026 PDF (was blank), cookie/ project, Groundwork |
| 0. Migration (overrides all) | Move uagc.edu to the Arizona brand without losing search visibility or leads | All | `TODO(migration)` |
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

### 4.2 Degree program gaps
`TODO(degrees)`

---

## 5. 2027 roadmap

`TODO`: quarterly plan built after sections 2 and 4 are filled in. Keep the 30-day sprint cadence from 2025 inside each quarter.

| Quarter | Focus | Key deliverables |
|---|---|---|
| Q1 2027 | | |
| Q2 2027 | | |
| Q3 2027 | | |
| Q4 2027 | | |

---

## 6. Measurement

KPIs by funnel stage (carried from the 2025 roadmap): discovery (organic traffic, branded search, backlinks, rankings), research (comparison and program page traffic, engagement, assisted conversions), decision (application starts and completions, RFIs, advisor bookings, enrollments).

### 6.1 Targets
`TODO(metrics)`: 2027 targets for CTR, clicks, RFIs, enrollments, set from the measured 2025 to 2026 trend.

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
- Newsletter: launched or still TBD?

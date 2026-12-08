# What Project Groundwork built, and how it maps to the old content roadmaps

Source repo: github.com/omac049/brainstorming-weblayout ("Project Groundwork"), read on Dec 8, 2026 at commit bb6fb64. Live preview: https://omac049.github.io/brainstorming-weblayout/
Compared against: Strategic-Content-Roadmap-2025.md, UAGC-Content-Strategy-Priority-List.md and Content-Strategy_2026_Roadmap.pdf in omac049/UAGC-Strategic-Intelligence.

## 1. The short version

- The 2025 roadmaps planned an **SEO content machine**: about 23 new articles, studies and tools, scored by search volume, to lift CTR from 0.056% to 1.5 to 2%.
- The 2026 PDF planned **editorial programs**: SME articles, research, webinars, a media refresh, success stories, SEO refreshes, a newsletter and a blog redesign. Its personalization section was left blank.
- Project Groundwork went a different way. It is a **conversion and landing-page redesign** built on analytics. It covers paid and organic page templates, a 49-module component system, Drupal and back-end handoff specs, copy docs for the content team, and a live A/B test.
- Few of the old content pieces were written as standalone articles. Many of them reappear as **page modules** instead: comparisons, transfer credit, start dates, cost and aid, career outcomes, testimonials and FAQs.
- Timeline: Apr 22 to Jul 29, 2026 for audit, prototypes and handoff. No commits from Aug to mid-Nov. Nov 24 to Dec 8, 2026 for the degree catalog update, the "Omar" A/B test brief and organic copy docs.

## 2. Site structure (7 templates, 8 prototype routes)

| Template | Live URL | Type | Shape |
|---|---|---|---|
| request-info-v5 | /success/request-info-v5 | Paid | About 16 modules, RFI form in the hero |
| degree-programs-v7 | /success/degree-programs-v7 | Paid | About 16 modules, built around the full Program Explorer |
| online-college-courses-v5 | /success/online-college-courses-v5 | Paid, lean | About 10 modules, leads with a free trial course, has a "skepticism buster", no explorer |
| Organic homepage | / | Organic | About 14 modules. Hero "Finish Your Degree On Your Schedule" with no form in the hero, impact stats, persona paths, accreditation, explorer, cost estimator, RFI, FAQ |
| homepage-v2 | (none) | Organic | Conversion-track experiment. The route now redirects to the homepage, which adopted parts of it |
| Online degrees hub | /online-degrees/ | Organic | About 16 modules: persona paths, explorer, tuition band, ways to save, areas, video testimonials, careers, journey steps, one RFI, FAQ |
| Blog article | /blog/* (PhD vs doctorate prototype) | Organic | Progress bar, TOC, body with a contextual CTA, sticky sidebar with a program filter, related articles and newsletter, closing admission CTA |
| Thank-you / post-RFI | /request-information/thank-you | Post-conversion | Personalized hero ("Congratulations {firstName}"), next steps, advisor team, time-to-graduation calculator, program details, other programs, video testimonials, "explore while you wait" blog feed |

Handoff docs in `design-system/`: GLOBAL-COMPONENTS.md (the module catalog), DRUPAL-HANDOFF.md, BACKEND-REQUIREMENTS.md, MASTER.md (tokens), MOBILE.md, per-page specs, JSON module manifests. Drupal build phases are all still unchecked. There are 14 open back-end decisions, including Lead API schema, program and start-date data sources, Lightcast mapping, newsletter ESP, video hosting and canonical tuition rates.

## 3. Content-heavy modules the content team owns

These are the modules where copy or data must be written and kept current:
- **Heroes**: one per template.
- **IMPACT stats**: "50+ programs, 100% online, 95,000+ alumni, 86% receive aid, 1:1 support". Two of these are flagged as wrong or unsourced (see section 6).
- **VP-01 / WHY-CHOOSE**: reasons to choose UAGC.
- **TRUST-01 testimonials**: text cards on paid pages, video on organic pages (Rocco Vargas, Jessica Smith, Wendy Bosquez). **CRED-01** employer credentials. **ACCR-01** WSCUC and University of Arizona accreditation.
- **START-01** start dates, **HUB-JOURNEY** (transfer, apply, funding) and **TY-NEXT** steps.
- **PROG-01 Program Explorer**: 57 programs, each with description, credits, duration, careers and salaries, sample courses and accreditation. **HUB-POPULAR** top three requested degrees.
- **CAREER-01** outcomes (optional Lightcast widget with 78 embed codes) and **SALARY-01** (BLS).
- **FIN-01, TUITION-BAND, WAYS-TO-SAVE, COST-EST**: tuition and aid.
- **FAQ-01**: emits FAQPage schema. 5 homepage questions, 7 hub questions, 18 on paid pages.
- **SKEPT-01** (OCC only), **EMOT-01**, **BLOG-BODY / BLOG-CTA / BLOG-SIDEBAR**.

Copy docs ready for writers are in `output/content-docs/`: three paid pages, the program finder (all 57 programs), and the organic homepage, hub, PhD-vs-doctorate blog and thank-you page (added Dec 8, 2026). Every claim is tagged Verified, Update needed, Needs source, Conflict or Illustrative.

## 4. Degree updates (the gap to fill)

The catalog in `prototypes/src/lib/program-data.ts` was synced Nov 25, 2026. It now holds **57 programs**: 4 associate, 33 bachelor's, 19 master's and 1 doctoral. By area: Business 21, Education 12, Health Care 8, Social & Behavioral Science 5, Criminal Justice 4, IT 4, Liberal Arts 3. Public copy still says "50+".

Program changes approved Nov 24, 2026 (from the Omar test brief):

| Was | Now |
|---|---|
| BA in Business Leadership | BA in Leadership |
| BA in Liberal Arts | BA in Applied Liberal Arts |
| BA in Psychology | BA in Applied Psychology |
| BA in Social Science | BA in Applied Social Science |
| BA in Sociology | Removed |
| Master of Public Health | Master of Professional Studies in Community Health |
| (associate) | AA Business, AA Early Childhood Education, AA Military Studies and AA Organizational Management moved to 60 credits |

Versus the earlier prototype catalog, the sync also **added** BA Child Development, BA Early Childhood Development with Differentiated Instruction, BA Early Childhood Education Administration, BA Health and Wellness, BA Health and Human Services, BA Homeland Security and Emergency Management, BA Instructional Design, BA Operations Management and Analysis, BA Supply Chain Management, BA Social and Criminal Justice, BS Computer Software Technology, BS Cyber & Data Security Technology, MA Early Childhood Education Leadership, MA Special Education, MA Teaching and Learning with Technology, MS Finance, MS Health Informatics and Analytics, MS Instructional Design and Technology, MS Technology Management, Master of Accountancy, Master of HR Management, MISM, MPS Leadership and DPS in Organizational Leadership.

It **dropped** AA Criminal Justice, AA General Studies, AA Health Sciences, BA Criminal Justice, BA Cybercrime, BA Elementary Education, BA English, BA Entrepreneurship, BA Financial Planning, BA Political Science, BA Special Education, BS Cybersecurity, BS Data Management, MA Curriculum & Instruction, MA Educational Leadership, MA Legal Studies, MBA Healthcare Management, MS Accounting, MS ABA, MS Health Administration and PhD Organizational Leadership.

Treat the added/dropped list as "differences from the prototype's earlier catalog". Confirm against the live catalog before using it as a list of real launches and retirements.

Known gaps:
- Renamed programs still link to old URLs (for example, BA in Leadership links to /bachelors/business-leadership).
- AA Military Studies, AA Organizational Management and BA Applied Psychology have no career or salary rows.
- The Lightcast CSV and the hub's integrative-learning list still use retired names, and there are no Lightcast embeds for the new names.
- The blog's doctoral list still shows EdD and PhD programs. Only the DPS is in the catalog.
- Existing blog and content-hub posts ("What can I do with an X degree", "X vs Y") for retired or renamed degrees will need redirects or rewrites. This repo doesn't track blog URLs, so that check is still to do.

## 5. Old roadmap items: implemented, changed or dropped

**Status key**
- **Built as a module**: the idea is now a reusable page section, not a standalone article.
- **Changed**: the idea survives in a different form.
- **Not addressed**: nothing for it in this repo.

### 2025 roadmap and priority list

| Old item | Status in Groundwork |
|---|---|
| University of Arizona connection explainer (top priority) | **Built as a module.** ACCR-01 accreditation band plus UA affiliation in trust strips and FAQs. The audit also recommends leading with the full name "University of Arizona Global Campus" for prospects. No standalone explainer page. |
| UAGC vs SNHU vs WGU comparison tool | **Changed, not shipped.** The homepage-v2 spec proposed a COMPARE strip against SNHU, WGU and Purdue. It was not carried into the current homepage. Competitor screenshots were captured for benchmarking only. |
| IACBE vs AACSB accreditation guide | **Mostly dropped.** IACBE appears only as a program fact (MBA). AACSB isn't mentioned anywhere. |
| No GRE required graduate programs | **Built as a module.** Becomes a trust point and FAQ line ("No standardized test required"). No feature page. |
| Transfer credit maximization calculator | **Changed.** Became the time-to-graduation calculator on the thank-you page (up to 90 bachelor's transfer credits, 9 master's), plus transfer cards in VP-01, persona paths and hub journey. |
| Financial Aid Navigator tool | **Changed.** Became the cost estimator, tuition band and "ways to save" modules. |
| Start dates and deadlines hub | **Built as a module.** START-01 with next dates and countdowns. No hub page. |
| How to apply step-by-step guide | **Changed.** HUB-JOURNEY and the thank-you next-steps modules. No standalone guide. |
| Admissions FAQ hub | **Changed.** FAQ-01 on every template, with schema. No hub page. |
| Talk to an advisor scheduler | **Changed.** CTA-01 four-path contact plus advisor team on the thank-you page. No scheduler. |
| Student success stories / "one story into 37 pieces" | **Built as a module.** TRUST-01 testimonials (video on organic pages), persona cards on paid pages. The repurposing system wasn't built. |
| 6-week intensive courses page | **Changed.** Course length is presented as a format fact: 5-week undergrad, 6-week grad. No research page. |
| Military education benefits guide | **Built as a module.** Military persona path, military pill and military RFI field. No guide. |
| True cost / ROI calculator | **Changed.** Cost estimator plus career and salary modules. No ROI study. |
| Research studies: Future of Work, employer study, rankings analysis, graduate outcomes study, hiring survey | **Not addressed.** |
| Masters "page 2 to page 1" and business program emergency (Q2 2025) | **Not addressed** as content. Grad programs get funnel data only. |
| Blog CTAs (implied in the funnel framework) | **Built** as a blog template with a contextual CTA and program filter. The audit says blog CTAs could add about 2,400 leads a year. |

### 2026 content roadmap (PDF)

| Old item | Status in Groundwork |
|---|---|
| SME articles | **Not addressed.** Only a suggestion for faculty "Person" schema. The prototype blog byline is still "UAGC Staff Member". |
| Research publications | **Not addressed.** |
| Webinar series | **Not addressed.** Simulated personas asked for a "family success webinar", which could become a topic idea. |
| Media refresh part 2 | **Not addressed.** The PhD vs doctorate post was rewritten as a template example only. |
| Student and alumni of the month | **Not addressed** as a program. Video testimonials only. |
| Content audit and refresh | **Changed.** The audit found organic clicks down 32 to 50% on key blog pages. It names AI Overviews as the likely cause but has no plan for them. |
| Content hub ("What can I do with an X degree") | **Not addressed**, and **now urgent** because of the degree changes. |
| Compliance reviews | **Changed.** The copy docs carry a claim-by-claim source audit (Jul 28, 2026). |
| Newsletter | **Changed.** The blog has a newsletter module, but the ESP endpoint is an open decision. |
| Social media and referral partnerships | **Not addressed.** |
| Blog redesign (assigned to Dentsu) | **Built**, in more detail than the PDF had: article template with TOC, contextual CTA, program filter, related articles and share buttons. |
| Personalization (blank in PDF) | **Built.** Persona paths on the homepage and hub, personalized thank-you page, and channel-specific landing variants in the A/B test. |

## 6. Facts to correct before any copy ships

- **Tuition**: the copy docs (verified Jul 2026) say $460 per undergrad credit and grad "from $600". BACKEND-REQUIREMENTS.md still says $485 and $625. CostEstimator.tsx hard-codes $295 bachelor and $485 master.
- **Aid**: "86% receive financial aid" should be "94% receive grant/scholarship aid" (2023–24 IPEDS).
- **Transfer**: "up to 90 credits". Drop "41.5 average" and "no cap". Master's transfer is up to 9 credits, not 12.
- **$250** is the Liberty Grant, not tuition assistance.
- "95,000+ alumni" needs a source. "Around the clock" support conflicts with the listed hours.

## 7. Metrics in Groundwork, for the growth comparison

- **GSC, whole uagc.edu domain, Apr 8 2025 to Apr 8 2026:** 1,730,192 clicks, 165.8M impressions, 1.04% CTR, average position 15.0.
- **Caution:** the old 0.056% CTR (45.7M impressions, 25.8K clicks) is a different, narrower scope. The new number includes student portal and login traffic. Do not compare them directly.
- **Organic decline, Apr–Oct 2025 vs Oct 2025–Apr 2026 (GSC clicks):** homepage −41.6%, Writing Center −31.8%, management blog −49.7%.
- **GA4, 12 months:** about 11.1M sessions and 348,285 conversions. Mobile is 60% of sessions. Organic: 1.57M sessions and 27,741 conversions. AI traffic: 21,458 sessions.
- **Leads, Oct 2025 to Mar 2026 vs Apr to Sep 2025:** undergrad 149,356 leads (−45%) and 2,629 enrollments (−32%). Grad 26,467 leads (−13%) and 698 enrollments (−30%). "Navigational" (brand/organic) traffic gave about 44% of enrollments.
- **Blog:** the PhD vs doctorate post had 148,831 landing sessions and 21 conversions.
- **Not in the repo:** GSC data after Apr 2026, GA4 data after Mar 2026, and any results from Phase 2 tests.
- **Current test:** the Omar A/B test (Optimizely 50/50, started Dec 1 2026, about 28 days) compares content-rich "optimized" pages to online-programs-v8, request-info-v5 and online-programs-v7. Its KPI is inquiry to app start and the 14-day decision rate. A scorecard is due early Jan 2027.

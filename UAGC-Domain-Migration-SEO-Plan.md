# UAGC → University of Arizona: SEO Domain Migration Plan

> **Status:** DRAFT v1.2 (Dec 11, 2026: added the interim naming phase, section 9.0; Dec 10: added section 6, pages to keep and drop). Companion to [UAGC-Strategy-2027.md](UAGC-Strategy-2027.md); section 0 is written so it can be pulled into that document as its own section.
> **Scope:** retiring the uagc.edu domain and brand and moving its search equity, content and entity signals to a University of Arizona property.
> **Chosen path:** the University hasn't confirmed the destination, so this plan is built on the option that is best for SEO: **a dedicated University of Arizona subdomain** (shown as `global.arizona.edu`, a placeholder name) with a 1:1 URL move. Merging into online.arizona.edu and a subfolder on www.arizona.edu are covered as alternatives in section 3, with what changes if one of them is chosen.

---

## 0. Summary for the 2027 strategy

uagc.edu is not just a website move, it is a **domain change plus a brand retirement**, which is the riskiest kind of migration. Redirects can carry rankings for non-brand pages, but they cannot carry demand for a name people stop searching for.

**What is at stake (Semrush US, Nov 2026):**
- ~40,000 ranking keywords and ~156,000 estimated monthly organic visits across uagc.edu and its subdomains.
- 6,162 referring domains and ~109,000 backlinks (Authority Score 57), including Wikipedia, Forbes, US News, NIH, Britannica, Healthline and wikiHow.
- About 62% of Search Console clicks in the top 1,000 queries are branded ("uagc", "university of arizona global campus", "ashford") (GSC export, Jul 2024 to Jul 2025).

**Non-negotiables:**
1. One-hop 301 redirects for every URL that has traffic, links or is indexed, page-to-equivalent-page, on every uagc.edu subdomain (and on the legacy ashford.edu chain), kept for **at least 3 years**, ideally permanently.
2. Change of Address in Search Console for **every** uagc.edu variant (www, apex and each subdomain), as Google's guidance now requires.
3. Decide which pages to keep and which to drop before mapping (section 6). Every dropped URL with traffic or links still gets a 301 to its nearest equivalent; 410 is the exception.
4. Move content 1:1 first, redesign and consolidate later. Never change domain, templates, URL structure and brand on the same day if it can be avoided.
5. A two-step name change (section 9.0). UAGC keeps its legal name for accreditation and Department of Education purposes until the official name change is approved, so the first step is an endorsed name ("[Pathway], provided by UAGC") and every page says plainly that the degree comes from the University of Arizona Global Campus. Only after approval does the bridge wording ("UAGC is now [new name], part of the University of Arizona") go on page, in titles and in structured data.
6. Benchmarks captured before launch and a monitored, staged cutover with a rollback plan.

**Expected impact:** plan for a 10% to 30% dip in non-brand organic traffic for 2 to 4 months after cutover, recovering by month 6 if redirects are clean. Branded "uagc" traffic will decline permanently as the name fades; the goal is to have the new brand capture that intent, not to keep it. The interim naming phase slows that fade: while "UAGC" stays in the endorsement and the legal name, old-name searches keep finding a matching page.

**Timeline:** ~6 months from decision to cutover, plus 12 months of post-move monitoring (section 13).

---

## 1. Baseline: what uagc.edu has today

### 1.1 Organic visibility trend (Semrush US database)

| Month | Ranking keywords | Est. organic traffic |
|---|---|---|
| Jul 2025 (audit) | ~140,000 | ~335,000 |
| Nov 2025 | 109,404 | 380,507 |
| Feb 2026 | 77,667 | 260,723 |
| Apr 2026 | 81,272 | 291,683 |
| Jul 2026 | 52,875 | 194,272 |
| Sep 2026 | 47,348 | 161,788 |
| Nov 2026 | 39,987 | 155,730 |

The domain has already lost 54% of its estimated traffic and 72% of its ranking keywords since July 2025, with the sharpest drops in Dec 2025 and May 2026. 93% of the keywords it still ranks for now show an AI Overview. The /online-degrees/ program pages are the exception: steady at about 6,900 visits a month even though their keyword count halved (source: the Dec 2026 growth check, [research/2026-12/growth-check-2025-vs-2026.md](research/2026-12/growth-check-2025-vs-2026.md)). That matters for the migration in two ways: (a) post-move dips must be measured against this downward trend, not against a flat line, or the migration will be blamed for decline it didn't cause; and (b) a migration is a chance to fix the causes (thin and duplicate pages, CTR problems from the 2025 audit) as long as those fixes are staged, not done on cutover day.

### 1.2 Where the traffic lives (by subdomain)

| Host | Keywords | Est. traffic | Share | What it is |
|---|---|---|---|---|
| www.uagc.edu | 29,056 | 78,133 | 49.3% | Marketing site, programs, blog, constitution pages |
| myuagc.uagc.edu | 397 | 46,341 | 29.2% | Student login portal (navigational) |
| writingcenter.uagc.edu | 5,259 | 15,338 | 9.7% | Writing Center guides (APA, thesis generator) |
| equella.uagc.edu | 3,435 | 9,019 | 5.7% | Curriculum PDFs (sample papers, guides) |
| student.uagc.edu | 714 | 8,030 | 5.1% | Student hub |
| apply.uagc.edu | 159 | 825 | 0.5% | Application |
| connect, portal, library, faq.library, allforms, content, china, admission, others | <1,000 each | <400 each | <1% | Utility and legacy hosts |

**Implication:** half of the organic traffic is not on www. The Writing Center, Equella PDFs and student portals are often owned by different teams and platforms and are the hosts most often forgotten in a migration. They must be in scope.

### 1.3 Top organic pages (Semrush US, by est. traffic)

| URL | Keywords | Est. traffic |
|---|---|---|
| myuagc.uagc.edu/ | 390 | 46,339 |
| /blog/what-difference-between-phd-and-doctorate | 1,308 | 27,828 |
| /blog/how-write-business-plan-step-by-step | 741 | 8,962 |
| student.uagc.edu/ | 391 | 7,744 |
| writingcenter.uagc.edu/thesis-generator | 467 | 6,379 |
| /blog/the-psychology-behind-the-5-love-languages | 577 | 5,132 |
| www.uagc.edu/ (home) | 166 | 3,791 |
| /blog/43-examples-corporate-wellness-programs | 647 | 3,340 |
| writingcenter.uagc.edu/apa-citing-within-your-paper | 621 | 2,786 |
| writingcenter.uagc.edu/summary-vs-analysis | 111 | 2,462 |
| /blog/what-are-smart-goals | 552 | 2,206 |
| equella …/Sample Case Study Analysis.pdf | 272 | 2,168 |
| /online-degrees | 328 | 1,955 |

The informational blog and Writing Center content is a large non-brand asset that survives a brand change well, as long as every URL is redirected to its exact equivalent. Program pages (from the GSC `Pages.csv` export) are the revenue pages: /online-degrees/masters, /masters/business-administration, /bachelors, /masters/psychology lead clicks.

### 1.4 Backlink profile

| Metric | uagc.edu | arizona.edu |
|---|---|---|
| Authority Score | 57 | 71 |
| Referring domains | 6,162 | 170,017 |
| Backlinks | 108,904 | 16,993,550 |
| Follow / nofollow | 49,797 / 59,105 | — |

Highest-authority referring domains to uagc.edu include wikipedia.org (17 links), forbes.com (283), yahoo.com (293), wikihow.com (111), bing.com, nih.gov, britannica.com, usnews.com, healthline.com, medicalnewstoday.com, cornell.edu and springer.com. These are the outreach priority list (section 10).

### 1.5 Brand dependence

From the GSC query export (top 1,000 queries, Jul 2024 to Jul 2025), 203 queries containing "uagc", "global campus", "arizona" or "ashford" produced 7,281 of 11,831 clicks (62%). Top examples: "uagc masters programs", "university of arizona global campus degrees", "uagc mba", "uagc". Redirects will pass equity for these pages, but search volume for the old name will shrink after the rebrand. Section 9 covers how to capture it.

### 1.6 Things already in place
- UAGC media is already served from `uagcmedia.static.arizona.edu` (e.g., the 2026-2027 Academic Catalog PDF), so the asset CDN is already on arizona.edu.
- `www.arizona.edu/uagc` exists as the university's explainer page; it should become the bridge page during the transition.
- Ashford University was renamed to UAGC in 2020; ashford.edu URLs already redirect to uagc.edu. That chain must be flattened (section 4.5).

---

## 2. Roles and owners

| Workstream | Owner (to assign) | Notes |
|---|---|---|
| Migration lead and go/no-go | Digital / SEO lead | Single accountable owner |
| URL inventory and redirect map | SEO + web dev | Sections 4-5 |
| Platform, DNS, TLS, server redirects | Web ops / U of A IT | Edge or server-level 301s, not JS or meta refresh |
| Student portals, Writing Center, Equella, library | Each platform owner | Often separate vendors; get them on the plan early |
| Content and brand copy | Content team + Marketing | Dual-brand messaging |
| Analytics, GSC, Bing, Semrush tracking | Analytics | Section 12 |
| Entity and listings (GBP, Wikipedia, Wikidata, directories) | Marketing / Comms | Section 9 |
| Compliance and accreditation disclosures | Compliance / Legal | HLC and state authorization language must stay accurate on every program page |
| Paid media | Paid search team | Update final URLs on cutover day so ads don't hit redirects |

---

## 3. Destination: dedicated subdomain (chosen), with two alternatives

UAGC is still described by the University as a separately accredited institution and business unit (arizona.edu/uagc). Arizona Online already exists at **online.arizona.edu** (~23,000 keywords, ~261,000 est. monthly visits) and targets many of the same "online bachelor's / master's in X" terms.

| Option | Example | SEO pros | SEO cons | Search Console |
|---|---|---|---|---|
| **A. Dedicated subdomain** (recommended if UAGC stays a separately accredited unit) | global.arizona.edu | Clean 1:1 path mapping; easiest rollback; Change of Address fully supported; keeps UAGC degrees distinct from Arizona Online | Subdomains build their own ranking history; some arizona.edu authority shares, but not automatically | Domain-level property; CoA supported |
| **B. Merge into online.arizona.edu** | online.arizona.edu/… | One online brand, combines link equity with an already strong host | Program overlap creates cannibalization and forces consolidation decisions; many-to-one redirects; harder rollback; compliance risk if two accredited entities share pages | CoA supported to a domain-level property; mapping is not 1:1 |
| **C. Subfolder on main site** | www.arizona.edu/global/ | Strongest immediate authority inheritance from www.arizona.edu | Needs the main site's CMS, templates and governance; slower changes; path-level target | CoA supports moving a domain to a path on another domain, but you can't use a path-level property as the source; set up the www.arizona.edu domain property as target |

**Decision for this plan:** Option A. Why it is the best SEO path: it allows a path-for-path 1:1 move (the single biggest predictor of a clean migration), Change of Address fully supports it, each host can be rolled back on its own, and it avoids competing with Arizona Online's ~261K monthly visits for the same program keywords. It still sits on arizona.edu, so it gains brand trust and internal links from the University. Revisit only if the University decides to fully merge UAGC into Arizona Online academically.

**If the University picks an alternative:**
- **B (merge into online.arizona.edu):** everything in this plan still applies, but add the consolidation phase in section 7 *before* final redirect maps, expect a deeper and longer dip (many-to-one redirects), and treat rollback as harder. Section 7 covers the program-by-program keep/merge/retire decisions for overlap with Arizona Online; section 6 covers what to keep and drop on uagc.edu itself.
- **C (subfolder on www.arizona.edu):** same redirect, entity and monitoring steps. Change of Address targets the www.arizona.edu domain property; paths become `/global/...`; the main site's CMS, robots.txt, sitemaps and release process govern the new section, so get the U of A web team's change calendar early.

Whichever is chosen, also decide now:
- Final brand name and how "Global Campus" appears (affects titles, schema, GBP, Wikipedia).
- Hostnames for every uagc.edu subdomain in section 1.2 (e.g., myuagc → my.global.arizona.edu, writingcenter → writingcenter.global.arizona.edu, or into lib/writing resources on arizona.edu).
- Whether `uagc.edu` stays registered permanently (it must; see section 11).

---

## 4. Pre-migration inventory and benchmarking (T-24 to T-12 weeks)

### 4.1 Build the complete URL inventory
Combine and dedupe every URL from:
- Full crawl of every uagc.edu host (Screaming Frog, Sitebulb or Semrush Site Audit), including PDFs, images and JS-rendered URLs.
- XML sitemaps (current blog sitemap alone lists 437 URLs).
- Google Search Console Pages export for each property, 16 months, plus the Bing Webmaster Tools equivalent.
- GA4 landing pages, 13+ months.
- Semrush Organic Pages and Backlinks "Indexed pages" (any URL with a link, even 404s).
- Server logs (last 90 days) to catch URLs bots and users still hit that crawlers miss.
- Paid media final URLs, email templates, QR codes on print, partner and employer portals, social bios.
- Legacy ashford.edu URLs that currently redirect to uagc.edu.

### 4.2 Tag each URL
For each URL record: host, status code, indexability, canonical, organic clicks and impressions, sessions, conversions (RFI/apply), referring domains, top query, content type (program, blog, writing guide, PDF, utility, legal/disclosure) and owner.

Priority tiers:
- **P1:** has conversions, top 500 by clicks, or ≥5 referring domains. Hand-mapped and hand-tested.
- **P2:** any organic traffic or any backlink. Mapped by rule, spot-tested.
- **P3:** indexed, no traffic, no links. Mapped by rule or to closest parent.
- **Retire:** no traffic, no links, no business need. Still redirect to the closest relevant parent; use 410 only when the page passes the 410 test in section 6.4.

These tiers set how carefully a URL is tested. Whether a page moves at all, and where a dropped page goes, is decided in section 6.

### 4.3 Capture benchmarks (freeze a snapshot)
Save to the repo or a shared drive, dated:
- GSC: clicks, impressions, CTR and position by page and by query, per property, last 16 months.
- GA4: organic sessions, RFIs, applications by landing page.
- Semrush: Position Tracking project with ~500 keywords (brand, program, blog, Writing Center), set up on **both** the old domain and the new host **before** launch; Organic Research and Backlink exports.
- Rendered HTML and screenshots of the top 100 pages (titles, metas, H1, schema, internal link counts).
- Core Web Vitals (CrUX) for key templates.
- Index coverage counts per property.
- AI answer engine baseline: how ChatGPT, Google AI Overviews, Perplexity, Gemini and Copilot describe "UAGC" and "University of Arizona Global Campus" for ~25 prompts (Semrush AI prompt tracking can automate this).

### 4.4 Fix before you move
Fix on uagc.edu first, so problems aren't carried over:
- Existing redirect chains and loops; 4xx pages that have backlinks.
- Duplicate content and canonical conflicts.
- Orphaned pages that matter.
- Mixed or missing structured data.

Don't do large rewrites, URL restructures or template redesigns in the same window as the domain change.

### 4.5 Flatten the Ashford chain
Today: `ashford.edu/x → uagc.edu/x`. After the move, without changes, that becomes a two-hop chain `ashford.edu/x → uagc.edu/x → new/x`. Update ashford.edu rules to point straight at the final URL, and keep ashford.edu registered.

---

## 5. URL mapping and 301 redirect strategy

### 5.1 Rules
- **301 (or 308), server-side or at the CDN edge.** No JavaScript redirects, meta refresh or 302s for permanent moves.
- **One hop.** Every old URL goes directly to its final destination. Check that the destination returns 200, is indexable and is self-canonical.
- **Like for like.** Map each page to its exact equivalent. Don't send everything to the new homepage; Google treats mass homepage redirects as soft 404s and the equity is lost.
- **Keep paths where possible.** With option A, mirror the path: `www.uagc.edu/online-degrees/masters/psychology → global.arizona.edu/online-degrees/masters/psychology`. Path-preserving rules are simpler, less error-prone and make rollback easy.
- **Preserve query parameters** that change content (pagination, filters) and pass through UTM parameters; drop session IDs.
- **Handle variants:** http and https, www and apex, trailing slash, upper case and `index.html` all resolve to the single final URL in one hop.
- **PDFs and images:** redirect Equella PDFs and image URLs that have backlinks or image-search traffic. Use the HTTP `Link: <…>; rel="canonical"` header on moved PDFs.
- **Login and app hosts** (myuagc, student, apply, portal, connect): redirect hostname to hostname; coordinate with SSO/identity so logins and deep links keep working. Students bookmark these; they are 34% of current organic traffic.
- **Retired content:** redirect to the closest relevant replacement (e.g., a retired program to its parent degree-level page with a short notice). Use 410 only when content must be removed.

### 5.2 Redirect map format
One CSV per host, version-controlled:

`old_url, new_url, status (301), tier (P1/P2/P3), type (1:1 / merged / retired), owner, tested (Y/N), test_date`

### 5.3 Testing
- Staging: crawl the full old-URL list against staging rules and confirm 100% of P1 and P2 return a single 301 to a 200.
- Launch day: run the same list against production within the first hour, then daily for the first week.
- Weekly for 3 months: crawl the old URL list; any 404, chain or loop is a P1 bug.

### 5.4 How long to keep redirects
Google's tool forwards signals for 180 days and asks to keep redirects at least that long, longer if old URLs still get search traffic. Google's general site-move guidance says at least a year. Because backlinks from Wikipedia, Forbes, news and partner sites will keep pointing at uagc.edu for years, **keep the redirects permanently** (the cost is a small redirect server or CDN rule set and the domain registration).

---

## 6. Pages to keep and pages to drop

The move is the cheapest moment to stop carrying dead weight, and the easiest moment to throw away equity by accident. This section decides, group by group, which pages move as they are, which get fixed later, and which are dropped, plus where every dropped URL goes.

"Drop" means the page stops existing as its own page. Its URL still gets a 301 to the nearest equivalent unless it passes the 410 test in 6.4. A seed inventory of about 170 named URLs with a decision for each is in [research/2026-12/migration-keep-drop-inventory.csv](research/2026-12/migration-keep-drop-inventory.csv).

### 6.1 How importance is scored

Each URL gets 0, 1 or 2 points on five signals (maximum 10).

| Signal | 2 points | 1 point | 0 points | Source |
|---|---|---|---|---|
| Organic traffic | 100+ Search Console clicks a month, or a top 500 page | Any clicks in the last 16 months | None | GSC page export (16 months), Semrush Organic Pages |
| Rankings and links | 10+ referring domains, or a top 10 ranking for a non-brand term | 1 to 9 referring domains, or any top 100 ranking | None | Semrush Backlinks "Indexed pages", GSC Links |
| Conversion role | Program, degree-level hub, tuition, admissions, apply or RFI page | Lands sessions that later submit an RFI or application | None | GA4 landing pages with `request_information_submit` or `application_submission` |
| AI and entity value | About, accreditation, leadership, name-change and other pages that define the institution, or a page cited in AI answers | Ranks on queries that show an AI Overview | None | SEO Intelligence Platform AI visibility run, Semrush SERP features |
| Still valid | Live program or current, accurate content | Needs an update (renamed program, dated facts, CTA to a retired program) | Retired program, ended partnership or event, duplicate URL | Live catalog (Dec 8, 2026), [degree gap list](research/2026-12/degree-gap-list.md) |

**Always keep, whatever the score:** compliance and consumer disclosures, accreditation and state authorization pages, student portals and services, teach-out pages (for example Former Rockies students) and anything Legal or Compliance says must stay.

**AI signal caveat:** the Dec 7, 2026 AI visibility run found UAGC in 0 of 36 answers and 0 of 557 citations, so no page earns 2 points for AI citations today. The AI signal currently favors the entity pages that answer engines need to learn the new name (section 9.5).

| Decision | Rule | What happens | Testing priority (4.2) |
|---|---|---|---|
| **Protect** | 7+ points, or a conversion page that is still valid | Move 1:1, unchanged on cutover day | P1: hand-mapped, hand-tested, in Position Tracking |
| **Keep** | 4 to 6 points | Move 1:1 | P1 or P2 |
| **Keep, fix later** | 2 to 3 points, or strong traffic or links but "still valid" is 1 | Move 1:1, then refresh, merge or retire in the second wave (T+8 weeks or later) | P2 |
| **Drop: 301** | "Still valid" is 0 (retired, duplicate, ended), but it has any traffic, links or indexing | Remove the page and 301 it to the nearest equivalent | P1 if it has links, otherwise P2 |
| **Drop: 410** | Passes every condition in 6.4 | Return 410 Gone | Listed separately, reviewed by SEO and Compliance |

A retired product is not a reason to drop an informational page. If a blog post ranks on its topic, the URL stays and only its content and CTA change (6.5).

### 6.2 Inventory by page group

Counts are approximate (Dec 7, 2026 crawl of 2,246 URLs on www, plus Semrush for the other hosts). Visits are Semrush US estimates for Nov 2026 unless marked GSC.

| Page group | Approx. URLs | Evidence | Decision | Redirect handling |
|---|---|---|---|---|
| Homepage, /online-degrees and the four degree-level hubs | 6 | Homepage has 1,561 referring domains; /online-degrees has 198 and ~2,000 visits; /doctoral and /masters each drew ~775 GSC clicks in the last 90 days | **Protect** | Path for path |
| Live program pages (57 programs plus the Post-Bacc Teaching Certificate) | 58 | The revenue pages: 13,186 GSC clicks on /online-degrees/ in Aug to Nov 2026 | **Protect**, including renamed programs on their current slugs (/bachelors/psychology now serves Applied Psychology) | Path for path. Don't rename slugs during the move |
| Tuition, financial aid, admissions, transfer, military, accreditation, contact, transcript request | ~40 | Conversion and compliance; /tuition-financial-aid has 63 referring domains; transcript request ~490 visits | **Protect** | Path for path |
| Student and app hosts: myuagc, student, apply, connect, portal, allforms, library, faq.library | 8 hosts | ~34% of organic traffic, almost all navigational | **Protect** | Host to host, path and query preserved, tested with SSO |
| Blog posts with traffic or links | ~200 of ~440 | 55,284 GSC clicks Aug to Nov 2026; PhD vs doctorate post ~27,700 visits; ten posts with 100+ referring domains | **Protect** (top ~25), **Keep** (rest) | Path for path. Update CTAs after the move |
| Blog posts with no clicks in 16 months and no links | ~150 to 200 (to confirm) | No traffic, no links | **Drop: 301** to the closest post or category, or **410** if nothing related exists | Prune at least 8 weeks before cutover (6.6) |
| Writing Center guides | ~150 | ~15,300 visits; thesis generator ~6,400; eight pages with 125+ referring domains | **Protect** (top ~30), **Keep** (rest) | Path for path on its own host. **Fix first:** Semrush sees many of these URLs answering 302 (see 6.3) |
| Equella PDFs, templates and interactive tutorials | Thousands; ~60 with traffic or links | ~9,000 visits; Sample Case Study Analysis PDF ~2,200 | **Keep** those with traffic or links; leave the rest behind login and out of the index | Move public files to a stable public path (Writing Center or library files) and 301 each one. Add a `rel="canonical"` header on PDFs |
| Constitution study pages | ~10 | /constitution/preamble ranks for 714 keywords | **Keep** | Path for path |
| About, leadership, faculty and press releases | ~150 | Entity and expertise signals for AI answers; leadership and faculty profiles have 36 to 89 referring domains each | **Keep** current people and all releases; departed faculty **Drop: 301** to /about/faculty | Path for path |
| Partnerships (corporate, academic, organizations) | ~80 | /partnerships/academic 147 referring domains; Knight-Swift 104 | **Keep** active partners; ended ones **Drop: 301** to /partnerships/corporate | Path for path |
| Events | ~20 | Teaching and Learning Conference has 87 referring domains | **Keep** recurring events; past one-off events **Drop: 301** to the events page | Path for path |
| Retired programs and archived program slugs | ~15 | Retired since summer 2025; several return 403 today | **Drop: 301** | Named in 6.3 |
| `-v2` and other duplicate program URLs | ~30 | Split signals; /masters/business-administration-v2 had 939 GSC clicks in Jul 2024 to Jul 2025 | **Drop: 301** to the one live slug | Named in 6.3 |
| Old specialization `-desc` pages, retired emphases, degree quiz results | ~40 | Little traffic; some still indexed | **Drop: 301** to the parent program or hub | Named in 6.3 |
| Legacy brand hosts and paths (Forbes School, ashford.edu, success., cloud.mail., china., /home, /user/login) | ~15 + hosts | Links but no current content | **Drop: 301**, one hop | Named in 6.3 |
| Pages already noindexed or blocked (44 noindex, 214 blocked in the Dec 7 crawl) | ~260 | Not in the index today | Review one by one: **Keep** and unblock if valuable, otherwise **Drop: 301** or **410** | Decide before mapping |
| Internal search, filter and parameter URLs, staging and test pages, print views | n/a | No search value | **Drop: 410**, or leave them out of the map if they were never linked or indexed | Not migrated |

### 6.3 Dropped URLs and where they go

Targets are paths on the new host. With option A they mirror today's paths, so `/online-degrees/masters/community-health` means `global.arizona.edu/online-degrees/masters/community-health` (placeholder host).

**Retired and archived programs**

| Old URL (www.uagc.edu) | Why it's dropped | Handling | Target |
|---|---|---|---|
| /online-degrees/masters/public-health | MPH retired; returns 403 today and lost all impressions in December | 301 | /online-degrees/masters/community-health |
| /online-degrees/bachelors/sociology and /online-degrees/bachelors/sociology-archived | BA Sociology retired Nov 2026; the archived URL returns 403 | 301, both straight to the target | /online-degrees/bachelors/social-science (BA Applied Social Science) |
| /online-degrees/doctoral/psychology-archive and the PsyD and PhD Psychology pages | Retired; the archive returns 403 | 301 | /online-degrees/doctoral/organizational-leadership (DPS) |
| PhD Education, PhD Human Services and PhD Organizational Development and Leadership pages, /online-degrees/specializations/standard-doctorate-organizational-development-leadership-program (and its `-desc` page) | Retired; the specialization page had 1,164 GSC clicks in Jul 2024 to Jul 2025 | 301 | /online-degrees/doctoral/organizational-leadership |
| /online-degrees/specializations/sport-performance-psychology | Specialization of a retired program; 1,535 GSC clicks in Jul 2024 to Jul 2025 | 301 | The live page that now teaches it: the DPS Performance Psychology specialization, unless the 2026–27 catalog places it under the MA Psychology (to confirm) |
| MSN page | Retired | 301 | /online-degrees/masters (no like-for-like master's in nursing; the hub shows the health programs) |
| /online-degrees/associate/early-childhood-education-archived | Archived duplicate; returns 403 | 301 | /online-degrees/associate/early-childhood-education |
| /online-degrees/courses/elementary-education-certificate and /secondary-education-certificate | Old certificate pages; the apex version has 160 referring domains | 301 | The Post-Bacc Teaching Certificate page |
| /online-degrees/specializations/*-desc (for example higher-education-desc, homeland-security-desc) | Old description pages | 301 | The parent program page |
| /online-degrees/emphasis/* for emphases no longer offered | Retired options | 301 | The parent bachelor's program. Live emphases (for example public-relations) stay |
| /online-degrees/find-your-degree/* | Thin quiz-result pages | 301 if linked, otherwise 410 | /online-degrees |

**Duplicate program URLs (`-v2` and similar)**

Every `-v2` slug collapses into its single live slug, whichever one the live site treats as canonical today. The gap list shows the pattern already works for /masters/accounting-v2. Known ones: masters/business-administration-v2, masters/psychology-v2, masters/human-resource-management-v2 and human-resources-management-v2, masters/technology-management-v2, masters/information-systems-management-v2, masters/criminal-justice-v2, masters/organizational-management-v2, masters/instructional-design-technology-v2, bachelors/marketing-v2, bachelors/psychology-v2, bachelors/finance-v2, bachelors/project-management-v2, bachelors/health-information-management-v2, bachelors/homeland-security-emergency-management-v2, bachelors/health-human-services-v2, bachelors/applied-behavioral-science-v2, bachelors/business-leadership-v2, bachelors/organizational-management-v2, bachelors/liberal-arts-v2, bachelors/early-childhood-education-v2, bachelors/early-childhood-education-administration-v2, bachelors/child-development-v2, bachelors/criminal-justice-v2. Also merge /masters/human-resource-management and /masters/human-resources-management into one.

**Broken URLs that still have links (reclaim now, before the move)**

| Old URL | Problem today | Handling | Target |
|---|---|---|---|
| equella …/Integrating Research.zip/story.html and story_html5.html | 404; 104 and 97 referring domains | 301 | writingcenter /integrating-research |
| equella …/The Research Process.zip/story_html5.html | 404; 44 referring domains | 301 | The library's research guide |
| equella.uagc.edu/ | 403; 102 referring domains | 301 | The Writing Center home |
| Writing Center guides answering 302 (introductions-conclusions 195 referring domains, writing-a-thesis 144, apa-citing-within-your-paper 130, academic-voice 128, apa-formatting-microsoft-word 127, the Writing Center home and about 20 more) | A 302 is temporary, so link equity may not pass, and after the move it becomes a two-hop chain | Find what the 302 does (login check, A/B test or trailing-slash rule) and serve 200, or a 301 if the URL really moved | Same path |
| Yellow Ribbon military page | 403 | Restore it (military benefits are a compliance and conversion page); if it is truly gone, 301 | /military |
| Two blog posts returning 403 (in the Dec 7 crawl) | 403 | Restore, or 301 | The closest related post |

**Legacy hosts and paths**

| Old URL | Handling | Target |
|---|---|---|
| uagc.edu (apex), http:// variants, /home | 301, one hop | New homepage |
| /forbes-school-of-business-and-technology and /thought-leader-summit (554 backlinks, already a 301) | 301, one hop (flatten the existing redirect) | The current business college page |
| ashford.edu/* | 301, one hop (section 4.5) | The final new URL, not uagc.edu |
| /user/login, /user/register (~700 visits, Drupal account pages) | 301 | The new student login host; never index these |
| success.uagc.edu/aon (68 referring domains) | 301 | The matching corporate partnership page, otherwise /partnerships/corporate |
| cloud.mail.uagc.edu/financial-aid-resources, /apply (email platform pages that got indexed) | 301 | /tuition-financial-aid and the apply host. Noindex the email platform's pages from now on |
| china.uagc.edu | 301 | New homepage, or an international admissions page if one exists |

### 6.4 The 410 test

Use 410 only when **all** of these are true. Otherwise 301 to the nearest equivalent.
1. No organic clicks in the last 16 months (GSC) and no sessions from search in GA4.
2. No referring domains (Semrush, GSC Links) and no internal links that matter.
3. No relevant page to send people to (a 301 to the homepage or a hub that doesn't answer the same need is a soft 404, which is worse than an honest 410).
4. SEO and Compliance both sign off. Or: Legal says the content must disappear, in which case it's 410 regardless of 1 to 3.

Typical 410s: expired campaign and test landing pages, internal search and filter URLs that got indexed, thin blog posts with no traffic, no links and no related post.

### 6.5 Content that stays even though its program is gone

| Page | Why it stays | Change after the move |
|---|---|---|
| /blog/what-difference-between-phd-and-doctorate | Top blog page (~27,700 visits, 163 referring domains) | Rewrite to lead to the DPS (degree gap list, P1) |
| /blog/what-sociology and /blog/sociology-vs-psychology-which-bachelors-degree | ~540 and ~110 visits; ranks on the topic, not the program | CTA to BA Applied Social Science and BA Applied Behavioral Science |
| /blog/what-professional-studies-degree and /blog/what-mps-degree-master-professional-studies-degree-guide | Now support the DPS and MPS programs | Add links to the DPS, MPS Leadership and MPS Community Health |
| /blog/what-is-a-masters-in-education, PhD-era doctoral posts | Informational demand | Replace CTAs that point to retired programs |

### 6.6 When to do it

- **Drop and merge on uagc.edu first**, in the "Fix and map" phase (T-16 to T-8 weeks) and at least 8 weeks before cutover. Any dip from pruning is then measured on its own, and cutover day is a pure 1:1 move.
- **At cutover, rewrite those redirects to the final URL.** The old URL goes straight to the new host in one hop, never uagc.edu → uagc.edu → new host.
- **"Keep, fix later" work waits** until the move has stabilized (T+8 weeks or later), the same as the consolidation wave in section 7.
- **Score the full inventory privately.** The CSV in the repo is a seed built from public-safe signals (Semrush estimates, referring domains, live/retired status). The final scoring adds the 16-month GSC page export and GA4 key events per landing page; per-page conversion counts are lead data, so keep the scored sheet off this public repo.

---

## 7. Content consolidation (only if needed)

Required if option B (merge with Arizona Online) is chosen; optional otherwise.

1. Build an overlap matrix: every UAGC program and Arizona Online program targeting the same degree/topic, with traffic, rankings, conversions and accreditation owner.
2. For each overlap decide: **Keep both** (genuinely different programs; differentiate titles, H1s and intent), **Merge** (combine the best content on the stronger URL, 301 the weaker one to it) or **Retire**.
3. Consolidate blog content on the same topic the same way; keep the URL with the most links and traffic.
4. Do consolidation in a **second wave**, 6 to 8 weeks after the domain move stabilizes, so any drop can be attributed to one change.
5. Compliance review on any merged program page so disclosures and accreditation statements are correct.

---

## 8. On-site technical checklist for the new property

| Element | Action |
|---|---|
| **Canonicals** | Every new page self-canonical on the new host. Old site must not canonical to itself after cutover (it's redirecting). No cross-host canonicals to uagc.edu anywhere. |
| **Internal links** | Rewrite all internal links, nav, footers, breadcrumbs, hreflang and canonical tags to absolute new URLs. Internal links must not rely on redirects. Search the database and templates for `uagc.edu` hard-codes. |
| **XML sitemaps** | New sitemaps listing only new 200 URLs, submitted in the new GSC/Bing properties. Also keep a temporary sitemap of the **old** URLs submitted on the old property for 4 to 8 weeks so Google recrawls them and finds the redirects faster. |
| **robots.txt** | New host: allow crawling (check staging `Disallow: /` and `noindex` are removed at launch). Old host: **do not block** crawling, or Google can't see the redirects. Point robots.txt Sitemap lines to new sitemaps. |
| **Staging** | Password-protect staging rather than only `noindex`, so nothing leaks into the index. |
| **hreflang** | uagc.edu has no meaningful localized versions (china.uagc.edu has ~3 visits). If any language variants exist, map hreflang clusters to new URLs together, and make return links reciprocal. Otherwise not needed. |
| **Structured data** | Update `CollegeOrUniversity`/`EducationalOrganization` schema: new `name`, `url`, `logo`; `alternateName` for "UAGC", "University of Arizona Global Campus" and "Ashford University"; `parentOrganization` = University of Arizona; `sameAs` to Wikipedia, Wikidata, LinkedIn, social profiles. Update `Course`/`EducationalOccupationalProgram`, `BreadcrumbList`, `FAQPage`, `Article` (publisher) and `Event` markup to the new URLs and name. Validate with Rich Results Test. |
| **Titles and meta** | Keep titles for non-brand pages stable through cutover. For branded pages, use the dual-brand pattern in section 9 for 6 to 12 months. |
| **Analytics** | GA4 on the new host on day one; cross-domain settings if login and apply hosts differ; annotate the cutover date. Preserve UTM conventions. |
| **Performance** | Match or beat current Core Web Vitals on new templates; a slower site on a new domain compounds the dip. |
| **Media URLs** | Already on uagcmedia.static.arizona.edu; confirm image URLs in content don't change, and if they do, redirect them. |
| **Feeds, APIs, embeds** | Update RSS feeds, catalog links, embedded forms, chat widgets and tracking pixels. |
| **Email/DNS** | Keep `uagc.edu` MX records and mail until the student and staff mail transition is done; the website move must not break email. |
| **Security** | TLS on every redirect host (https old URLs must redirect without certificate errors). HSTS is fine; don't add a 'preload' change mid-migration. |

---

## 9. Brand and entity transition

Redirects move URLs. The **entity** (what Google, Bing and AI assistants believe UAGC is) has to be moved separately.

### 9.0 Interim naming: the endorsement phase (added December 11, 2026)

University guidance from the rebrand project (December 2026): UAGC has to keep its name for legal and accreditation reasons until an official name change is in place with its accreditors and the Department of Education. Until then the new offer is named through an endorsement, for example "Pathway B provided by UAGC" (pathway names are placeholders), and it must be clear that the pathway leads to a degree from the University of Arizona Global Campus.

So the name moves in two steps, and the domain move is a separate event that can land in either one:

| | Step 1: endorsed (interim) | Step 2: official name change |
|---|---|---|
| Starts | When the new offer names go public | When accreditors and the Department of Education approve the change (date unknown) |
| Offer name on page | "[Pathway], provided by UAGC" | "[New name]", with "formerly UAGC" for 6 to 12 months |
| Institution named as degree-granting | University of Arizona Global Campus, on every program and pathway page | [New name] |
| Title pattern | `Online MBA: [Pathway], provided by UAGC` | `Online MBA \| [New name] (formerly UAGC)` |
| Organization schema | `name` and `legalName` stay "University of Arizona Global Campus"; the pathway is a program or `brand`, with UAGC as `provider` | `name` changes; UAGC and Ashford move to `alternateName` (section 8) |
| Wikidata, Wikipedia, IPEDS, College Scorecard, HLC, state authorization, Google Business Profile | Don't rename. They follow the legal name. Add the University of Arizona relationship and the new website only | Rename (9.2 to 9.4) |
| Accreditation and disclosure copy | Unchanged legal name | Updated with Compliance sign-off |

Rules for the interim:
- **Say who grants the degree.** One standard line near the top of every pathway and program page and in the FAQ: "[Pathway] is provided by the University of Arizona Global Campus (UAGC). Graduates earn a degree from the University of Arizona Global Campus." Compliance approves the wording once, and templates reuse it.
- **Never imply a University of Arizona degree.** Titles, meta descriptions, ad copy and schema must not let a pathway read as a degree from the University of Arizona itself. This is a compliance rule first and an SEO rule second: AI answers repeat whatever the page implies.
- **Keep "UAGC" indexable.** The endorsement keeps "UAGC" and "University of Arizona Global Campus" in titles and body copy, which protects the roughly 62% of top-query clicks that are branded. Don't strip the name early.
- **Hold the entity rename.** Sections 9.2 to 9.4 run at step 2, not at cutover. Updating Wikidata, directories or business profiles to a name the accreditor hasn't approved creates conflicting facts that search engines and AI answers will pick up.
- **Expect two title waves.** Templates need a single setting for the name pattern so step 2 is one change, and Position Tracking should annotate both dates.
- **Track both names.** Add the pathway names, the endorsement wording and the degree-granting line to brand-fact and AI-visibility monitoring from the day they go public.

If the domain cutover comes before approval, the new host launches in step 1 wording and everything in sections 4 to 8 and 11 still applies. If approval comes first, steps 1 and 2 collapse and the bridge wording in 9.1 goes live at cutover.

### 9.1 On-site messaging (bridge period, 6 to 12 months, from the official name change)
- Applies from step 2 in 9.0. Before the official name change, use the endorsement wording instead.
- Global banner and homepage module: "University of Arizona Global Campus (UAGC) is now [New Name], part of the University of Arizona." Link to a permanent **"About our name change"** page on the new site.
- Dual-brand titles on brand and program pages, e.g. `Online MBA | [New Name] (formerly UAGC)`, then drop "formerly UAGC" after search volume for the old name falls.
- Keep "UAGC" and "University of Arizona Global Campus" in body copy and FAQs ("Is UAGC still accredited?", "What happened to UAGC?", "Is my UAGC degree still valid?") so the new pages rank for old-name queries.
- Update `www.arizona.edu/uagc` as the University-side bridge page, linking to the new home.

### 9.2 Knowledge Graph and entity sources
- **Wikidata:** update the item's official website, add the new name as a label/alias with start date, keep UAGC and Ashford as former names. Google draws heavily on Wikidata.
- **Wikipedia:** the article "University of Arizona Global Campus" needs a renamed or updated article and corrected official website. Because of COI rules, the institution shouldn't edit directly: post a sourced edit request on the article's Talk page with the press release and official announcements.
- **Google Knowledge Panel:** after the new site is live, claim/verify the panel through Google's process and suggest name, website and logo changes; it updates faster once Wikidata, Wikipedia and the site agree.
- **Press:** a University of Arizona press release on news.arizona.edu announcing the name and URL change gives Google and news outlets a citable, authoritative source.

### 9.3 Google Business Profile and local listings
- Update every UAGC Google Business Profile (name, website, categories, description). A name change may trigger re-verification; schedule it.
- Update Apple Business Connect, Bing Places, Yelp, BBB (bbb.org links to uagc.edu today), and LinkedIn, Facebook, Instagram, YouTube, X and TikTok names, handles (where allowed) and bio links.

### 9.4 Education directories and data sources
Request updates for: IPEDS/College Navigator and College Scorecard (via the Department of Education reporting process), US News, Niche, College Board BigFuture, Peterson's, OnlineU, GI Bill Comparison Tool (VA), Military/DoD MOU listings, state authorization (SARA) listings, HLC listing, Common App or other application portals, and employer tuition-benefit partners. Many of these feed AI answer engines and knowledge panels.

### 9.5 AI answer engines (ChatGPT, Google AI Overviews and AI Mode, Gemini, Perplexity, Copilot)
- These models learn from Wikipedia/Wikidata, news, directories and crawlable pages; consistent naming across those sources is the main lever.
- Publish a clear, crawlable "About [New Name]" page with a short factual history (Ashford → UAGC 2020 → [New Name]), accreditation and parent institution, and the `alternateName` schema above.
- Make sure the new host doesn't block AI crawlers (GPTBot, OAI-SearchBot, PerplexityBot, Google-Extended, Bingbot) in robots.txt unless that's a deliberate University policy.
- Track 25 to 50 prompts monthly (section 12) and expect a lag of several months before answers use the new name.

### 9.6 Paid search during the bridge
Bid on "uagc" and "university of arizona global campus" terms pointing to the new site to hold the branded SERP while organic catches up; this also protects against competitors bidding on the retiring name.

---

## 10. Backlink reclamation and outreach

Redirects pass most equity, but updating links at the source is still better (faster recognition, no dependence on the old domain forever).

1. Export all referring domains (6,162) with linked target URLs from Semrush, Ahrefs or GSC Links.
2. Prioritize by authority and traffic: Wikipedia, Forbes, US News, NIH, Britannica, Healthline, wikiHow, Medical News Today, cornell.edu and other .edu/.gov, partner employers, military education sites, accreditation and state agency pages.
3. Send short, templated requests with the exact old-to-new URL. Start with links you control or influence: arizona.edu pages, Arizona Online, U of A news, partner and employer portals, social profiles, YouTube descriptions, email signatures.
4. Track in a sheet: domain, old URL, new URL, contacted date, status.
5. Reclaim lost links: for any backlink pointing at a uagc.edu URL that 404s today, add a redirect.

---

## 11. Launch day and the 12 months after

### 11.1 Launch sequence (choose a low-traffic window; avoid enrollment start-date peaks and term starts)
1. Freeze content on uagc.edu 1 to 2 weeks before launch.
2. Verify new and old properties in Search Console (all variants) and Bing Webmaster Tools under the same Google account.
3. Deploy new site; remove staging blocks; confirm robots.txt and noindex settings.
4. Turn on redirects, host by host, starting with www (or all at once if staging tests passed fully).
5. Run the full old-URL crawl against production.
6. Submit Change of Address in GSC for **every** uagc.edu domain-level property: `uagc.edu`, `www.uagc.edu`, and each subdomain listed in section 1.2, even unused ones. Use Bing's Site Move tool.
7. Submit new sitemaps (new property) and the temporary old-URL sitemap (old property).
8. Update paid ads final URLs, email templates, social bios, GBP websites.
9. Publish press release and update the bridge page.
10. War room for 72 hours: monitor 404s, 5xx, redirect errors, conversions and form submissions in real time.

### 11.2 Change of Address: what it does and its limits
- Supported: domain → domain, domain → subdomain of another domain (e.g., uagc.edu → global.arizona.edu) and domain → path on another domain (e.g., → www.arizona.edu/global/).
- The source must be a domain-level property; you must own both properties in the same Google account; the homepage and sampled pages must already 301.
- Google now asks for a request for **every** variant of the old domain (www, non-www and every subdomain), verified even if unused (Google guidance update, June 2026).
- Signals are forwarded and the new site is preferred for **180 days**; the old domain's notice also shows for 180 days. Rankings after that depend on the redirects staying in place.
- Not supported: path-only moves within one site, http → https, www ↔ non-www and hosting/CDN changes. A **later** reorganization of paths on the new host (e.g., restructuring after option B) gets no CoA help; that's another reason to move 1:1 first.
- Bing has its own Site Move tool in Bing Webmaster Tools; use it too (Bing powers Copilot and feeds other AI engines).

### 11.3 Keep the old domain forever
Keep uagc.edu (and ashford.edu) registered and auto-renewed indefinitely with redirects running. A lapsed .edu domain could be re-registered, misused or lose the redirects that carry 6,000+ referring domains.

---

## 12. Monitoring and rollback

### 12.1 Daily for 2 weeks, weekly for 3 months, monthly to month 12

| Signal | Source | Alert threshold |
|---|---|---|
| 404s and 5xx on old and new hosts | Server logs, GSC crawl stats, crawl of old URL list | Any P1 URL not resolving; 5xx > 0.5% |
| Indexed pages (new up, old down) | GSC Pages report, `site:` checks | New-host indexing flat after 2 weeks |
| Organic clicks and impressions (combined old + new) | GSC both properties | > 30% below the trend-adjusted baseline for 2+ weeks |
| Ranking keywords | Semrush Position Tracking (old + new) | P1 keywords drop > 10 positions after week 4 |
| Conversions from organic | GA4 | RFIs/apps from organic down > 20% after week 2 |
| Redirect hits | Logs on uagc.edu | Should decline slowly; spikes mean a link source to update |
| Brand demand | GSC queries, Google Trends for old and new name | New-name branded queries should grow month over month |
| AI answer accuracy | Semrush AI prompt tracking or manual set | Answers still citing only "UAGC" after 3 months: push entity updates |
| Backlink updates | Outreach sheet, Semrush | Top 100 referring domains: track % updated |

### 12.2 Rollback
- **Before CoA submitted:** remove redirects, restore uagc.edu; no lasting effect.
- **Within 180 days of CoA:** Google allows cancelling. Remove old → new redirects, add new → old redirects, click "Cancel move" on the old property. Expect several weeks of turbulence.
- **Partial rollback:** because redirects are host-by-host and path-preserving (option A), a broken host (e.g., the Writing Center) can be rolled back independently.
- Define in advance who can trigger rollback and which thresholds (e.g., site down, conversions down > 50% for 72 hours with redirect errors confirmed) qualify.

---

## 13. Timeline

| Phase | Weeks | Key work |
|---|---|---|
| 0. Decide | T-26 to T-24 | Destination (section 3), final name, hostnames per subdomain, owners, launch window |
| 1. Inventory and benchmark | T-24 to T-16 | Full crawl, URL inventory, benchmark snapshot, Position Tracking on old + new, AI baseline |
| 2. Fix and map | T-16 to T-8 | Score and apply keep/drop decisions (section 6), fix chains/404s/302s on uagc.edu, flatten Ashford chain, build redirect maps per host, overlap matrix if option B |
| 3. Build and test | T-8 to T-2 | New site on staging, schema, internal links, sitemaps, redirect testing to 100% of P1/P2, analytics, entity updates drafted |
| 4. Pre-launch | T-2 to T-0 | Content freeze, verify all GSC/Bing properties, press release ready, outreach emails ready |
| 5. Launch | T-0 | Section 11.1 sequence, 72-hour war room |
| 6. Stabilize | T+1 to T+12 weeks | Daily then weekly monitoring, fix 404s, outreach wave 1, GBP/Wikipedia/Wikidata/directories |
| 7. Consolidate (if option B) | T+8 to T+20 weeks | Merge overlapping program and blog content, second redirect wave |
| 8a. Endorsed interim | From the public naming until approval (date unknown; may start before T-0) | "[Pathway], provided by UAGC"; legal name unchanged in schema, disclosures, directories and listings (section 9.0) |
| 8b. Official name change | On accreditor and Department of Education approval | Switch titles and schema to the new name, start the "formerly UAGC" bridge, and run the entity updates in 9.2 to 9.4 |
| 8c. Transition brand | 6 to 12 months after 8b | Drop "formerly UAGC" from titles as old-name demand falls; keep the name-change page and redirects permanently |

---

## 14. Risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Subdomains (myuagc, writingcenter, equella, student) left out of the redirect plan | High | ~50% of organic traffic lost | Per-host owners and maps in section 4; CoA on every host |
| Mass redirects to homepage | Medium | Lost rankings (soft 404s) | 1:1 mapping, tier P1 hand-checked |
| Redirect chains through ashford.edu | High | Slower equity transfer, crawl waste | Flatten in section 4.5 |
| Cannibalization with Arizona Online | High in option B, medium in A | Both sites rank worse | Overlap matrix, distinct intent, consolidation wave |
| Brand demand for "UAGC" collapses before new name gains recognition | High | Branded leads drop | Dual-brand titles, name-change FAQ, paid brand coverage, PR |
| Knowledge panel and AI answers keep old name or wrong URL | High | Confusion, lost trust | Wikidata/Wikipedia/GBP/directories updates, schema alternateName, monitoring |
| Redirects removed or domain lapses later | Low | Permanent loss of link equity | Keep uagc.edu and ashford.edu forever; document ownership |
| Launch in enrollment peak | Medium | Revenue hit during the dip | Choose a low-traffic window |
| Migration blamed for pre-existing decline | High | Wrong decisions | Trend-adjusted baseline (section 1.1) |
| SSO and student portal deep links break | Medium | Student support load | Identity team in plan, hostname-level redirects tested |
| Compliance disclosures wrong after rebrand | Medium | Regulatory risk | Compliance sign-off on templates and program pages |
| Pathway pages read as a University of Arizona degree during the interim | High | Misrepresentation risk; AI answers repeat it | Standard degree-granting line on every page, endorsement in titles, Compliance-approved wording (section 9.0) |
| Entity sources renamed before accreditors and the Department of Education approve | Medium | Conflicting facts in the Knowledge Panel and AI answers; compliance exposure | Gate 9.2 to 9.4 on approval; one owner for the name switch |
| Two rounds of title and schema changes | High | Ranking turbulence twice | One template setting for the name pattern; annotate both dates; don't combine step 2 with other changes |

---

## 15. Open questions for Omar and leadership

1. Confirm the destination. This plan assumes a dedicated subdomain (section 3); a merge or subfolder changes sections 5, 6, 7 and 11.
2. Final brand name, and does "Global Campus" survive in any form?
3. Target launch window and any hard date (accreditation, catalog year, contract end)?
4. Who owns the student portals, Writing Center and Equella platforms, and are they moving at the same time?
5. Does UAGC remain a separately accredited institution after the rebrand? (Affects option B and compliance copy.)
6. Who in U of A IT controls DNS and redirect infrastructure for arizona.edu subdomains?
7. Which program pages, specializations and emphases are live in the 2026–27 catalog, and where does each retired one go (for example, is sport performance psychology now the DPS Performance Psychology specialization)? Section 6.3 needs a program owner's sign-off.
8. Which pages must stay for compliance (disclosures, teach-out, state authorization), and is there any content Legal wants removed (410)?
9. When do accreditors and the Department of Education expect to approve the official name change, and does the domain cutover wait for it or go ahead in the endorsed interim?
10. What are the pathway names, what is the approved endorsement wording ("provided by UAGC" or another form), and who signs off the degree-granting line?

---

## Sources

- Semrush API (US database), pulled Dec 8, 2026: domain history, organic pages, subdomains, backlink overview and referring domains for uagc.edu and arizona.edu.
- Search Console exports in this repo: `Queries.csv`, `Pages.csv`, `Dates.csv` (Jul 2024 to Jul 2025).
- [Google: Change of Address tool](https://support.google.com/webmasters/answer/9370220?hl=en)
- [Google: How to move a site with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
- [Search Engine Journal: Google tightens requirements for domain migrations (June 2026)](https://www.searchenginejournal.com/google-tightens-requirements-for-domain-migrations/579781/)
- [Search Engine Journal: Google says keep 301 redirects in place for a year](https://www.searchenginejournal.com/google-keep-301-redirects-in-place-for-a-year/428998/)
- [University of Arizona: UAGC page](https://www.arizona.edu/uagc)
- [Wikipedia: University of Arizona Global Campus](https://en.wikipedia.org/wiki/University_of_Arizona_Global_Campus)
- [2026-2027 UAGC Academic Catalog (hosted on uagcmedia.static.arizona.edu)](https://uagcmedia.static.arizona.edu/Catalog/2026-2027_UAGC_Academic_Catalog.pdf)

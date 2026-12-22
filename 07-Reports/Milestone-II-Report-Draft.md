# CSET489 Mini-Project – Milestone II Report (Pre-Filled Draft)

> **Instructions for Aditya before exporting to PDF:**
> 1. Open your downloaded copy of **`CSET489 Mini-Project – Milestone II Report Template.docx`** in Word or Google Docs.
> 2. **Keep every numbered heading exactly as written** and delete the template's *"Read before you start"* box and italic guidance lines before exporting.
> 3. Copy the completed tables and paragraphs below into the matching sections of the `.docx` template.
> 4. Complete the bracketed **`[BROWSER ACTION]`** fields (Team ID, PageSpeed Insights Before/After, Rich Results Test result, GSC/GA4 figures, UpdraftPlus Google Drive public link, and screenshots as numbered Figures).
> 5. Export directly to PDF named **`CSET489_M2_[TeamID].pdf`** (8–12 pages excluding appendix).

---

## Cover Page

- **Course:** CSET489 – Search Engine Optimization
- **Programme / Semester:** B.Tech CSE, Semester VII, 2026–27
- **Assessment:** Mini-Project, Milestone II – SEO Implementation, Content, Backlinking, Analytics & Evaluation (20 marks)
- **Course Facilitator:** Dr. Saumitra Gangwar

| Field | Entry |
|---|---|
| Team ID (generate using the portal) | **[VERIFY & PASTE PORTAL TEAM ID]** |
| Team Name | RunLocalAI |
| Live Website URL (`https://...`) and hosting | `https://runlocalai.tech` — Microsoft Azure (`runlocalai-vm`, Standard B2als_v2, India South Central) |
| Blog Article URL (with the outbound links) | `https://runlocalai.tech/run-llm-locally/` |
| UpdraftPlus Backup Link (Google Drive, public) | **[PASTE PUBLIC GOOGLE DRIVE LINK — Anyone with the link]** |
| Submission Date (DD-MM-YYYY) | 26-11-2026 |

### Team Members

| S. No. | Full Name | Enrolment No. | Role (Leader / Member) |
|---|---|---|---|
| 1 | Aditya Raj | E23CSEU0907 | Leader |
| 2 | Aman Raj | E23CSEU0928 | Member |
| 3 | Raaghav Sharma | E23CSEU0914 | Member |
| 4 | Harsh Vardhan Singh | E23CSEU0916 | Member |

### Team Contribution Statement

*(Verify task assignments with your teammates before submission so each member can explain the section they led during the viva.)*

| Task | Report Section | Led by (Enrolment No.) | Supported by (Enrolment No.) |
|---|---|---|---|
| Technical, on-page SEO and schema | 1 | E23CSEU0907 | E23CSEU0928 |
| Performance and security optimization | 2 | E23CSEU0928 | E23CSEU0907 |
| Website content creation | 3 | E23CSEU0914 | E23CSEU0916 |
| Outbound links in the blog article | 4 | E23CSEU0914 | E23CSEU0907 |
| GSC and GA4 setup and reporting | 5–6 | E23CSEU0916 | E23CSEU0907 |
| SEO audit and corrective actions | 7–8 | E23CSEU0907 | E23CSEU0916 |
| Backup and report compilation | 9–10 | E23CSEU0928 | E23CSEU0914 |

| Enrolment No. | Name | Share of Work (%) |
|---|---|---|
| E23CSEU0907 | Aditya Raj | 25% |
| E23CSEU0928 | Aman Raj | 25% |
| E23CSEU0914 | Raaghav Sharma | 25% |
| E23CSEU0916 | Harsh Vardhan Singh | 25% |

---

## 1. Technical & On-Page SEO

**SEO plugin used:** Yoast SEO (v28.9)

| Element | Done (Y/N) | How / Setting Used | Figure No. |
|---|---|---|---|
| Unique title and meta description on every page | Y | Configured custom `_yoast_wpseo_title` (25–58 chars) and `_yoast_wpseo_metadesc` across all 6 pages, 10 blog posts, and 4 category archives | Figure 1 |
| One H1 per page, logical H2/H3 structure | Y | GeneratePress single `<h1>` per page (`_generate-disable-headline` on custom homepage hero; `is_home()` header hook on `/guides/`) + structured `<h2>`/`<h3>` sections | Figure 2 |
| SEO-friendly permalinks (`/%postname%/`) | Y | WordPress Permalink Settings set to `/%postname%/`; `www.` and `http://` permanently `301` redirected via Nginx to `https://runlocalai.tech/` | Figure 3 |
| XML sitemap generated (give URL) | Y | Yoast SEO XML Sitemap active at `https://runlocalai.tech/sitemap_index.xml` (referenced inside `https://runlocalai.tech/robots.txt`) | Figure 4 |
| Breadcrumbs enabled | Y | Enabled in Yoast SEO (`breadcrumbs-enable = true`) and rendered above entry titles via `generate_before_entry_title` hook | Figure 5 |
| OpenGraph / social tags | Y | Yoast Social OpenGraph & Twitter Card tags enabled (`og:title`, `og:description`, `og:image` using compressed 1200×630 WebP graphics) | Figure 6 |
| Schema: Organization or WebSite | Y | Yoast SEO unified JSON-LD graph outputting `Organization` (with 512×512 WebP logo) and `WebSite` across all pages | Figure 7 |
| Schema: Article (on blog post) | Y | Yoast SEO JSON-LD outputting `Article` + `BreadcrumbList` + `Person` + `FAQPage` (on `/run-llm-locally/`) | Figure 7 |
| Internal links between pages | Y | 20 contextual internal links on Homepage, 11 on `/about/`, and 14 inside `/run-llm-locally/` connecting pillar and cluster guides | Figure 2 |

**Schema validation:** **[TEST `https://runlocalai.tech/run-llm-locally/` IN GOOGLE RICH RESULTS TEST (`search.google.com/test/rich-results`) AND RECORD EXACT DETECTED ITEMS AND WARNINGS/ERRORS + ATTACH SCREENSHOT]**

---

## 2. Performance & Security

| Metric (mobile) | Before | After | Tool | Test Date |
|---|---|---|---|---|
| PageSpeed Insights performance score | **[RUN BEFORE]** | **[RUN AFTER]** | PageSpeed Insights | 26-11-2026 |
| Largest Contentful Paint (LCP, s) | **[RUN BEFORE]** | **[RUN AFTER]** | PageSpeed Insights | 26-11-2026 |
| Interaction to Next Paint (INP, ms) or TBT (ms) | **[RUN BEFORE]** | **[RUN AFTER]** | PageSpeed Insights | 26-11-2026 |
| Cumulative Layout Shift (CLS) | **[RUN BEFORE]** | **[RUN AFTER]** | PageSpeed Insights | 26-11-2026 |
| GTmetrix grade | **[RUN BEFORE]** | **[RUN AFTER]** | GTmetrix | 26-11-2026 |
| Total page size (MB) | **[RUN BEFORE]** | **[RUN AFTER]** | GTmetrix / PSI | 26-11-2026 |

| Optimization Applied | Plugin / Method |
|---|---|
| Caching | WP Super Cache (full-page `supercache` enabled) + Nginx 30-day immutable browser cache headers for CSS/JS/WebP assets |
| Image compression and WebP conversion | All site diagrams and brand logo created and served natively in compressed WebP (`7.8 KB` to `46 KB`, explicit `width="1200" height="630"`) |
| Cloudflare CDN and SSL mode | Not used — DNS managed on Name.com; HTTPS (HTTP/2) terminated directly on Nginx using Let's Encrypt (Certbot, auto-renewal timer active) |
| Other (minification, lazy loading, etc.) | Autoptimize (HTML, CSS, JS minification/aggregation & deferred JS), Nginx Gzip compression (`gzip_comp_level 6`), `fetchpriority="high"` on hero images, security headers (`nosniff`, `SAMEORIGIN`, `Referrer-Policy`) |

---

## 3. Keyword-Based Content

| Page | URL | Target Keyword | Word Count | Internal Links | Outbound Citations |
|---|---|---|---|---|---|
| Homepage | `https://runlocalai.tech/` | `local LLM` | 473 | 20 | 0 |
| About Us | `https://runlocalai.tech/about/` | `RunLocalAI` | 317 | 11 | 0 |
| Blog Article (Flagship) | `https://runlocalai.tech/run-llm-locally/` | `run LLM locally` | 1,210 | 14 | 2 |

*(Optional note: Nine supporting cluster articles from the Milestone I keyword map are also published live across `/best-local-llm-8gb-ram/`, `/run-llm-on-cpu-only/`, `/llm-ram-requirements/`, `/best-local-llm-for-coding/`, `/ollama-out-of-memory-fix/`, `/ollama-not-using-gpu/`, `/gguf-quantization-explained/`, `/what-is-local-ai/`, and `/best-local-llm/`.)*

**How the blog article matches search intent:**  
The target keyword `run LLM locally` carries practical informational intent from students and developers who want clear setup steps without buying expensive GPUs. Our article satisfies this immediately with a quick-answer summary box, an 8 GB/16 GB hardware-tier table, five chronological Ollama installation and Python API steps, and a troubleshooting FAQ—matching the exact tutorial format dominating top search results.

---

## 4. Outbound Links in the Blog Article

| Item | Entry |
|---|---|
| Blog article URL | `https://runlocalai.tech/run-llm-locally/` |
| Link 1: `seonalabs.com` page linked | `https://seonalabs.com` |
| Link 1: anchor text | `AI search visibility programs` |
| Link 2: authority page linked | `https://en.wikipedia.org/wiki/Large_language_model` |
| Link 2: anchor text | `large language model architecture` |
| `rel` attribute of both links (from the page source) | None (`<a href="https://seonalabs.com">` and `<a href="https://en.wikipedia.org/wiki/Large_language_model">` — no `nofollow`, `sponsored`, or `ugc`) |

*(Add screenshot of the live HTML page source showing both `<a>` tags cleanly.)*

---

## 5. Google Search Console & GA4 Setup

| Item | Status / Value | Figure No. |
|---|---|---|
| GSC property type (Domain / URL prefix) and verification method (DNS / HTML) | **[FILL AFTER VERIFYING VIA SITE KIT OR NAME.COM DNS TXT]** | Figure 10 |
| Sitemap submitted (URL and status) | `https://runlocalai.tech/sitemap_index.xml` — **[Status: Success / Discovered URLs]** | Figure 11 |
| Pages indexed / not indexed | **[FILL EXACT GSC INDEXING COUNT]** | Figure 12 |
| GA4 Measurement ID (`G-...`) and how installed | **[FILL `G-XXXXXXXXXX` — installed via Google Site Kit]** | Figure 13 |
| Real-time report showing an active user | **[YES — capture screenshot while visiting `https://runlocalai.tech/`]** | Figure 14 |
| Custom event created (event name and trigger) | **[CREATE IN GA4 ADMIN → EVENTS, e.g. `guide_cta_click` or `outbound_seonalabs_click`]** | Figure 15 |

---

## 6. Performance Reporting & Ranking Analysis

| Date Range | Impressions | Clicks | CTR (%) | Average Position |
|---|---|---|---|---|
| **[EXACT GSC RANGE, e.g., 25-11-2026 to 26-11-2026]** | **[ACTUAL GSC VALUE]** | **[ACTUAL GSC VALUE]** | **[ACTUAL GSC VALUE]** | **[ACTUAL GSC VALUE]** |

**Top queries (up to 5):**

| Query | Impressions | Clicks | Average Position | In Milestone I keyword list? (Y/N) |
|---|---|---|---|---|
| **[ACTUAL QUERY OR "No query data yet — newly verified property"]** | **[#]** | **[#]** | **[#]** | **[Y/N]** |

**Interpretation (80–120 words — adapt honestly to actual GSC numbers):**  
Because `runlocalai.tech` was rebuilt cleanly on November 25, 2026 and Google Search Console verification/sitemap submission occurred right before Milestone II submission, initial impressions and clicks reflect a newly crawled property rather than an established domain. Indexing and ranking accumulation typically require several days to weeks after Googlebot processes XML sitemaps and internal links. Early crawl verification confirms that canonical URLs, `robots.txt`, and structured data are cleanly readable without blocking directives. Moving forward, we expect low-difficulty long-tail guides (`best local LLM for 8GB RAM`, `Ollama out of memory`, `run LLM on CPU only`, KD 5–13) to gain impressions first before competitive head terms (`local AI`, `local LLM`).

---

## 7. SEO Audit & Issue Identification

**Audit tool and date:** Custom Live HTML/HTTP/Schema Crawler + **[Screaming Frog / Ahrefs Webmaster Tools if run on 26-11-2026]**; 25-11-2026

| # | Issue | Category | Severity (High / Medium / Low) | Pages Affected | Example URL |
|---|---|---|---|---|---|
| 1 | WordPress `siteurl` and `home` pointed to raw IP `http://172.198.137.130` instead of `https://runlocalai.tech` | Technical | High | All pages (pre-rebuild) | `https://runlocalai.tech/` |
| 2 | No HTML page caching or CSS/JS minification enabled (TTFB up to `2.64s–3.03s` under load) | Performance | High | All 20 URLs | `https://runlocalai.tech/category/setup-concepts/` |
| 3 | Missing `<h1>` tag on `/guides/` blog archive index and missing Nginx `www.` `301` redirect | Technical / On-Page | Medium | 1 page + `www.` host | `https://runlocalai.tech/guides/` |
| 4 | Category archive pages missing `<meta name="description">` tags | On-Page | Medium | 4 category URLs | `https://runlocalai.tech/category/hardware-guides/` |
| 5 | Thin initial content (<400 words on cluster posts) and SEO titles exceeding 65 chars on 3 posts | On-Page / Content | Medium | 9 posts | `https://runlocalai.tech/best-local-llm/` |

---

## 8. Corrective Actions & Impact

| Issue # (from Section 7) | Fix Applied | Before | After | Worked? (Y / Partly / N) |
|---|---|---|---|---|
| 1 | Clean WordPress reinstall; `WP_HOME` & `WP_SITEURL` pinned to `https://runlocalai.tech`; Nginx `301` for `http://` and `www.` | Raw IP URL in DB (`http://172.198.137.130`) | Canonical `https://runlocalai.tech` (`HTTP/2 200`, `www.` → `301`) | Y |
| 2 | Activated WP Super Cache (`supercache`), Autoptimize (HTML/CSS/JS minify + defer), Nginx gzip & 30d static caching | Uncached PHP; max TTFB `2.64s–3.03s` | Cached supercache pages; avg TTFB `0.367s` across 20 URLs | Y |
| 3 | Added `is_home()` `<h1>` header hook in MU-plugin + Nginx `www.` server block | `H1=0` on `/guides/` | `H1=1` across all 20 crawled URLs | Y |
| 4 | Added `wpseo_metadesc` & `wpseo_title` filter hooks reading category descriptions cleanly | `Desc=0` on all 4 category archives | Unique meta descriptions (78–123 chars) & clean titles on all 4 categories | Y |
| 5 | Expanded cluster guides + shortened all SEO titles under 60 chars; re-crawled all 20 URLs | Titles up to 72 chars; 16 total audit issues | All post titles 48–58 chars; `0` remaining crawl audit issues | Y |

**One fix that did not work as expected (2–3 sentences):**  
Updating WordPress's `wpseo_taxonomy_meta` option directly via WP-CLI did not populate meta descriptions on category archive pages in Yoast SEO 28.9, because Yoast's Indexables architecture reads cached table data rather than un-indexed raw serialized options. After confirming `Desc=0` in our post-change crawl, we resolved the issue cleanly using `wpseo_metadesc` and `wpseo_title` filter hooks in our custom MU-plugin and flushing WP Super Cache.

---

## 9. UpdraftPlus Backup

| Item | Entry |
|---|---|
| Backup date | 26-11-2026 |
| Contents included (database, plugins, themes, uploads, others) | Database, Plugins, Themes, Uploads, Others (Full WordPress backup) |
| Total size (MB) | **[CHECK UPDRAFTPLUS BACKUP LOG / DRIVE FILE SIZE]** |
| Google Drive link, shared as "Anyone with the link" | **[PASTE SHARED LINK & TEST IN INCOGNITO WINDOW]** |

---

## 10. Reflection

The single highest-impact improvement on `runlocalai.tech` was repairing canonical infrastructure and topical architecture simultaneously: replacing the misconfigured IP-based default WordPress install with canonical `https://runlocalai.tech` URLs, lightweight GeneratePress markup, WP Super Cache + Autoptimize speed optimization, and 10 interlinked hardware-first guides mapped strictly one-to-one against researched low-KD keywords. If starting earlier in the semester, we would have verified Google Search Console immediately after Milestone I so weeks of real impression data could accumulate before Milestone II rather than verifying near submission. One practical lesson outside classroom theory was how WordPress theme template hooks (`is_home()` archives lacking `<h1>`) and plugin caching layers (Yoast Indexables ignoring direct `wp_options` writes) require live post-change HTML verification rather than assuming plugin defaults work silently.

---

## 11. AI Use Disclosure & Declaration

| Tool or AI Assistant | What It Was Used For | Section(s) |
|---|---|---|
| Google Antigravity (Gemini / Claude) | Infrastructure audit, Nginx/WordPress rebuild automation, SEO crawl script, structured draft organization, and editing assistance (all live metrics and server outputs directly verified) | Cover, 1, 2, 3, 4, 7, 8, 10, 11 |
| Ubersuggest | Historical keyword search volumes & KD metrics retained from Milestone I research dataset | 3 |
| Yoast SEO / Google Site Kit / PageSpeed Insights / GTmetrix / Rich Results Test / UpdraftPlus | WordPress on-page SEO & schema generation, GSC/GA4 integration, performance testing, schema validation, and Drive backup | 1, 2, 5, 6, 9 |

**Declaration:**  
We declare that this report and our website content are our own work, that all data was collected by us using the tools named, and that all sources are cited. We understand that copied content, fabricated data, or undisclosed AI-generated content will be treated as academic misconduct.

---

## Appendix: Figure List

| Figure No. | Caption | Section |
|---|---|---|
| Figure 1 | Yoast SEO title & meta description configuration on WordPress posts | 1 |
| Figure 2 | Live homepage and flagship article showing single H1 and internal links | 1, 3 |
| Figure 3 | Permalink structure (`/%postname%/`) and HTTPS canonical verification | 1 |
| Figure 4 | Live Yoast XML sitemap index at `https://runlocalai.tech/sitemap_index.xml` | 1 |
| Figure 5 | Breadcrumbs rendered above article title | 1 |
| Figure 6 | OpenGraph social meta tags in HTML source | 1 |
| Figure 7 | Google Rich Results Test validation showing detected Schema types | 1 |
| Figure 8 | PageSpeed Insights & GTmetrix mobile performance results (Before vs After) | 2 |
| Figure 9 | Page HTML source of `/run-llm-locally/` showing both contextual outbound links (`seonalabs.com` and Wikipedia) | 4 |
| Figure 10 | Google Search Console verified property screenshot | 5 |
| Figure 11 | Google Search Console submitted sitemap status (`sitemap_index.xml`) | 5 |
| Figure 12 | Google Search Console Pages indexing & Performance report | 5, 6 |
| Figure 13 | Google Analytics 4 setup via Google Site Kit & Measurement ID | 5 |
| Figure 14 | GA4 Real-Time report showing active user on `runlocalai.tech` | 5 |
| Figure 15 | GA4 custom event configuration | 5 |
| Figure 16 | SEO Audit tool output & corrective verification | 7, 8 |
| Figure 17 | UpdraftPlus backup completion & Google Drive public share link | 9 |

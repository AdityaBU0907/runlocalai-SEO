# CSET489 Final Presentation Slide Deck Outline — RunLocalAI

**Course:** CSET489 – Search Engine Optimization  
**Team:** RunLocalAI (`https://runlocalai.tech`)  
**Team Members:** Aditya Raj (E23CSEU0907, Leader), Aman Raj (E23CSEU0928), Raaghav Sharma (E23CSEU0914), Harsh Vardhan Singh (E23CSEU0916)  

---

## Slide 1: Title Slide
- **RunLocalAI — SEO Implementation & Optimization Case Study**
- Live Domain: `https://runlocalai.tech`
- CSET489 – Search Engine Optimization | Bennett University (SCSET) | B.Tech CSE Sem VII

## Slide 2: SEO Problem Statement
- Most local-LLM guides target expensive GPUs (RTX 3090/4090/5090) or high-RAM workstations.
- Engineering students predominantly use 8 GB–16 GB laptops without discrete GPUs and hit memory swapping, OOM crashes, or slow CPU fallback.
- Opportunity: Hardware-first tutorials with exact memory math (`Weights + KV Cache + OS Overhead`), `Q4_K_M` guidance, and copy-paste fixes.

## Slide 3: Niche Validation & Target Personas
- **Niche:** Hardware-first guides for running open-weight LLMs locally on ordinary 4–16 GB RAM, CPU-only, and budget laptops.
- **Brand Fit:** `RunLocalAI` (`runlocalai.tech`) aligns directly with search intent.
- **3 Personas:** Engineering Student (8 GB laptop, free offline AI), Hobbyist Developer (Ollama OOM & quantization fixes), Privacy/Budget User (`run LLM without GPU`).

## Slide 4: Keyword Research & Clustering Strategy
- **Data Sources:** Milestone I Ubersuggest baseline (15-10-2026) + live SERP/PAA discovery (25-11-2026) — zero fabricated volumes.
- **Head vs Long-Tail Strategy:** Avoid competing directly on `Ollama` (KD 61) alone; target low-KD, high-intent queries (`best local LLM for 8GB RAM` KD 5, `run LLM on CPU only` KD 5, `Ollama out of memory` KD 5, `Ollama not using GPU` KD 5, `best local LLM for coding` KD 11).
- **4 Topic Clusters (Anti-Cannibalization 1-to-1 Keyword-to-Page Map):** Setup & Concepts, Hardware Guides, Model Guides, Troubleshooting.

## Slide 5: Competitor & SERP Analysis
- Audited 7 live domains: `promptquorum.com`, `pactentia.com`, `locallmgear.com`, `everylocalai.com`, `insiderllm.com` (missing meta description & duplicate brand title), `willitrunai.com`, `compute-market.com`.
- **Content Gap Won:** Dedicated 8 GB / CPU-only memory budgeting and step-by-step OOM/CPU-fallback remediation.

## Slide 6: Website Architecture & Clean URL Design
- Canonical non-www HTTPS (`https://runlocalai.tech/`), `/%postname%/` permalinks.
- 4 Topical Categories (`Hardware Guides`, `Model Guides`, `Setup & Concepts`, `Troubleshooting`) + 4 Trust Pages (`About`, `Contact`, `Privacy Policy`, `Terms of Use`).
- Visual Site Hierarchy diagram & internal linking web (20 links on Homepage, 14 in flagship guide).

## Slide 7: Domain, Cloud Infrastructure & Security Hardening
- Domain: `runlocalai.tech` (Name.com, active through Oct 2027).
- Hosting: Microsoft Azure for Students (`runlocalai-vm`, Standard B2als_v2, India South Central, covered by ₹8,383 remaining student credits).
- Stack: Ubuntu 24.04, Nginx (HTTP/2, `301` redirects, `gzip`, security headers), PHP 8.3-FPM, MariaDB, Let's Encrypt SSL (auto-renewal active), WordPress 7.1.5 + GeneratePress.

## Slide 8: On-Page & Technical SEO Implementation
- **Yoast SEO:** Unique titles (25–58 chars) & meta descriptions across all 20 URLs (pages, posts, category archives).
- **Schema Markup:** Validated JSON-LD (`Organization`, `WebSite`, `WebPage`, `BreadcrumbList`, `Article`, `FAQPage`).
- **Crawlability:** Live `/robots.txt` & `/sitemap_index.xml` (`page`, `post`, `category` sitemaps).

## Slide 9: Flagship Content & Contextual Outbound Links
- Flagship Guide: `https://runlocalai.tech/run-llm-locally/` (1,210 words, 5 steps, Ollama + Python API, FAQ).
- Contextual Outbound Links (clean, zero `nofollow`/`sponsored`/`ugc`):
  - `https://seonalabs.com` (`AI search visibility programs`)
  - `https://en.wikipedia.org/wiki/Large_language_model` (`large language model architecture`)

## Slide 10: Performance Optimization & Core Web Vitals
- **Before → After:** Uncached PHP (`TTFB` up to `2.64s–3.03s`) → WP Super Cache (`supercache`) + Autoptimize (HTML/CSS/JS minify + defer) + Nginx gzip + 30-day static cache + compressed WebP diagrams (`7.8–46 KB`, `fetchpriority="high"`), avg TTFB `0.367s` across 20 URLs.
- *[Insert PageSpeed Insights & GTmetrix Before/After screenshots here]*

## Slide 11: Analytics, Search Console & UpdraftPlus Backup
- Google Site Kit connecting Google Search Console (`sitemap_index.xml` submitted) and GA4 (`G-...` + custom event + Realtime active user).
- *[Insert actual GSC metrics honestly — no fabricated numbers]*
- UpdraftPlus full backup stored on Google Drive with public *"Anyone with the link"* access.

## Slide 12: SEO Audit, Challenges, Results & Future Scope
- **Audit Results:** Fixed raw-IP DB misconfiguration, uncached TTFB, missing `/guides/` `<h1>`, missing category meta descriptions (via Yoast filter hooks when `wp_options` write didn't update Indexables), and duplicate featured images → `0` remaining crawl audit issues.
- **Future Scope:** Publish GitHub benchmark repo & Dev.to summaries for ethical backlinks; monitor Search Console queries to expand high-impression RAM-tier guides; evaluate Simply Static free hosting migration post-evaluation.

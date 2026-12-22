# RunLocalAI — Practical Local LLM Guides for Ordinary Laptops

> **Visit the Live Website:** [https://runlocalai.tech/](https://runlocalai.tech/)  
> Hardware-first tutorials for running open-weight LLMs (Ollama, `llama.cpp`, GGUF quantization) smoothly on 8 GB and 16 GB RAM student laptops, CPU-only machines, and budget GPUs — with zero cloud API fees.

---

## Quick Links to Visit on RunLocalAI

- **Homepage:** [https://runlocalai.tech/](https://runlocalai.tech/)
- **Flagship Step-by-Step Guide:** [How to Run an LLM Locally on Your Laptop](https://runlocalai.tech/run-llm-locally/)
- **8 GB RAM Laptops:** [Best Local LLMs for 8GB RAM](https://runlocalai.tech/best-local-llm-8gb-ram/)
- **CPU-Only Setup:** [How to Run an LLM on CPU Only (Without a GPU)](https://runlocalai.tech/run-llm-on-cpu-only/)
- **16 GB RAM Laptops:** [Best Local LLMs for 16GB RAM](https://runlocalai.tech/best-local-llm-16gb-ram/)
- **Memory Budgeting:** [LLM RAM & VRAM Requirements Guide](https://runlocalai.tech/llm-ram-requirements/)
- **Coding Models:** [Best Local LLMs for Coding](https://runlocalai.tech/best-local-llm-for-coding/)
- **Error Fixes:** [Ollama Out of Memory Fix](https://runlocalai.tech/ollama-out-of-memory-fix/) · [Ollama Not Using GPU Fix](https://runlocalai.tech/ollama-not-using-gpu/)
- **Tool & Quantization Guides:** [Ollama vs LM Studio](https://runlocalai.tech/ollama-vs-lm-studio/) · [GGUF Quantization Explained (`Q4_K_M` vs `Q5_K_M`)](https://runlocalai.tech/gguf-quantization-explained/) · [What Is Local AI?](https://runlocalai.tech/what-is-local-ai/)
- **Browse All Guides:** [https://runlocalai.tech/guides/](https://runlocalai.tech/guides/) · **XML Sitemap:** [`sitemap_index.xml`](https://runlocalai.tech/sitemap_index.xml) · **AI Summary:** [`llms.txt`](https://runlocalai.tech/llms.txt)

---

## Quick Laptop Memory Formula (Why Most Guides Crash on 8 GB RAM)

Most local-AI crashes happen when guides recommend an unquantized 7B–8B model without budgeting for active context and OS overhead:

```text
Total RAM / VRAM Needed = Model Weights + KV Cache (Context Length) + OS & Runtime Overhead
```

- **8 GB RAM / CPU-only laptops:** Stick to **1.5B–4B** open-weight models quantized to **`Q4_K_M`** (keep a `~1.5–2 GB` OS buffer and cap `num_ctx` at `2048` or `4096`).
- **16 GB RAM laptops:** Comfortable for **7B–14B `Q4_K_M`** models (`4096–8192` context), depending on iGPU/VRAM sharing.
- See full tables and tested fixes in [LLM RAM & VRAM Requirements](https://runlocalai.tech/llm-ram-requirements/) and [Ollama Out of Memory Fix](https://runlocalai.tech/ollama-out-of-memory-fix/).

---

## About This Repository (`CSET489` SEO Project)

This repository contains the end-to-end SEO research, site architecture, content generation scripts, technical SEO audits, performance verification assets, analytics evidence, and project report for **RunLocalAI** (`https://runlocalai.tech/`), built for **CSET489 – Search Engine Optimization** at **Bennett University (SCSET)**.

### Tech & SEO Stack
- **Hosting & Web Server:** Microsoft Azure for Students (`Standard B2als_v2`, Ubuntu) running **Nginx** (`HTTP/2`, Gzip compression level `6`, `301` redirects from `http://` and `www.` to `https://runlocalai.tech/`), **PHP 8.3-FPM**, **MariaDB**, and **Let's Encrypt HTTPS**.
- **CMS & Theme:** **WordPress 7.1.5** + **GeneratePress 3.6.1** (minimal theme markup + custom [runlocalai-seo-helpers.php](04-Website/runlocalai-seo-helpers.php) MU-plugin for breadcrumbs, archive `<h1>`/meta fixes, and dynamic `FAQPage` JSON-LD).
- **Plugins:** Yoast SEO (`28.9`), WP Super Cache (`3.1.5`), Autoptimize (`3.1.17`), Google Site Kit (`1.192.0`), UpdraftPlus (`1.26.16`).
- **Verified Metrics (as of 27-11-2026):**
  - **PageSpeed Insights (Mobile):** `100` Performance · `100` Accessibility · `100` Best Practices · `100` SEO (`0.9 s` FCP/LCP, `0 ms` TBT, `0` CLS).
  - **GTmetrix:** Grade `A` (`90%` Performance, `98%` Structure, `52.9 KB` page size, `5` requests, `1.6s` loaded).
  - **Google Rich Results Test:** `2` valid structured-data items (`Articles`, `Breadcrumbs`, `0` errors/warnings).
  - **Live Python Audit:** `22` URLs crawled, `0.302s` average TTFB, `0` critical/on-page issues.

---

## Repository Structure

| Folder / File | Contents |
|---|---|
| [01-Research/](01-Research) | Niche validation, Ubersuggest + SERP keyword database, competitor & SERP analysis |
| [02-Architecture/](02-Architecture) | Site hierarchy diagram (`WebP`), topic clusters, anti-cannibalization URL mapping |
| [03-Infrastructure/](03-Infrastructure) | Azure VM/Nginx configuration docs, DNS/WHOIS & SSL checks, UpdraftPlus backup evidence |
| [04-Website/](04-Website) | Content builder scripts (`build_content.py`, `apply_payload.php`), MU-plugin (`runlocalai-seo-helpers.php`), `llms.txt`, WebP diagrams |
| [05-Technical-SEO/](05-Technical-SEO) | Technical SEO audit & fixes, `robots.txt`/headers, schema verification, PSI/GTmetrix/Rich Results screenshots |
| [06-Analytics/](06-Analytics) | Google Search Console verification, sitemap & URL inspection captures, GA4 (`G-X96J72DKVG`) & custom event setup |
| [07-Reports/](07-Reports) | Milestone II report `.docx` (`CSET489_M2_SE071.docx`), generator script, markdown draft |
| [08-Presentation/](08-Presentation) | Off-page SEO & viva Q&A guide, presentation deck outline |
| [PROJECT-TRACKER.md](PROJECT-TRACKER.md) | Phase-by-phase execution checklist |

---

## Team (`SE071` — Bennett University, SCSET)

| Name | Enrolment No. | Role |
|---|---|---|
| Aditya Raj | `E23CSEU0907` | Team Leader |
| Aman Raj | `E23CSEU0928` | Member |
| Raaghav Sharma | `E23CSEU0914` | Member |
| Harsh Vardhan Singh | `E23CSEU0916` | Member |

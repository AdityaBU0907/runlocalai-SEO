# Phase 2 — Website Architecture, Sitemap & URL Structure

**Domain:** `https://runlocalai.tech` (canonical non-www HTTPS)  
**CMS & Theme:** WordPress 7.1.5 + GeneratePress (lightweight SEO theme)  
**SEO Plugin:** Yoast SEO (XML Sitemap at `/sitemap_index.xml`, Breadcrumbs, Schema)  

---

## 1. Navigation & Category Structure

### Primary Header Navigation
1. **Home** (`/`)
2. **Hardware Guides** (`/category/hardware-guides/`)
3. **Model Guides** (`/category/model-guides/`)
4. **Setup & Concepts** (`/category/setup-concepts/`)
5. **Troubleshooting** (`/category/troubleshooting/`)
6. **About** (`/about/`)
7. **Contact** (`/contact/`)

### Trust / Legal Pages (Footer)
- **About** (`/about/`)
- **Contact** (`/contact/`)
- **Privacy Policy** (`/privacy-policy/`)
- **Terms of Use** (`/terms-of-use/`)

---

## 2. Clean URL & Permalink Policy
- Permalink structure: `/%postname%/` (short, readable, keyword-aligned, no dates in URLs so evergreen tutorials don't look stale).
- Canonical URL enforcement: `http://` and `https://www.` permanently `301` redirect to `https://runlocalai.tech`.
- No `Uncategorized` category (renamed/replaced with purposeful topical categories).
- Author archives disabled in Yoast (`disable-author = 1`) to prevent duplicate thin archive pages on a single-author/team site.

---

## 3. Keyword-to-Page Content Map (Planned & Prioritized)

| Priority | Article / Page Title | URL Slug | Category | Primary Keyword | Secondary Keywords |
|---|---|---|---|---|---|
| **P1 (Flagship Pillar)** | How to Run an LLM Locally on Any Laptop (2026 Beginner Guide) | `/run-llm-locally/` | Setup & Concepts | `run LLM locally` | `Ollama`, `local LLM tools`, `local AI setup` |
| **P1** | Best Local LLM for 8GB RAM Laptops (CPU & Budget Guide) | `/best-local-llm-8gb-ram/` | Hardware Guides | `best local LLM for 8GB RAM` | `best small local LLM`, `low end PC LLM` |
| **P1** | How to Run an LLM on CPU Only (Without a Dedicated GPU) | `/run-llm-on-cpu-only/` | Hardware Guides | `run LLM on CPU only` | `run LLM without GPU`, `best LLM for CPU only` |
| **P1** | LLM RAM & VRAM Requirements Explained (With Memory Formula) | `/llm-ram-requirements/` | Hardware Guides | `LLM RAM requirements` | `KV cache memory`, `VRAM calculator guide` |
| **P1** | Best Local LLMs for Coding on 8GB and 16GB Laptops | `/best-local-llm-for-coding/` | Model Guides | `best local LLM for coding` | `local code assistant`, `VS Code local LLM` |
| **P1** | Ollama Out of Memory Fix: Context Length, Quants & Cache Guide | `/ollama-out-of-memory-fix/` | Troubleshooting | `Ollama out of memory` | `CUDA out of memory`, `Ollama slow on CPU` |
| **P2** | What Is Local AI? Local AI vs Cloud AI Explained | `/what-is-local-ai/` | Setup & Concepts | `local AI` | `what is local AI`, `local AI vs cloud AI` |
| **P2** | GGUF Quantization Explained: Q4_K_M vs Q5_K_M | `/gguf-quantization-explained/` | Setup & Concepts | `GGUF quantization` | `Q4_K_M vs Q5_K_M`, `4-bit vs 5-bit GGUF` |
| **P2** | Ollama Not Using GPU? How to Fix CPU Fallback (Windows, Linux, Docker) | `/ollama-not-using-gpu/` | Troubleshooting | `Ollama not using GPU` | `Ollama CPU fallback`, `Ollama CUDA fix` |
| **P2** | Best Local LLMs Compared by Hardware Tier (2026) | `/best-local-llm/` | Model Guides | `best local LLM` | `open-weight LLMs`, `best small models` |
| **P3** | Ollama vs LM Studio: Which Local LLM Runner Should You Choose? | `/ollama-vs-lm-studio/` | Setup & Concepts | `ollama vs lm studio` | `LM Studio vs Ollama`, `best local LLM GUI` |
| **P3** | Best Local LLM for 16GB RAM Laptops & Unified Memory | `/best-local-llm-16gb-ram/` | Hardware Guides | `best local LLM for 16GB RAM` | `12B 20B local LLM`, `split coding setup` |

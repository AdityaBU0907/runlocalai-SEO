# Phase 1 — Keyword Research & Clustering Database

**Domain:** `https://runlocalai.tech`  
**Methodology Note (Zero Fabrication):**  
- **Reported Volume & KD (15-10-2026):** Preserved directly from the team's Milestone I Ubersuggest bulk export (`Source: Milestone I Ubersuggest Export`). Note that Ubersuggest reports a floor bucket of `10` for low-volume queries; actual impressions must be verified in Google Search Console post-indexing.  
- **Newly Discovered Keywords (25-11-2026):** Discovered via live Google SERP / web grounding research. Volume and KD are marked **`Not measured (Ubersuggest export pending)`** rather than invented.

---

## 1. Keyword Database

| # | Keyword | Type | Monthly Search Volume | Keyword Difficulty (KD) | Search Intent | Observed SERP Features / Patterns | Target Page / URL Slug | Priority | Source & Rationale |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `local LLM` | Primary | 1,300 | 24 | Informational | Guides, tool roundups, PAA boxes | `/` (Homepage Pillar Hub) | High | Milestone I Ubersuggest; broad hub term |
| 2 | `local AI` | Primary | 1,600 | 22 | Informational | Definition/explainer cards, local vs cloud tables | `/what-is-local-ai/` | High | Milestone I Ubersuggest; top-of-funnel pillar |
| 3 | `run LLM locally` | Primary | 260 | 22 | Informational | Step-by-step Ollama tutorials, code snippets | `/run-llm-locally/` | High | Milestone I Ubersuggest; core actionable tutorial |
| 4 | `best local LLM` | Primary | 210 | 15 | Commercial | Ranked comparison tables, RAM/VRAM tiers | `/best-local-llm/` | High | Milestone I Ubersuggest; reachable KD 15 |
| 5 | `best local LLM for coding` | Primary | 210 | 11 | Commercial | IDE integration, FIM, Qwen-Coder picks | `/best-local-llm-for-coding/` | High | Milestone I Ubersuggest; lowest KD among 200+ vol terms |
| 6 | `Ollama` | Secondary | 135,000 | 61 | Navigational | Official site, GitHub, docs, tutorials | Supporting term across `/run-llm-locally/` & troubleshooting | Low (too competitive alone) | Milestone I Ubersuggest; use as entity/modifier |
| 7 | `Ollama not using GPU` | Secondary | 50 | 5 | Informational | Terminal logs, `nvidia-smi`, Docker/Windows fixes | `/ollama-not-using-gpu/` | High | Milestone I Ubersuggest; very low KD 5 |
| 8 | `GGUF quantization` | Secondary | 40 | 18 | Informational | Explainer tables, bit-width & perplexity notes | `/gguf-quantization-explained/` | Medium | Milestone I Ubersuggest; foundational concept |
| 9 | `best local LLM for 8GB RAM` | Long-tail | 10 | 5 | Commercial | RAM-tier pick lists, 3B–4B Q4_K_M models | `/best-local-llm-8gb-ram/` | High | Milestone I Ubersuggest; exact audience match, KD 5 |
| 10 | `run LLM on CPU only` | Long-tail | 10 | 5 | Informational | CPU inference setup, llama.cpp/Ollama guides | `/run-llm-on-cpu-only/` | High | Milestone I Ubersuggest; KD 5, low-end laptop core |
| 11 | `Ollama out of memory` | Long-tail | 10 | 5 | Informational | `num_ctx`, `keep_alive`, quant fixes | `/ollama-out-of-memory-fix/` | High | Milestone I Ubersuggest; KD 5, high utility |
| 12 | `run LLM without GPU` | Long-tail | 10 | 7 | Informational | CPU/iGPU runners (Ollama, LM Studio, GPT4All) | Secondary on `/run-llm-on-cpu-only/` | Medium | Milestone I Ubersuggest; avoids cannibalization by merging |
| 13 | `LLM RAM requirements` | Long-tail | 10 | 13 | Informational | Memory formula + VRAM/RAM reference tables | `/llm-ram-requirements/` | High | Milestone I Ubersuggest; supports all hardware posts |
| 14 | `Q4_K_M vs Q5_K_M` | Long-tail | 10 | 13 | Informational | Size vs perplexity comparison tables | Secondary on `/gguf-quantization-explained/` | Medium | Milestone I Ubersuggest; merged into GGUF guide |
| 15 | `best LLM for CPU only` | Long-tail | 10 | 5 | Commercial | Small 1.5B–4B model lists | Secondary on `/run-llm-on-cpu-only/` | Medium | Milestone I Ubersuggest; merged into CPU guide |
| 16 | `ollama vs lm studio` | Long-tail | Not measured | Not measured | Commercial | CLI vs GUI comparison table | `/ollama-vs-lm-studio/` | Medium | Live SERP discovery (25-11-2026) |
| 17 | `best local LLM for 16GB RAM` | Long-tail | Not measured | Not measured | Commercial | 12B–20B models, split IDE workflows | `/best-local-llm-16gb-ram/` | Medium | Live SERP discovery (25-11-2026) |
| 18 | `local AI vs cloud AI` | Question / Comparison | Not measured | Not measured | Informational / Commercial | Privacy, cost, offline comparison table | Secondary on `/what-is-local-ai/` | High | Live SERP discovery (25-11-2026) |

---

## 2. Topic Clusters & Internal Linking Strategy (Anti-Cannibalization Plan)

Each primary keyword maps to **exactly one URL** so pages reinforce rather than compete with one another.

### Cluster 1: Setup & Core Concepts (Pillar: Local AI Basics & Running LLMs)
- **Pillar Article:** `/run-llm-locally/` (`run LLM locally`)
  - Covers end-to-end hardware check, Ollama installation, pulling a quantized model, local API usage (`localhost:11434`), and UI/IDE connection.
- **Supporting Articles:**
  - `/what-is-local-ai/` (`local AI`, `local AI vs cloud AI`)
  - `/gguf-quantization-explained/` (`GGUF quantization`, `Q4_K_M vs Q5_K_M`)
  - `/ollama-vs-lm-studio/` (`ollama vs lm studio`)
- **Internal Linking:** Every hardware and model guide links back to `/run-llm-locally/` (for setup steps) and `/gguf-quantization-explained/` (for quant choices).

### Cluster 2: Hardware-Tier Guides (Differentiator Cluster)
- **Pillar Article:** `/llm-ram-requirements/` (`LLM RAM requirements`)
  - Explains the complete memory equation: Weights + KV Cache + Runtime/OS Overhead.
- **Supporting Articles:**
  - `/best-local-llm-8gb-ram/` (`best local LLM for 8GB RAM`)
  - `/run-llm-on-cpu-only/` (`run LLM on CPU only`, `run LLM without GPU`, `best LLM for CPU only`)
  - `/best-local-llm-16gb-ram/` (`best local LLM for 16GB RAM`)
- **Internal Linking:** Links up to `/llm-ram-requirements/` and laterally to `/ollama-out-of-memory-fix/` and `/best-local-llm/`.

### Cluster 3: Model Selection Guides
- **Pillar Article:** `/best-local-llm/` (`best local LLM`, `best small local LLM`)
- **Supporting Articles:**
  - `/best-local-llm-for-coding/` (`best local LLM for coding`)
- **Internal Linking:** Links to 8GB/16GB hardware guides and GGUF quantization guide.

### Cluster 4: Troubleshooting & Error Fixes (Quick-Win Long-Tail Cluster)
- **Articles:**
  - `/ollama-out-of-memory-fix/` (`Ollama out of memory`)
  - `/ollama-not-using-gpu/` (`Ollama not using GPU`)
- **Internal Linking:** Links back to `/llm-ram-requirements/` and `/gguf-quantization-explained/`.

---

## 3. Question-Based Keywords (FAQ / PAA Targets)

Sourced from live SERP topics (to target Featured Snippets and `FAQPage` Schema):
1. Can I run a local LLM on 8GB RAM without a GPU?
2. How much RAM do you need to run an LLM locally?
3. What is the difference between `Q4_K_M` and `Q5_K_M` GGUF models?
4. Why does Ollama say "out of memory" or run slowly on CPU?
5. Is Ollama better than LM Studio for beginners and students?
6. What is the best local LLM for coding on a laptop?
7. What is the difference between local AI and cloud AI?

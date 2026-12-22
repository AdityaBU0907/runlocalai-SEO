# Phase 1 — Niche Validation, Target Audience & Brand Positioning

**Website:** RunLocalAI (`https://runlocalai.tech`)  
**Course:** CSET489 – Search Engine Optimization  
**Audit & Validation Date:** 2026-11-25  

---

## 1. Evaluation of Website Name (`RunLocalAI`) vs. Niche

- **Brand Name:** `RunLocalAI`
- **Domain:** `runlocalai.tech`
- **Historical Idea (from brief):** Mixed Linux tutorials, Git, VS Code, Docker, and local AI.
- **Milestone I Submitted Niche:** *"Hardware-first guides for running open-source LLMs locally on low-RAM, CPU-only and budget laptops."*

### Compatibility Assessment
- **If broadened to generic Linux/Git/Docker tutorials:** **Mismatch.** The name `RunLocalAI` strongly signals running AI models locally; generic Arch Linux or Git articles would dilute topical authority and confuse both users and search engines.
- **If focused on running AI locally on ordinary/student hardware (with Linux/Python/VS Code coverage only where directly tied to local AI workflows):** **Exact Match.** `RunLocalAI` is memorable, descriptive, matches search intent ("run AI locally"), and stays 100% consistent with Milestone I already submitted to Dr. Saumitra Gangwar.

**Decision:** Retain `RunLocalAI` (`runlocalai.tech`) and focus tightly on **practical, hardware-first guides for running open-source LLMs locally on low-RAM (4–16 GB), CPU-only, and budget student laptops**, keeping OS/tooling topics (Linux, VS Code, Python, Ollama, LM Studio) strictly scoped to local AI workflows.

---

## 2. Final Niche & Positioning Statement

**Niche Statement:**  
Hardware-first guides, reproducible benchmarks, and troubleshooting tutorials for running open-source large language models (LLMs) locally on ordinary 4 GB–16 GB RAM, CPU-only, and budget laptops.

**Positioning Statement:**  
> RunLocalAI is a practical, hardware-first resource for students and beginner developers learning how to choose, configure, optimize, and troubleshoot open-source AI models locally on everyday laptops without expensive discrete GPUs.

**Niche Type:** Hybrid — **Trending** (rapid evolution of Ollama, Qwen, Llama, Gemma, Phi, and DeepSeek small open-weight models) with **Evergreen core demand** (RAM/VRAM math, GGUF quantization trade-offs, CPU inference bottlenecks, OOM troubleshooting).

---

## 3. Target Audience Personas

| Persona | Profile | Core Pain Points | Example Search Queries |
|---|---|---|---|
| **Engineering / CS Student** | Ages 18–23; B.Tech / BCA student using an 8 GB or 16 GB Windows/Linux laptop with integrated graphics (no NVIDIA GPU) | Wants free, offline coding/study help without ChatGPT/Claude API costs; confused whether 7B/8B models will crash their laptop | `best local LLM for 8GB RAM`, `run LLM on CPU only`, `best local LLM for coding` |
| **Hobbyist / Beginner Developer** | Ages 22–30; Python/Linux developer testing Ollama, LM Studio, or VS Code local autocomplete | Hits `Ollama out of memory` errors, CPU fallback issues, or slow 1–2 tok/s generation; overwhelmed by GGUF tags (`Q4_K_M` vs `Q5_K_M`) | `Ollama out of memory`, `Ollama not using GPU`, `Q4_K_M vs Q5_K_M`, `ollama vs lm studio` |
| **Privacy & Budget-Conscious User** | Ages 20–35; wants offline document summarization and private chat without cloud data sharing | Doesn't know how much RAM is actually needed beyond model file size (KV cache + OS headroom) | `what is local AI`, `run LLM without GPU`, `LLM RAM requirements` |

---

## 4. SEO Problem Statement

Most online local-LLM tutorials and hardware review sites target workstation GPUs (e.g., RTX 3090/4090/5090) or Apple Silicon Macs (`compute-market.com`, `modelfit.io`, `locallmgear.com`). Meanwhile, Indian university students and entry-level developers primarily work on **8 GB or 16 GB RAM laptops with CPU-only or modest integrated/entry-level GPUs**.

When these users try generic guides recommending 7B–14B models without explaining OS memory overhead, KV-cache sizing, or GGUF quantization (`Q4_K_M`), they immediately hit severe disk swapping, 1–2 tokens/sec bottlenecks, or out-of-memory crashes.

In the team's Milestone I Ubersuggest dataset (collected 15-10-2026), head terms like `local AI` (1,600/mo, KD 22) and `local LLM` (1,300/mo, KD 24) show clear search demand, while specific intent and troubleshooting terms such as `best local LLM` (210/mo, KD 15), `best local LLM for coding` (210/mo, KD 11), `Ollama not using GPU` (50/mo, KD 5), `GGUF quantization` (40/mo, KD 18), and low-volume hardware-tier/fix terms (`best local LLM for 8GB RAM`, `run LLM on CPU only`, `Ollama out of memory`, KD 5–13) offer realistic entry points for a new domain.

RunLocalAI solves this gap by organizing content into clear RAM/hardware tiers, publishing transparent memory formulas (weights + KV cache + OS headroom), and documenting copy-pasteable troubleshooting steps.

# Phase 1 — Competitor & SERP Analysis

**Audit Date:** 2026-11-25  
**Verification Standard:** Every domain below was directly checked via live HTTP requests (`200 OK`) and/or live web search on 2026-11-25. Third-party proprietary Domain Rating (Ahrefs DR) and Backlink Counts are marked `Not measured (requires paid Ahrefs/Semrush)` rather than fabricated.

---

## 1. Competitor Analysis (7 Live Competitors Audited)

| Competitor Domain | Observed `<title>` & Focus (25-11-2026) | Target Audience | Strengths | Directly Observed Weaknesses / Gaps | Opportunity for RunLocalAI |
|---|---|---|---|---|---|
| **1. `promptquorum.com`** | `PromptQuorum: 425 Local LLM Apps, Guides & Reviews` | Broad local-AI adopters & tool browsers | Huge directory (425 apps/tools); broad ecosystem coverage | Broad directory format lacks deep step-by-step walkthroughs for ordinary 8 GB CPU-only student laptops | Win specific low-RAM / CPU-only intent with dedicated laptop walkthroughs |
| **2. `pactentia.com`** | `Pactentia: Practical Local AI Guides` | Developers & technical users | Evidence-based guides covering GPU memory, coding assistants, private workflows | More oriented around GPU memory and developer workflows than entry-level 4–8 GB non-GPU student laptops | Target absolute beginners and CPU/iGPU setups with OS memory budgeting |
| **3. `locallmgear.com`** | `LocalLLMGear — Hands-on hardware guides for running AI locally` | PC builders, GPU buyers | Strong hardware buying guides for GPUs, workstations, and cloud rigs | Focuses on purchasing GPUs/workstations rather than getting models running on an existing zero-budget laptop | Capture students who cannot buy an RTX GPU |
| **4. `everylocalai.com`** | `Local AI Models Ranked: Benchmarks, VRAM & GPUs | Every Local AI` | Hardware enthusiasts comparing 150+ models | Data-rich benchmark tables, VRAM mappings, 280+ self-hosted tools | Overwhelming catalog for beginners; prioritizes GPU/VRAM rankings over CPU troubleshooting | Create simple beginner paths + error-fix pages (`Ollama out of memory`) |
| **5. `insiderllm.com`** | `InsiderLLM | InsiderLLM` (Meta Description: **Missing / N/A**) | Enthusiasts with RTX 3060 / 3090 GPUs | Deep technical tests and local coding agent security guides | **On-page SEO weakness observed:** duplicate brand title tag (`InsiderLLM | InsiderLLM`) and missing `<meta name="description">`; GPU-heavy focus | Outperform on clean on-page SEO (`Yoast SEO` titles/meta) + target non-GPU laptops |
| **6. `willitrunai.com`** | `Can I Run AI Locally? Check if My GPU or Mac Runs LLMs — Free` | Mac & GPU owners checking model fit | Interactive compatibility calculator (300+ models, tok/s, Q4/Q8 fit) | Tool/calculator utility rather than explanatory tutorial & error-troubleshooting hub | Complement calculator intent with human explanations of KV cache, swapping, and fixes |
| **7. `compute-market.com`** | `Compute Market — Best GPU for AI 2026 | AI Hardware Reviews` | High-budget AI builders (RTX 5090, 4090, 3090) | Strong transactional GPU review focus and workstation build guides | Zero focus on zero-cost CPU-only student laptops | Own the "no GPU / 8GB RAM / student laptop" sub-niche |

*(Additional tool/hub references seen in live SERPs: `modelfit.io` for Apple Silicon/NVIDIA recommendations, `localllm.in` for general educational guides + VRAM calculators.)*

---

## 2. SERP Analysis for Major Target Keywords

### Keyword 1: `best local LLM for 8GB RAM` / `run LLM without GPU`
- **Dominant Intent:** Commercial / Practical Informational (users want an immediate shortlist + commands they can run today).
- **Content Formats Ranking:** Structured hardware-tier lists, quick-answer summary boxes, memory budget breakdowns (subtracting 2–3 GB OS overhead from 8 GB total RAM), `Q4_K_M` warnings, and terminal commands (`ollama run ...`).
- **Common Content Gaps Found:**
  1. Many guides blindly recommend 7B/8B models for 8 GB laptops without warning that 8 GB total Windows/Linux RAM leaves only ~4–5 GB free after OS + browser/IDE, causing severe SSD swap!
  2. Few clearly explain that **3B–4B parameter models at `Q4_K_M` (e.g., Llama 3.2 3B, Qwen 2.5 / Qwen 3.5 3B–4B, Phi-4-mini, Qwen2.5-Coder 3B)** are the practical sweet spot on 8 GB CPU-only machines.
- **How RunLocalAI Beats the SERP:** Lead with an honest "Usable RAM Budget" box (8 GB total − 2.5–3 GB OS = ~4.5–5 GB usable), give exact `Q4_K_M` sizes, warn against `Q8` on 8 GB CPU-only machines, and link directly to our KV cache + OOM fix guides.

### Keyword 2: `run LLM locally`
- **Dominant Intent:** Actionable Step-by-Step Tutorial.
- **Content Formats Ranking:** 5-step numbered tutorials: (1) Hardware check, (2) Install Ollama (`curl -fsSL https://ollama.com/install.sh | sh` or Windows/macOS installer), (3) Pull & run first model, (4) Local OpenAI-compatible API on `localhost:11434/v1` with Python/cURL, (5) Optional GUI/IDE (Open WebUI, LM Studio, Continue/Cline).
- **How RunLocalAI Beats the SERP:** Clean step-by-step flow, accurate verified commands, clear explanation of how local inference differs from cloud APIs and AI answer engines, plus strong internal links to troubleshooting and RAM math.

### Keyword 3: `Ollama out of memory` & `Ollama not using GPU`
- **Dominant Intent:** Urgent Troubleshooting (user has an error right now and wants the exact command or setting to fix it).
- **Content Formats Ranking:** Cause-and-fix checklists with copy-paste terminal commands (`ollama ps`, `nvidia-smi`, `Modelfile` with `PARAMETER num_ctx 4096`, `keep_alive: 0`, `journalctl -u ollama`, Windows Graphics High Performance toggle, Docker `--gpus=all`).
- **How RunLocalAI Beats the SERP:** Separate **RAM/KV-cache OOM** cleanly from **GPU detection / CPU fallback**, put diagnostic commands (`ollama ps`) right at the top, and avoid fluff.

### Keyword 4: `LLM RAM requirements` & `Q4_K_M vs Q5_K_M`
- **Dominant Intent:** Technical Reference / Explainer.
- **Content Formats Ranking:** Formula breakdown (`(Params × Bits) / 8 + KV Cache + 0.5–1 GB overhead`), parameter-to-GB comparison tables (`3B–4B`, `7B–9B`, `13B–14B`, `30B–34B`, `70B`), and clear `Q4_K_M` (~4.5 bpw) vs `Q5_K_M` (~5.5 bpw) guidance.
- **How RunLocalAI Beats the SERP:** Combine the exact math formula, a scannable table, and practical rules for students (when to drop from `Q5_K_M` to `Q4_K_M` to avoid spilling into slow system RAM/swap).

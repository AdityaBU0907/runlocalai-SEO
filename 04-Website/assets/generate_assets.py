from PIL import Image, ImageDraw, ImageFont
import os

OUT_DIR = "/home/aditya/.gemini/antigravity/scratch/CSET489-SEO-Project/04-Website/assets"

def get_font(size, bold=False, mono=False):
    if mono:
        candidates = [
            "/usr/share/fonts/TTF/Hack-Bold.ttf" if bold else "/usr/share/fonts/TTF/Hack-Regular.ttf",
            "/usr/share/fonts/Adwaita/AdwaitaMono-Bold.ttf" if bold else "/usr/share/fonts/Adwaita/AdwaitaMono-Regular.ttf",
        ]
    else:
        candidates = [
            "/usr/share/fonts/TTF/OpenSans-Bold.ttf" if bold else "/usr/share/fonts/TTF/OpenSans-Regular.ttf",
            "/usr/share/fonts/Adwaita/AdwaitaSans-Regular.ttf",
        ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def draw_rounded_rect(draw, xy, radius, fill, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

# 1. Brand Logo (512x512)
def make_logo():
    img = Image.new("RGB", (512, 512), "#0F172A")
    d = ImageDraw.Draw(img)
    draw_rounded_rect(d, (24, 24, 488, 488), 72, "#1E293B", "#10B981", 6)
    f_big = get_font(135, bold=True, mono=True)
    f_sub = get_font(56, bold=True)
    f_tag = get_font(26, bold=False)
    d.text((155, 105), ">_", font=f_big, fill="#10B981")
    d.text((92, 295), "RunLocalAI", font=f_sub, fill="#F8FAFC")
    d.text((150, 372), "runlocalai.tech", font=f_tag, fill="#94A3B8")
    img.save(os.path.join(OUT_DIR, "runlocalai-logo.webp"), "WEBP", quality=88, method=6)

def base_canvas(badge, title, subtitle):
    img = Image.new("RGB", (1200, 630), "#0F172A")
    d = ImageDraw.Draw(img)
    for x in range(0, 1200, 60):
        d.line([(x, 0), (x, 630)], fill="#162033", width=1)
    for y in range(0, 630, 60):
        d.line([(0, y), (1200, y)], fill="#162033", width=1)
    f_badge = get_font(18, bold=True)
    draw_rounded_rect(d, (60, 42, 340, 80), 18, "#064E3B", "#10B981", 2)
    d.text((82, 49), badge, font=f_badge, fill="#34D399")
    d.text((60, 98), title, font=get_font(36, bold=True), fill="#F8FAFC")
    d.text((60, 150), subtitle, font=get_font(20, bold=False), fill="#94A3B8")
    d.text((60, 578), "RunLocalAI.tech  |  Hardware-First Local LLM Guides", font=get_font(17, bold=False), fill="#64748B")
    return img, d

# 2. Flagship workflow diagram
def make_workflow():
    img, d = base_canvas("BEGINNER WORKFLOW", "How Running an LLM Locally Works on Any Laptop", "4-step offline pipeline from GGUF weights to local API & chat")
    steps = [
        ("1. Check RAM", "8 GB = ~4.5 GB usable\n16 GB = ~11 GB usable", "#1E293B", "#38BDF8"),
        ("2. Install Ollama", "llama.cpp backend\nWindows, Mac, Linux", "#1E293B", "#10B981"),
        ("3. Pull Q4_K_M", "3B-4B GGUF model\nFits safely in RAM", "#1E293B", "#A78BFA"),
        ("4. Chat & API", "Terminal, Open WebUI,\nor localhost:11434", "#1E293B", "#F59E0B"),
    ]
    x = 60
    w = 245
    for idx, (head, body, bg, accent) in enumerate(steps):
        draw_rounded_rect(d, (x, 225, x + w, 495), 18, bg, accent, 3)
        draw_rounded_rect(d, (x + 16, 244, x + w - 16, 296), 10, "#0F172A")
        d.text((x + 28, 257), head, font=get_font(20, bold=True), fill=accent)
        d.multiline_text((x + 22, 328), body, font=get_font(18, bold=False), fill="#E2E8F0", spacing=12)
        if idx < 3:
            ax = x + w + 6
            d.line([(ax, 360), (ax + 22, 360)], fill="#64748B", width=4)
            d.polygon([(ax + 22, 352), (ax + 32, 360), (ax + 22, 368)], fill="#64748B")
        x += w + 33
    img.save(os.path.join(OUT_DIR, "run-llm-locally-workflow.webp"), "WEBP", quality=86, method=6)

# 3. Memory formula & laptop RAM tier chart
def make_ram_chart():
    img, d = base_canvas("MEMORY ARCHITECTURE", "LLM RAM & VRAM Budget: What Actually Uses Memory", "Total Footprint = Model Weights + KV Cache (Context) + OS Overhead")
    tiers = [
        ("8 GB RAM Laptop (CPU/iGPU)", "OS Overhead: ~2.5-3 GB  |  Safe Model Budget: ~4.5 GB", "Recommended: 3B-4B Q4_K_M (Llama 3.2 3B, Qwen 2.5 3B, Phi-4-mini)", "#38BDF8", 0.45),
        ("16 GB RAM Laptop / Mac", "OS Overhead: ~3-4 GB  |  Safe Model Budget: ~10-11 GB", "Recommended: 7B-14B Q4_K_M (Qwen2.5-Coder 7B, Gemma 12B)", "#10B981", 0.72),
        ("24+ GB VRAM / Workstation", "Dedicated VRAM Budget: 20+ GB for weights + long context", "Recommended: 20B-34B Q4_K_M / Q5_K_M with 32K+ context window", "#A78BFA", 0.94),
    ]
    y = 210
    for label, sub, rec, color, ratio in tiers:
        draw_rounded_rect(d, (60, y, 1140, y + 106), 14, "#1E293B", "#334155", 2)
        d.text((84, y + 12), label, font=get_font(22, bold=True), fill=color)
        d.text((84, y + 44), sub, font=get_font(16, bold=False), fill="#CBD5E1")
        d.text((84, y + 72), rec, font=get_font(16, bold=True), fill="#F8FAFC")
        bx1, bx2 = 840, 1115
        draw_rounded_rect(d, (bx1, y + 28, bx2, y + 54), 8, "#0F172A")
        draw_rounded_rect(d, (bx1, y + 28, int(bx1 + (bx2 - bx1) * ratio), y + 54), 8, color)
        y += 120
    img.save(os.path.join(OUT_DIR, "llm-memory-formula-chart.webp"), "WEBP", quality=86, method=6)

# 4. GGUF Quantization Q4_K_M vs Q5_K_M
def make_gguf_chart():
    img, d = base_canvas("GGUF QUANTIZATION", "FP16 vs Q8_0 vs Q5_K_M vs Q4_K_M (7B Model Footprint)", "How 4-bit and 5-bit K-quants shrink RAM needs for budget laptops")
    bars = [
        ("FP16 (16-bit baseline)", "~14.0 GB", 0.95, "#EF4444", "Requires 16+ GB VRAM just for weights"),
        ("Q8_0 (8-bit near-lossless)", "~7.5 GB", 0.54, "#F59E0B", "Too heavy for 8 GB laptops"),
        ("Q5_K_M (5.5 bpw quality)", "~5.1 GB", 0.39, "#38BDF8", "Great if 12-16 GB RAM available"),
        ("Q4_K_M (4.5 bpw default)", "~4.4 GB", 0.33, "#10B981", "Sweet spot for speed + low RAM"),
    ]
    y = 215
    for name, sz, frac, col, note in bars:
        draw_rounded_rect(d, (60, y, 1140, y + 78), 12, "#1E293B", "#334155", 2)
        d.text((80, y + 12), name, font=get_font(19, bold=True), fill="#F8FAFC")
        d.text((80, y + 44), note, font=get_font(15, bold=False), fill="#94A3B8")
        bx1, bx2 = 470, 990
        draw_rounded_rect(d, (bx1, y + 23, bx2, y + 53), 8, "#0F172A")
        draw_rounded_rect(d, (bx1, y + 23, int(bx1 + (bx2 - bx1) * frac), y + 53), 8, col)
        d.text((1010, y + 23), sz, font=get_font(21, bold=True), fill=col)
        y += 90
    img.save(os.path.join(OUT_DIR, "gguf-q4-vs-q5-comparison.webp"), "WEBP", quality=86, method=6)

# 5. Ollama Troubleshooting Flowchart
def make_troubleshoot():
    img, d = base_canvas("TROUBLESHOOTING", "Diagnosing Ollama Errors: OOM vs CPU Fallback", "Run 'ollama ps' first to see whether weights spilled to CPU or exceeded RAM")
    draw_rounded_rect(d, (350, 205, 850, 268), 14, "#1E293B", "#38BDF8", 3)
    d.text((405, 224), "Step 1: Run  'ollama ps'  while active", font=get_font(20, bold=True), fill="#38BDF8")
    d.line([(500, 268), (310, 315)], fill="#64748B", width=3)
    d.line([(700, 268), (890, 315)], fill="#64748B", width=3)

    draw_rounded_rect(d, (60, 315, 565, 540), 16, "#1E293B", "#F59E0B", 3)
    d.text((84, 334), "Out of Memory / Swapping", font=get_font(22, bold=True), fill="#F59E0B")
    d.multiline_text((84, 378), "- Switch to smaller model (3B/4B Q4_K_M)\n- Lower KV cache: PARAMETER num_ctx 4096\n- Unload idle models (keep_alive: 0)\n- Set OLLAMA_NUM_PARALLEL=1", font=get_font(17, bold=False), fill="#E2E8F0", spacing=12)

    draw_rounded_rect(d, (635, 315, 1140, 540), 16, "#1E293B", "#10B981", 3)
    d.text((660, 334), "Shows 100% CPU (GPU Ignored)", font=get_font(22, bold=True), fill="#10B981")
    d.multiline_text((660, 378), "- Verify driver: run nvidia-smi\n- Windows: Force High Performance GPU\n- Docker: add --gpus=all + toolkit\n- Check logs: journalctl -u ollama -n 50", font=get_font(17, bold=False), fill="#E2E8F0", spacing=12)

    img.save(os.path.join(OUT_DIR, "ollama-troubleshooting-flowchart.webp"), "WEBP", quality=86, method=6)

make_logo()
make_workflow()
make_ram_chart()
make_gguf_chart()
make_troubleshoot()
for f in sorted(os.listdir(OUT_DIR)):
    if f.endswith(".webp"):
        print(f, os.path.getsize(os.path.join(OUT_DIR, f)), "bytes")

import sys
sys.path.insert(0, "/tmp/pydeps")

import io
import os
import re
import docx
from PIL import Image as PILImage
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

doc = docx.Document()

for section in doc.sections:
    section.top_margin = Inches(0.85)
    section.bottom_margin = Inches(0.85)
    section.left_margin = Inches(0.9)
    section.right_margin = Inches(0.9)

style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(10.5)
style.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
style.paragraph_format.space_after = Pt(5)
style.paragraph_format.line_spacing = 1.15

def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=80, bottom=80, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_heading_custom(text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = 'Calibri'
    if level == 0:
        r.font.size = Pt(16)
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    elif level == 1:
        r.font.size = Pt(13)
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    else:
        r.font.size = Pt(11)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p

def add_rich_text(p, text, size_pt=9.5):
    parts = re.split(r'(\[\[.*?\]\])', text)
    for part in parts:
        if not part:
            continue
        if part.startswith('[[') and part.endswith(']]'):
            r = p.add_run(part[2:-2])
            r.bold = True
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW
            r.font.size = Pt(size_pt)
        else:
            r = p.add_run(part)
            r.font.size = Pt(size_pt)

def add_styled_table(headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        cell = hdr_cells[i]
        set_cell_shading(cell, "E2E8F0")
        set_cell_margins(cell)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        if col_widths and i < len(col_widths):
            cell.width = Inches(col_widths[i])

    for r_idx, row_data in enumerate(rows):
        row_cells = table.rows[r_idx + 1].cells
        for c_idx, val in enumerate(row_data):
            cell = row_cells[c_idx]
            set_cell_margins(cell)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.1
            add_rich_text(p, str(val), size_pt=9.5)
            if col_widths and c_idx < len(col_widths):
                cell.width = Inches(col_widths[c_idx])

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(2)
    return table

def add_screenshot_box(fig_label):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(f"[INSERT SCREENSHOT HERE — {fig_label}]")
    r.bold = True
    r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    r.font.size = Pt(9.5)

EVID_ROOT = "/home/aditya/.gemini/antigravity/scratch/CSET489-SEO-Project"

def add_figure_or_placeholder(fig_label, rel_path, caption, max_w=5.5, max_h=2.75):
    full_path = os.path.join(EVID_ROOT, rel_path) if rel_path else ""
    if full_path and os.path.exists(full_path):
        buf = io.BytesIO()
        with PILImage.open(full_path) as im:
            w_px, h_px = im.size
            im.convert("RGB").save(buf, format="PNG")
        buf.seek(0)
        aspect = w_px / max(1, h_px)
        w_in = min(max_w, max_h * aspect)
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.paragraph_format.keep_with_next = True
        p_img.add_run().add_picture(buf, width=Inches(w_in))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r = p_cap.add_run(caption)
        r.italic = True
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    else:
        add_screenshot_box(caption)

# ================= COVER PAGE =================
add_heading_custom("CSET489 Mini-Project – Milestone II Report", level=0)
add_heading_custom("Cover Page", level=1)

cover_lines = [
    ("Bennett University – School of Computer Science Engineering and Technology (SCSET)", True),
    ("Course: CSET489 – Search Engine Optimization", False),
    ("Programme / Semester: B.Tech CSE, Semester VII, 2026–27", False),
    ("Assessment: Mini-Project, Milestone II – SEO Implementation, Content, Backlinking, Analytics & Evaluation (20 marks)", False),
    ("Course Facilitator: Dr. Saumitra Gangwar", False),
]
for txt, b in cover_lines:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(txt)
    r.bold = b

add_styled_table(
    ["Field", "Entry"],
    [
        ["Team ID (generate using the portal)", "SE071"],
        ["Team Name", "RunLocalAI"],
        ["Live Website URL (https://...) and hosting (VPS provider, or static host)", "https://runlocalai.tech (Microsoft Azure – runlocalai-vm, Standard B2als_v2, India South Central)"],
        ["Blog Article URL (with the outbound links)", "https://runlocalai.tech/run-llm-locally/"],
        ["UpdraftPlus Backup Link (Google Drive, public)", "https://drive.google.com/drive/folders/1tVbMQBPwq1igsLZZtdq4-VR2xxWcc5LT?usp=sharing"],
        ["Submission Date (DD-MM-YYYY)", "27-11-2026"],
    ],
    col_widths=[2.6, 4.1]
)

add_heading_custom("Team Members", level=2)
add_styled_table(
    ["S. No.", "Full Name", "Enrolment No.", "Role (Leader / Member)"],
    [
        ["1", "Aditya Raj", "E23CSEU0907", "Leader"],
        ["2", "Aman Raj", "E23CSEU0928", "Member"],
        ["3", "Raaghav Sharma", "E23CSEU0914", "Member"],
        ["4", "Harsh Vardhan Singh", "E23CSEU0916", "Member"],
    ],
    col_widths=[0.7, 2.3, 1.7, 2.0]
)

add_heading_custom("Team Contribution Statement", level=2)
add_styled_table(
    ["Task", "Report Section", "Led by (Enrolment No.)", "Supported by (Enrolment No.)"],
    [
        ["Technical, on-page SEO and schema", "1", "E23CSEU0907", "E23CSEU0928"],
        ["Performance and security optimization", "2", "E23CSEU0928", "E23CSEU0907"],
        ["Website content creation", "3", "E23CSEU0914", "E23CSEU0916"],
        ["Outbound links in the blog article", "4", "E23CSEU0914", "E23CSEU0907"],
        ["GSC and GA4 setup and reporting", "5–6", "E23CSEU0916", "E23CSEU0907"],
        ["SEO audit and corrective actions", "7–8", "E23CSEU0907", "E23CSEU0916"],
        ["Backup and report compilation", "9–10", "E23CSEU0928", "E23CSEU0914"],
    ],
    col_widths=[2.5, 1.0, 1.6, 1.6]
)

add_styled_table(
    ["Enrolment No.", "Name", "Share of Work (%)"],
    [
        ["E23CSEU0907", "Aditya Raj", "25%"],
        ["E23CSEU0928", "Aman Raj", "25%"],
        ["E23CSEU0914", "Raaghav Sharma", "25%"],
        ["E23CSEU0916", "Harsh Vardhan Singh", "25%"],
    ],
    col_widths=[1.8, 2.9, 2.0]
)

# ================= SECTION 1 =================
add_heading_custom("1. Technical & On-Page SEO", level=1)
p = doc.add_paragraph()
r = p.add_run("SEO plugin used: ")
r.bold = True
p.add_run("Yoast SEO (v28.9)")

add_styled_table(
    ["Element", "Done (Y/N)", "How / Setting Used", "Figure No."],
    [
        ["Unique title and meta description on every page", "Y", "Configured custom Yoast SEO titles (25–58 chars) and meta descriptions across all 6 pages, 12 articles, and 4 category archives.", "Figure 1"],
        ["One H1 per page, logical H2/H3 structure", "Y", "Single H1 per page enforced via GeneratePress + custom is_home() header hook on /guides/, followed by structured H2/H3 subsections and TOC jump links.", "Figure 2"],
        ["SEO-friendly permalinks (/%postname%/)", "Y", "WordPress permalinks set to /%postname%/; Nginx enforces 301 redirect from http:// and https://www. to https://runlocalai.tech/.", "Figure 3"],
        ["XML sitemap generated (give URL)", "Y", "Yoast SEO sitemap active at https://runlocalai.tech/sitemap_index.xml (declared in /robots.txt, plus AI summary at /llms.txt).", "Figure 4"],
        ["Breadcrumbs enabled", "Y", "Enabled in Yoast SEO (breadcrumbs-enable) and rendered above entry titles via generate_before_entry_title hook.", "Figure 5"],
        ["OpenGraph / social tags", "Y", "Yoast OpenGraph & Twitter Cards enabled with compressed 1200x630 WebP featured/default images.", "Figure 6"],
        ["Schema: Organization or WebSite", "Y", "Yoast JSON-LD graph emits Organization (with 512x512 WebP logo) and WebSite across all site URLs.", "Figure 7"],
        ["Schema: Article (on blog post)", "Y", "Yoast JSON-LD emits Article, BreadcrumbList, and Person on all 12 posts, plus dynamic FAQPage JSON-LD matching visible FAQs.", "Figure 7"],
        ["Internal links between pages", "Y", "29 internal links on Homepage, 13 on /about/, and 14 page-to-page links + 7 TOC jump links inside /run-llm-locally/ across 4 topic clusters.", "Figure 2"],
    ],
    col_widths=[1.9, 0.7, 3.3, 0.8]
)

p = doc.add_paragraph()
r = p.add_run("Schema validation: ")
r.bold = True
add_rich_text(p, "Tested URL: https://runlocalai.tech/run-llm-locally/ in Google Rich Results Test (27-11-2026). Result: 2 valid items detected — Articles (1 valid item detected) and Breadcrumbs (1 valid item detected), with 0 errors and 0 warnings.", size_pt=10.5)
add_figure_or_placeholder("Figure 1", "05-Technical-SEO/fig-01-yoast-seo-settings.png", "Figure 1: Yoast SEO unique title, focus keyphrase, and meta description configuration.")
add_figure_or_placeholder("Figure 2", "04-Website/Pages/hardware-guides-category.jpg", "Figure 2: Live Hardware Guides hub showing single H1 heading, 1-line navigation, and internal post/category links.")
add_figure_or_placeholder("Figure 3", "05-Technical-SEO/fig-03-permalinks.jpg", "Figure 3: WordPress permalink settings (/%postname%/) and HTTPS canonical configuration.")
add_figure_or_placeholder("Figure 4", "05-Technical-SEO/fig-04-sitemap.png", "Figure 4: Live Yoast XML sitemap index at https://runlocalai.tech/sitemap_index.xml.")
add_figure_or_placeholder("Figure 5", "05-Technical-SEO/fig-05-breadcrumbs.jpg", "Figure 5: Live flagship article showing Yoast breadcrumbs above the single H1 heading and Quick Answer block.")
add_figure_or_placeholder("Figure 6", "05-Technical-SEO/fig-06-opengraph.png", "Figure 6: OpenGraph meta tags in page HTML source.")
add_figure_or_placeholder("Figure 7", "05-Technical-SEO/fig-07-rich-results.png", "Figure 7: Google Rich Results Test validation output for /run-llm-locally/.")

# ================= SECTION 2 =================
add_heading_custom("2. Performance & Security", level=1)
add_styled_table(
    ["Metric (mobile)", "Before", "After", "Tool", "Test Date"],
    [
        ["PageSpeed Insights performance score", "Not separately captured (pre-cache TTFB up to 2.64s–3.03s)", "100", "PageSpeed Insights", "27-11-2026"],
        ["Largest Contentful Paint (LCP, s)", "Not separately captured", "0.9 s", "PageSpeed Insights", "27-11-2026"],
        ["Interaction to Next Paint (INP, ms) or TBT (ms)", "Not separately captured", "0 ms (TBT)", "PageSpeed Insights", "27-11-2026"],
        ["Cumulative Layout Shift (CLS)", "Not separately captured", "0", "PageSpeed Insights", "27-11-2026"],
        ["GTmetrix grade", "Not separately captured", "A (Perf 90%, Struct 98%)", "GTmetrix", "27-11-2026"],
        ["Total page size (MB)", "Not separately captured", "0.05 MB (52.9 KB, 5 req)", "GTmetrix", "27-11-2026"],
    ],
    col_widths=[2.2, 1.4, 1.1, 1.1, 0.9]
)

add_styled_table(
    ["Optimization Applied", "Plugin / Method"],
    [
        ["Caching", "WP Super Cache (full-page supercache mode) + Nginx 30-day immutable browser cache headers for static assets"],
        ["Image compression and WebP conversion", "All diagrams and site logo generated and served natively in compressed WebP (7.8 KB to 46 KB) with explicit width/height attributes"],
        ["Cloudflare CDN and SSL mode", "Not used — DNS hosted on Name.com; HTTPS (HTTP/2) terminated directly on Nginx via Let's Encrypt (Certbot auto-renewal active)"],
        ["Other (minification, lazy loading, etc.)", "Autoptimize (HTML/CSS/JS minification & deferred JS), Nginx Gzip (level 6), fetchpriority='high' on hero images, security headers (nosniff, SAMEORIGIN, Referrer-Policy)"],
    ],
    col_widths=[2.4, 4.3]
)
add_figure_or_placeholder("Figure 8a", "05-Technical-SEO/Speed/fig-08b-psi-after.png", "Figure 8a: PageSpeed Insights mobile report (100/100 across Performance, Accessibility, Best Practices, and SEO; 0.9s LCP).")
add_figure_or_placeholder("Figure 8b", "05-Technical-SEO/Speed/fig-08c-gtmetrix-after.jpg", "Figure 8b: GTmetrix performance summary (Grade A, 90% Performance, 98% Structure).")
add_figure_or_placeholder("Figure 8c", "05-Technical-SEO/Speed/fig-08d-gtmetrix-details.png", "Figure 8c: GTmetrix Page Details showing 52.9 KB total page size and 5 requests.")

# ================= SECTION 3 =================
add_heading_custom("3. Keyword-Based Content", level=1)
add_styled_table(
    ["Page", "URL", "Target Keyword", "Word Count", "Internal Links", "Outbound Citations"],
    [
        ["Homepage", "https://runlocalai.tech/", "local LLM", "605", "29", "0"],
        ["About Us", "https://runlocalai.tech/about/", "RunLocalAI", "339", "13", "0"],
        ["Blog Article", "https://runlocalai.tech/run-llm-locally/", "run LLM locally", "1,263", "14", "2"],
    ],
    col_widths=[0.95, 1.95, 1.15, 0.75, 0.9, 1.0]
)

p = doc.add_paragraph()
p.add_run(
    "The target keyword \"run LLM locally\" carries strong informational tutorial intent from students and beginner developers who want step-by-step instructions for ordinary laptops. "
    "Our flagship article satisfies this intent immediately with a quick-answer summary, an 8 GB/16 GB hardware-tier table, five chronological Ollama setup and Python API steps, and a practical FAQ section—matching the structured guide format ranking in search results."
)

# ================= SECTION 4 =================
add_heading_custom("4. Outbound Links in the Blog Article", level=1)
add_styled_table(
    ["Item", "Entry"],
    [
        ["Blog article URL", "https://runlocalai.tech/run-llm-locally/"],
        ["Link 1: seonalabs.com page linked", "https://seonalabs.com"],
        ["Link 1: anchor text", "AI search visibility programs"],
        ["Link 2: authority page linked", "https://en.wikipedia.org/wiki/Large_language_model"],
        ["Link 2: anchor text", "large language model architecture"],
        ["rel attribute of both links (from the page source)", "None (clean <a> tags without rel='nofollow', 'sponsored', or 'ugc')"],
    ],
    col_widths=[2.6, 4.1]
)
add_figure_or_placeholder("Figure 9a", "04-Website/Articles/fig-09a-seonalabs-source.png", "Figure 9a: Page HTML source showing clean outbound link to https://seonalabs.com.")
add_figure_or_placeholder("Figure 9b", "04-Website/Articles/fig-09b-authority-source.png", "Figure 9b: Page HTML source showing clean outbound link to https://en.wikipedia.org/wiki/Large_language_model.")

# ================= SECTION 5 =================
add_heading_custom("5. Google Search Console & GA4 Setup", level=1)
add_styled_table(
    ["Item", "Status / Value", "Figure No."],
    [
        ["GSC property type (Domain / URL prefix) and verification method (DNS / HTML)", "URL prefix (https://runlocalai.tech/) — Verified via HTML file & Domain name provider (Google Site Kit)", "Figure 10"],
        ["Sitemap submitted (URL and status)", "https://runlocalai.tech/sitemap_index.xml — Success (22 discovered pages, last read 27-11-2026)", "Figure 11"],
        ["Pages indexed / not indexed", "0 indexed / 22 discovered (Discovered – currently not indexed; indexing requested for /run-llm-locally/ on 27-11-2026)", "Figure 12"],
        ["GA4 Measurement ID (G-...) and how installed", "G-X96J72DKVG — Installed automatically via Google Site Kit (site-wide tag active)", "Figure 13"],
        ["Real-time report showing an active user", "Yes — 1 active user (India) verified in GA4 Realtime", "Figure 14"],
        ["Custom event created (event name and trigger)", "flagship_guide_view — triggers when event_name equals page_view AND page_location contains run-llm-locally", "Figure 15"],
    ],
    col_widths=[2.7, 3.1, 0.9]
)
add_figure_or_placeholder("Figure 10", "06-Analytics/Search-Console/fig-10-gsc-verified.png", "Figure 10: Google Search Console verified property.")
add_figure_or_placeholder("Figure 11", "06-Analytics/Search-Console/fig-11-gsc-sitemap.png", "Figure 11: Google Search Console submitted sitemap status (sitemap_index.xml).")
add_figure_or_placeholder("Figure 12", "06-Analytics/Search-Console/fig-12-gsc-indexing-perf.png", "Figure 12: Google Search Console Pages indexing & Performance report.")
add_figure_or_placeholder("Figure 13", "06-Analytics/GA4/fig-13-ga4-setup.jpg", "Figure 13: Google Site Kit connected to Search Console and Google Analytics 4.")
add_figure_or_placeholder("Figure 14", "06-Analytics/GA4/fig-14-ga4-realtime.png", "Figure 14: GA4 Real-Time report showing 1 active user in India and Measurement ID G-X96J72DKVG.")
add_figure_or_placeholder("Figure 15", "06-Analytics/GA4/fig-15-ga4-custom-event.png", "Figure 15: GA4 custom event configuration.")

# ================= SECTION 6 =================
add_heading_custom("6. Performance Reporting & Ranking Analysis", level=1)
add_styled_table(
    ["Date Range", "Impressions", "Clicks", "CTR (%)", "Average Position"],
    [
        ["27-11-2026 (initial verification day)", "0", "0", "0%", "N/A (newly verified)"],
    ],
    col_widths=[2.3, 1.1, 1.0, 1.0, 1.3]
)

p = doc.add_paragraph()
r = p.add_run("Top queries (up to 5):")
r.bold = True
add_styled_table(
    ["Query", "Impressions", "Clicks", "Average Position", "In Milestone I keyword list? (Y/N)"],
    [
        ["No query data yet (newly verified 27-11-2026; 22 pages discovered via sitemap)", "0", "0", "N/A", "N/A"],
    ],
    col_widths=[2.5, 0.9, 0.8, 1.1, 1.4]
)

p = doc.add_paragraph()
add_rich_text(
    p,
    "Because runlocalai.tech underwent a clean rebuild on 25-11-2026 and Google Search Console verification, sitemap submission (22 discovered pages, status: Success), and URL indexing requests occurred on 27-11-2026 immediately prior to Milestone II submission, current Search Console metrics are 0 impressions and 0 clicks. Search indexing and ranking accumulation naturally require several days to weeks after Googlebot processes XML sitemaps and internal links. Live crawl checks and Google Rich Results validation confirm canonical URLs, robots.txt, and JSON-LD schema are cleanly readable without blocking directives. Post-submission, we expect low-difficulty long-tail tutorials (such as best local LLM for 8GB RAM and Ollama out-of-memory fixes) to gain impressions before competitive head keywords.",
    size_pt=10.5
)

# ================= SECTION 7 =================
add_heading_custom("7. SEO Audit & Issue Identification", level=1)
p = doc.add_paragraph()
r = p.add_run("Audit tool and date: ")
r.bold = True
add_rich_text(p, "Custom Python Live HTTP/HTML/JSON-LD SEO Crawler (25-11-2026 initial baseline & 27-11-2026 post-optimization verification)", size_pt=10.5)

add_styled_table(
    ["#", "Issue", "Category", "Severity (High / Medium / Low)", "Pages Affected", "Example URL"],
    [
        ["1", "WordPress siteurl and home pointed to raw IP http://172.198.137.130 instead of https://runlocalai.tech", "Technical", "High", "All pages (pre-rebuild)", "https://runlocalai.tech/"],
        ["2", "No page caching or CSS/JS minification active (uncached TTFB up to 2.64s–3.03s)", "Performance", "High", "22 URLs", "https://runlocalai.tech/category/setup-concepts/"],
        ["3", "Missing H1 tag on /guides/ archive index and missing explicit Nginx www. 301 redirect", "Technical / On-Page", "Medium", "1 page + www host", "https://runlocalai.tech/guides/"],
        ["4", "Category archive pages missing meta description tags (Desc=0)", "On-Page", "Medium", "4 category URLs", "https://runlocalai.tech/category/hardware-guides/"],
        ["5", "Low initial word count on supporting posts and SEO titles >65 chars on 3 posts", "On-Page / Content", "Medium", "12 posts", "https://runlocalai.tech/best-local-llm/"],
    ],
    col_widths=[0.35, 2.05, 0.95, 0.85, 0.95, 1.55]
)

# ================= SECTION 8 =================
add_heading_custom("8. Corrective Actions & Impact", level=1)
add_styled_table(
    ["Issue # (from Section 7)", "Fix Applied", "Before", "After", "Worked? (Y / Partly / N)"],
    [
        ["1", "Clean WordPress 7.1.5 reinstall; WP_HOME/WP_SITEURL pinned to https://runlocalai.tech; Nginx 301 redirects for http:// and www.", "Raw IP http://172.198.137.130", "Canonical https://runlocalai.tech (HTTP/2 200, www -> 301)", "Y"],
        ["2", "Enabled WP Super Cache (supercache), Autoptimize (HTML/CSS/JS minify + defer), Nginx Gzip, and WebP assets", "Uncached PHP; max TTFB 2.64s–3.03s", "Cached HTML active; avg TTFB 0.302s across 22 URLs", "Y"],
        ["3", "Added is_home() H1 header hook in MU-plugin and dedicated Nginx www. 301 server block", "H1=0 on /guides/", "H1=1 across all 22 audited URLs", "Y"],
        ["4", "Added wpseo_metadesc and wpseo_title filter hooks for category archives", "Desc=0 on all 4 categories", "Unique descriptions & clean titles on all 4 categories", "Y"],
        ["5", "Expanded all 12 guides with FAQs/FAQPage JSON-LD, removed duplicate featured images, and shortened all SEO titles under 60 chars", "Titles up to 72 chars; 16 issues", "Titles 25–58 chars; 0 remaining audit issues", "Y"],
    ],
    col_widths=[0.75, 2.25, 1.35, 1.55, 0.8]
)

p = doc.add_paragraph()
p.add_run(
    "Updating WordPress's wpseo_taxonomy_meta option directly via WP-CLI did not populate meta descriptions on category archive pages in Yoast SEO 28.9, because Yoast's Indexables engine reads cached table records rather than raw serialized options. "
    "After re-crawling and seeing Desc=0 remain on all four category archives, we fixed it using wpseo_metadesc and wpseo_title filter hooks in our custom MU-plugin and flushing WP Super Cache."
)
add_figure_or_placeholder("Figure 16", "05-Technical-SEO/fig-16-seo-audit.png", "Figure 16: SEO Audit verification & corrective actions screenshot.")

# ================= SECTION 9 =================
add_heading_custom("9. UpdraftPlus Backup", level=1)
add_styled_table(
    ["Item", "Entry"],
    [
        ["Backup date", "27-11-2026"],
        ["Contents included (database, plugins, themes, uploads, others)", "Database (56 tables), plugins, themes, uploads, mu-plugins, others (Full backup)"],
        ["Total size (MB)", "37.2 MB"],
        ["Google Drive link, shared as \"Anyone with the link\"", "https://drive.google.com/drive/folders/1tVbMQBPwq1igsLZZtdq4-VR2xxWcc5LT?usp=sharing"],
    ],
    col_widths=[3.1, 3.6]
)
add_figure_or_placeholder("Figure 17", "03-Infrastructure/Hosting/fig-17-updraftplus-drive.png", "Figure 17: UpdraftPlus backup completion & Google Drive public sharing link screenshot.")

# ================= SECTION 10 =================
add_heading_custom("10. Reflection", level=1)
p = doc.add_paragraph()
p.add_run(
    "The biggest impact on RunLocalAI's SEO came from fixing canonical infrastructure and keyword mapping together: replacing the raw-IP WordPress stub with canonical HTTPS URLs, lightweight GeneratePress markup, WP Super Cache + Autoptimize speed tuning, and 12 interlinked hardware-first guides mapped strictly one-to-one against low-difficulty Milestone I and SERP-discovered keywords. "
    "If we could redo one thing, we would connect Google Search Console immediately after Milestone I deployment so multiple weeks of real impression data accumulated before Milestone II evaluation. "
    "One practical lesson not covered in lectures was how plugin caching layers and theme hooks (such as GeneratePress omitting H1 on blog post index pages and Yoast Indexables ignoring direct option writes) must be verified directly in live HTML crawls."
)

# ================= SECTION 11 =================
add_heading_custom("11. AI Use Disclosure & Declaration", level=1)
add_styled_table(
    ["Tool or AI Assistant", "What It Was Used For", "Section(s)"],
    [
        ["Google Antigravity (Gemini / Claude)", "Infrastructure audit, Nginx/WordPress clean rebuild automation, SEO crawl auditing, and report structuring (all server checks and metrics verified directly)", "Cover, 1, 2, 3, 4, 7, 8, 10, 11"],
        ["Ubersuggest", "Keyword search volume and SEO difficulty metrics retained from Milestone I dataset", "3"],
        ["Yoast SEO, Google Site Kit, PageSpeed Insights, GTmetrix, Rich Results Test, UpdraftPlus", "WordPress on-page SEO/schema, GSC & GA4 setup, performance testing, schema validation, and backup creation", "1, 2, 5, 6, 9"],
    ],
    col_widths=[1.8, 3.6, 1.3]
)

p = doc.add_paragraph()
p.add_run(
    "We declare that this report and our website content are our own work, that all data was collected by us using the tools named, and that all sources are cited. We understand that copied content, fabricated data, or undisclosed AI-generated content will be treated as academic misconduct."
)

# ================= APPENDIX =================
doc.add_page_break()
add_heading_custom("Appendix: Figure List", level=1)
add_styled_table(
    ["Figure No.", "Caption", "Section"],
    [
        ["Figure 1", "Yoast SEO unique title and meta description settings", "1"],
        ["Figure 2", "Live Hardware Guides hub and article H1 structure with internal links", "1, 3"],
        ["Figure 3", "WordPress permalinks (/%postname%/) and HTTPS canonical redirect", "1"],
        ["Figure 4", "Yoast XML sitemap index at https://runlocalai.tech/sitemap_index.xml", "1"],
        ["Figure 5", "Yoast breadcrumbs displayed on live article page", "1"],
        ["Figure 6", "OpenGraph meta tags in page HTML source", "1"],
        ["Figure 7", "Google Rich Results Test validation output for /run-llm-locally/", "1"],
        ["Figure 8a–8c", "PageSpeed Insights (Mobile 100/100) & GTmetrix (Grade A, 52.9 KB) results", "2"],
        ["Figure 9a–9b", "HTML source of /run-llm-locally/ showing both outbound links (seonalabs.com & Wikipedia)", "4"],
        ["Figure 10", "Google Search Console verified property (HTML file & Domain name provider)", "5"],
        ["Figure 11", "Google Search Console submitted sitemap status (Success — 22 pages)", "5"],
        ["Figure 12", "Google Search Console URL Inspection & indexing request for /run-llm-locally/", "5, 6"],
        ["Figure 13", "Google Site Kit dashboard connected to Search Console & GA4", "5"],
        ["Figure 14", "GA4 Real-Time report showing 1 active user (India) & G-X96J72DKVG", "5"],
        ["Figure 15", "GA4 custom event configuration (flagship_guide_view)", "5"],
        ["Figure 16", "Live Python SEO Audit verification across 22 URLs (0 issues)", "7, 8"],
        ["Figure 17", "UpdraftPlus Google Drive backup folder (6 archives, 37.2 MB)", "9"],
    ],
    col_widths=[1.1, 4.6, 1.0]
)

OUT_DOCX = "/home/aditya/.gemini/antigravity/scratch/CSET489-SEO-Project/07-Reports/CSET489_M2_SE071.docx"
doc.save(OUT_DOCX)
doc.save("/home/aditya/.gemini/antigravity/scratch/CSET489-SEO-Project/07-Reports/CSET489_M2_FILL_THIS.docx")
print("Saved filled template DOCX:", OUT_DOCX)

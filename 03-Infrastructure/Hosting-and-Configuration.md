# Phase 3 & Phase 4 — Hosting, Infrastructure & WordPress Configuration

**Domain:** `runlocalai.tech` (Name.com, valid until 2027-10-14)  
**Hosting:** Microsoft Azure for Students (`runlocalai-vm`, India South Central Zone 1, Standard B2als_v2: 2 vCPU, 3.8 GiB RAM, 29 GiB OS disk)  
**Remaining Credits:** ₹8,383 / ₹9,523 (expires 2027-10-18)  

---

## 1. Hosting Comparison (Academic & Cost Evaluation)

| Option | Monthly Cost | HTTPS & Control | Pros | Cons | Verdict |
|---|---|---|---|---|---|
| **Azure for Students VM (`runlocalai-vm`)** *(Current)* | ~₹720/mo covered by ₹8,383 free student credits | Full Nginx + Let's Encrypt Certbot control | Zero out-of-pocket cost until credits run out; supports dynamic WordPress, Yoast SEO, Google Site Kit, UpdraftPlus | Credits expire Oct 2027; requires basic Linux maintenance | **Selected** for active project + viva (already funded by free student credits) |
| **Shared WordPress Hosting (Hostinger/Namecheap)** | ₹150–₹300/mo real cash | Managed SSL | Easy cPanel | Real out-of-pocket spend; slower shared resources | Not needed while Azure Student credits cover 10+ months |
| **Free Static Export (Simply Static + Cloudflare Pages / GitHub Pages)** | ₹0/mo | Free Edge SSL | Zero ongoing server cost after Milestone II; fast CDN | Loses live WordPress admin/plugins unless re-exported; extra migration step | **Recommended backup/long-term fallback** before Azure credits expire or if team pauses VM after Dec 31, 2026 |

---

## 2. Clean Rebuild & Infrastructure Summary

### What Was Cleaned (Phase 0)
- Dropped old WordPress database (`runlocalai_wp`) and DB user (`runlocalai_user`).
- Removed old `/var/www/runlocalai/*` files (which contained only default post/page and misconfigured `http://172.198.137.130` site/home URLs).
- Removed stray `/etc/nginx/sites-available/runlocalaisudo` file.
- Preserved domain (`runlocalai.tech`), DNS records (Name.com `A` and `CNAME`), Azure VM, Nginx, PHP 8.3-FPM, MariaDB, and Let's Encrypt SSL (valid through `2027-01-13`, `certbot.timer` active).

### What Was Configured (Phase 3 & Phase 4)
- **WordPress 7.1.5** freshly installed in `/var/www/runlocalai` with dedicated database `runlocalai_db` (table prefix `rla_`).
- **Canonical Domain & HTTPS:** `WP_HOME` and `WP_SITEURL` pinned to `https://runlocalai.tech`; `FORCE_SSL_ADMIN` enabled; `DISALLOW_FILE_EDIT` enabled.
- **Nginx Technical SEO & Security:**
  - `http://runlocalai.tech`, `http://www.runlocalai.tech`, and `https://www.runlocalai.tech` all `301` redirect to canonical `https://runlocalai.tech`.
  - Gzip compression enabled for HTML, CSS, JS, JSON, XML, RSS, and SVG (`/etc/nginx/conf.d/gzip-seo.conf`).
  - Static asset caching (`30d`, `Cache-Control: public, immutable`).
  - Security headers (`X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`), `server_tokens off`, and direct blocking of `/wp-config.php` and `.ht*`.
- **Theme:** `GeneratePress` (v3.6.1) — lightweight, accessible, mobile-responsive SEO theme; default unused themes removed.
- **Essential Plugins Only (4 plugins — zero bloat):**
  1. `wordpress-seo` (Yoast SEO 28.9) — XML sitemap (`/sitemap_index.xml`), breadcrumbs, title/meta templates, Schema.org graph.
  2. `wp-super-cache` (3.1.5) — page caching (`WP_CACHE` enabled).
  3. `google-site-kit` (1.192.0) — official Google Search Console & GA4 integration.
  4. `updraftplus` (1.26.16) — Google Drive backup integration (required for Milestone II).
- **Pages & Navigation:** `About`, `Contact`, `Privacy Policy`, `Terms of Use`; primary menu assigned to GeneratePress `primary` slot; categories (`Hardware Guides`, `Model Guides`, `Setup & Concepts`, `Troubleshooting`).
- **Crawlability:** `robots.txt` verified at `https://runlocalai.tech/robots.txt` pointing to `https://runlocalai.tech/sitemap_index.xml`.

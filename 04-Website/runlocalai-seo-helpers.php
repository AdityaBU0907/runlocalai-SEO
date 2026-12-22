<?php
/**
 * Plugin Name: RunLocalAI SEO & Theme Polish
 * Description: Breadcrumbs, archive H1 fix, dynamic FAQPage JSON-LD matching visible FAQs, TOC/Related UI styles, and LCP optimization.
 * Version: 1.2.0
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

// 1. Render Yoast SEO breadcrumbs cleanly on single posts, pages (except front page), and archives
add_action( 'generate_before_entry_title', function() {
    if ( is_front_page() ) {
        return;
    }
    if ( function_exists( 'yoast_breadcrumb' ) ) {
        yoast_breadcrumb( '<nav aria-label="Breadcrumb" class="rla-breadcrumbs">', '</nav>' );
    }
}, 5 );

// Freshness badge on single posts
add_action( 'generate_after_entry_title', function() {
    if ( is_single() ) {
        echo '<p class="rla-meta-note">Updated: ' . esc_html( get_the_modified_date( 'F j, Y' ) ) . ' &bull; Hardware-First Local AI Guide</p>';
    }
}, 15 );

add_action( 'generate_before_main_content', function() {
    if ( is_archive() && function_exists( 'yoast_breadcrumb' ) ) {
        yoast_breadcrumb( '<nav aria-label="Breadcrumb" class="rla-breadcrumbs" style="margin-bottom:1rem;">', '</nav>' );
    }
    if ( is_home() && ! is_front_page() ) {
        if ( function_exists( 'yoast_breadcrumb' ) ) {
            yoast_breadcrumb( '<nav aria-label="Breadcrumb" class="rla-breadcrumbs" style="margin-bottom:0.75rem;">', '</nav>' );
        }
        echo '<header class="page-header"><h1 class="page-title">All Local AI &amp; LLM Guides</h1><p>Step-by-step tutorials for running open-source models on 8GB RAM, 16GB RAM, and CPU-only laptops.</p></header>';
    }
}, 5 );

// 2. Clean minimalist CSS for tables, code blocks, callouts, TOC, Related Guides, and breadcrumbs
add_action( 'wp_head', function() {
    ?>
    <style id="runlocalai-clean-ui">
    .rla-breadcrumbs { font-size: 0.875rem; color: #475569; margin-bottom: 0.75rem; }
    .rla-breadcrumbs a { color: #0f766e; text-decoration: none; font-weight: 500; }
    .rla-breadcrumbs a:hover { text-decoration: underline; }
    .rla-meta-note { font-size: 0.85rem; color: #475569; margin: 0.35rem 0 1rem 0; font-weight: 500; }
    .entry-content table, .rla-table { width: 100%; border-collapse: collapse; margin: 1.5rem 0; font-size: 0.95rem; display: block; overflow-x: auto; }
    .entry-content th, .entry-content td { border: 1px solid #cbd5e1; padding: 0.7rem 0.9rem; text-align: left; }
    .entry-content th { background: #0f172a; color: #f8fafc; font-weight: 600; }
    .entry-content tr:nth-child(even) td { background: #f8fafc; }
    .entry-content pre { background: #0f172a; color: #e2e8f0; padding: 1rem 1.2rem; border-radius: 8px; overflow-x: auto; font-size: 0.9rem; line-height: 1.55; }
    .entry-content code { background: #f1f5f9; color: #0f172a; padding: 0.15rem 0.35rem; border-radius: 4px; font-size: 0.9em; }
    .entry-content pre code { background: transparent; color: inherit; padding: 0; }
    .rla-callout { background: #ecfdf5; border-left: 4px solid #10b981; padding: 1rem 1.25rem; border-radius: 6px; margin: 1.4rem 0; }
    .rla-warn { background: #fffbeb; border-left: 4px solid #f59e0b; padding: 1rem 1.25rem; border-radius: 6px; margin: 1.4rem 0; }
    .rla-toc { background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1rem 1.3rem; margin: 1.4rem 0; }
    .rla-toc strong { display: block; margin-bottom: 0.45rem; color: #0f172a; }
    .rla-toc ul { margin: 0; padding-left: 1.2rem; }
    .rla-toc li { margin-bottom: 0.25rem; }
    .rla-related { background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0f766e; border-radius: 8px; padding: 1.1rem 1.3rem; margin-top: 2rem; }
    .rla-related h2 { margin-top: 0; font-size: 1.15rem; }
    .rla-hero { background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); color: #f8fafc; padding: 2rem 2.2rem; border-radius: 12px; margin-bottom: 2rem; }
    .rla-hero h1 { color: #f8fafc; margin-top: 0; margin-bottom: 0.75rem; font-size: 2rem; line-height: 1.25; }
    .rla-hero p { color: #cbd5e1; font-size: 1.05rem; margin-bottom: 1.25rem; }
    .rla-btn { display: inline-block; background: #10b981; color: #0f172a !important; font-weight: 700; padding: 0.7rem 1.3rem; border-radius: 8px; text-decoration: none !important; margin-right: 0.75rem; margin-bottom: 0.5rem; }
    .rla-btn-sec { display: inline-block; background: #334155; color: #f8fafc !important; font-weight: 600; padding: 0.7rem 1.3rem; border-radius: 8px; text-decoration: none !important; margin-bottom: 0.5rem; }
    .rla-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 1rem; margin: 1.5rem 0; }
    .rla-card { border: 1px solid #cbd5e1; border-radius: 10px; padding: 1.15rem; background: #ffffff; }
    .rla-card h3 { margin-top: 0; margin-bottom: 0.5rem; font-size: 1.1rem; }
    .entry-content figure { margin: 1.5rem 0; }
    .entry-content img { max-width: 100%; height: auto; border-radius: 8px; }
    </style>
    <?php
}, 99 );

// 3. Dynamically emit FAQPage JSON-LD from visible "Frequently Asked Questions" H3/P pairs on any singular post/page
add_action( 'wp_head', function() {
    if ( ! is_singular() ) {
        return;
    }
    global $post;
    if ( ! $post || stripos( $post->post_content, 'Frequently Asked Questions' ) === false ) {
        return;
    }
    $parts = preg_split( '/<h2[^>]*>\s*Frequently Asked Questions\s*<\/h2>/i', $post->post_content, 2 );
    if ( count( $parts ) < 2 ) {
        return;
    }
    $faq_html = preg_split( '/<h2\b|<div class="rla-related"/i', $parts[1], 2 )[0];
    if ( preg_match_all( '/<h3[^>]*>(.*?)<\/h3>\s*<p[^>]*>(.*?)<\/p>/is', $faq_html, $matches, PREG_SET_ORDER ) ) {
        $entities = array();
        foreach ( $matches as $m ) {
            $q = trim( wp_strip_all_tags( $m[1] ) );
            $a = trim( wp_strip_all_tags( $m[2] ) );
            if ( $q && $a ) {
                $entities[] = array(
                    '@type'          => 'Question',
                    'name'           => $q,
                    'acceptedAnswer' => array(
                        '@type' => 'Answer',
                        'text'  => $a,
                    ),
                );
            }
        }
        if ( ! empty( $entities ) ) {
            $schema = array(
                '@context'   => 'https://schema.org',
                '@type'      => 'FAQPage',
                'mainEntity' => $entities,
            );
            echo '<script type="application/ld+json">' . wp_json_encode( $schema, JSON_UNESCAPED_SLASHES ) . '</script>' . "\n";
        }
    }
}, 25 );

// 4. Do not lazy-load primary featured images
add_filter( 'wp_get_attachment_image_attributes', function( $attr, $attachment ) {
    if ( is_singular() && get_post_thumbnail_id() === $attachment->ID ) {
        $attr['loading'] = 'eager';
        $attr['fetchpriority'] = 'high';
    }
    return $attr;
}, 10, 2 );

// 5. Category archive clean titles & meta descriptions
add_filter( 'wpseo_metadesc', function( $desc ) {
    if ( is_category() && empty( trim( $desc ) ) ) {
        $term_desc = wp_strip_all_tags( category_description() );
        if ( ! empty( $term_desc ) ) {
            return $term_desc;
        }
    }
    return $desc;
}, 20 );

add_filter( 'wpseo_title', function( $title ) {
    if ( is_category() ) {
        $term = get_queried_object();
        if ( $term && ! empty( $term->name ) ) {
            return $term->name . ' — Local AI Guides | RunLocalAI';
        }
    }
    return $title;
}, 20 );

// 6. Prevent duplicate featured images on singular pages/posts
add_action( 'wp', function() {
    if ( is_singular() ) {
        remove_action( 'generate_after_header', 'generate_featured_page_header', 10 );
        remove_action( 'generate_before_content', 'generate_featured_page_header_inside_single', 10 );
    }
} );

// 7. Full-width static Homepage without sidebar clutter
add_filter( 'generate_sidebar_layout', function( $layout ) {
    if ( is_front_page() ) {
        return 'no-sidebar';
    }
    return $layout;
} );

// 8. Replace default "Built with GeneratePress" footer with clean RunLocalAI copyright & trust links
add_filter( 'generate_copyright', function() {
    return '&copy; ' . gmdate( 'Y' ) . ' RunLocalAI &middot; <a href="/about/">About</a> &middot; <a href="/privacy-policy/">Privacy Policy</a> &middot; <a href="/terms-of-use/">Terms of Use</a> &middot; <a href="/contact/">Contact</a>';
} );

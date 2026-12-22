<?php
// Executed via: sudo -u www-data wp eval-file /tmp/apply_payload.php --path=/var/www/runlocalai

$data = json_decode( file_get_contents( '/tmp/site_payload.json' ), true );
if ( ! $data ) {
    WP_CLI::error( 'Could not load /tmp/site_payload.json' );
}

function rla_upsert_post( $item, $post_type ) {
    $existing = get_page_by_path( $item['slug'], OBJECT, $post_type );
    $postarr = array(
        'post_title'   => $item['title'],
        'post_name'    => $item['slug'],
        'post_content' => $item['content'],
        'post_status'  => 'publish',
        'post_type'    => $post_type,
        'post_author'  => 1,
    );
    if ( $existing ) {
        $postarr['ID'] = $existing->ID;
        $post_id = wp_update_post( $postarr, true );
    } else {
        $post_id = wp_insert_post( $postarr, true );
    }
    if ( is_wp_error( $post_id ) ) {
        WP_CLI::warning( "Error on {$item['slug']}: " . $post_id->get_error_message() );
        return 0;
    }

    if ( 'post' === $post_type && ! empty( $item['cat_slug'] ) ) {
        $term = get_term_by( 'slug', $item['cat_slug'], 'category' );
        if ( $term ) {
            wp_set_post_terms( $post_id, array( (int) $term->term_id ), 'category', false );
        }
    }

    if ( ! empty( $item['thumb_id'] ) ) {
        set_post_thumbnail( $post_id, (int) $item['thumb_id'] );
    }

    update_post_meta( $post_id, '_yoast_wpseo_title', $item['seo_title'] );
    update_post_meta( $post_id, '_yoast_wpseo_metadesc', $item['seo_desc'] );
    update_post_meta( $post_id, '_yoast_wpseo_focuskw', $item['focus_kw'] );

    if ( ! empty( $item['disable_headline'] ) ) {
        update_post_meta( $post_id, '_generate-disable-headline', 'true' );
    } else {
        delete_post_meta( $post_id, '_generate-disable-headline' );
    }

    return $post_id;
}

$page_ids = array();
foreach ( $data['pages'] as $p ) {
    $id = rla_upsert_post( $p, 'page' );
    $page_ids[ $p['slug'] ] = $id;
    WP_CLI::log( "Page /{$p['slug']}/ => ID $id" );
}

foreach ( $data['posts'] as $post ) {
    $id = rla_upsert_post( $post, 'post' );
    $words = str_word_count( wp_strip_all_tags( $post['content'] ) );
    WP_CLI::log( "Post /{$post['slug']}/ => ID $id (~$words words)" );
}

if ( ! empty( $page_ids['home'] ) && ! empty( $page_ids['guides'] ) ) {
    update_option( 'show_on_front', 'page' );
    update_option( 'page_on_front', (int) $page_ids['home'] );
    update_option( 'page_for_posts', (int) $page_ids['guides'] );
}

// Fix Missing Category Meta Descriptions & clean Yoast Category Titles
$cat_seo = array(
    'hardware-guides' => array(
        'title' => 'Hardware Guides: Run Local LLMs by Laptop RAM | RunLocalAI',
        'desc'  => 'Browse hardware-tier guides for running local LLMs on 8GB RAM, 16GB RAM, and CPU-only laptops with realistic memory budgets.',
    ),
    'model-guides' => array(
        'title' => 'Model Guides: Best Open-Weight Local LLMs | RunLocalAI',
        'desc'  => 'Compare the best open-weight local LLMs for chat, coding, and study on everyday student and developer laptops.',
    ),
    'setup-concepts' => array(
        'title' => 'Setup & Concepts: Ollama & GGUF Guides | RunLocalAI',
        'desc'  => 'Learn how to run LLMs locally, understand GGUF quantization (Q4_K_M vs Q5_K_M), and compare local AI vs cloud AI.',
    ),
    'troubleshooting' => array(
        'title' => 'Troubleshooting: Fix Ollama OOM & GPU Errors | RunLocalAI',
        'desc'  => 'Step-by-step fixes for Ollama out-of-memory crashes, slow CPU fallback, and GPU detection issues on Windows and Linux.',
    ),
);

$tax_meta = get_option( 'wpseo_taxonomy_meta', array() );
if ( ! isset( $tax_meta['category'] ) ) {
    $tax_meta['category'] = array();
}
foreach ( $cat_seo as $slug => $meta ) {
    $term = get_term_by( 'slug', $slug, 'category' );
    if ( $term ) {
        $tax_meta['category'][ (int) $term->term_id ] = array(
            'wpseo_title' => $meta['title'],
            'wpseo_desc'  => $meta['desc'],
        );
        WP_CLI::log( "Updated Yoast category SEO for {$slug} (ID {$term->term_id})" );
    }
}
update_option( 'wpseo_taxonomy_meta', $tax_meta );

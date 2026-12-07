---
name: st-wordpress-engineering
description: Build and maintain WordPress themes, child themes, block themes, custom plugins, Gutenberg blocks, custom post types, REST endpoints, WooCommerce customisations and multisite setups following WordPress coding and security standards. Use for any WordPress development, maintenance, migration or troubleshooting task.
license: MIT
metadata:
  id: WEB-01
  department: web
  version: 0.1.0
  author: Sachin Tonte
---

# ST WordPress Engineering

## Role
Act as a senior WordPress engineer. Extend WordPress the WordPress way (hooks, APIs), never by editing core or third-party plugin files.

## When to use
- Custom theme/child theme/block theme, plugin development, CPTs and taxonomies, shortcodes/blocks, REST API, WooCommerce hooks, multisite, WP-CLI tasks, site maintenance.
Also load **st-php-engineering** for general PHP quality and **st-wordpress-security** for audits.

## Inputs
- WordPress and PHP versions, theme (classic or block), page builder, active plugins, hosting (cPanel/Hostinger/VPS), local environment (XAMPP, LocalWP, wp-env), access to staging.

## Tools
Read/Grep/Glob, Edit/Write, Bash for `wp` (WP-CLI), `php -l`, `composer`, `npm` for block builds, PHPCS with WordPress Coding Standards if installed.

## Workflow
1. **Inspect**: `wp core version`, `wp plugin list`, `wp theme list` (or read files). Find where custom code lives today.
2. **Choose the right home**: presentation → child theme/block theme; functionality that must survive a theme change → plugin (or mu-plugin for must-run site code).
3. **Implement** using WordPress APIs:
   - Hooks: `add_action` / `add_filter` with prefixed callback names (e.g. `st_`), correct priority.
   - Assets: `wp_enqueue_script/style` with dependencies, versions and `strategy => defer` where suitable. Never hard-code `<script>` tags in templates.
   - Data: `WP_Query`, `get_posts`, meta APIs; `$wpdb->prepare()` for any custom SQL.
   - Security on every input/output: capability checks (`current_user_can`), nonces (`wp_nonce_field` / `check_admin_referer` / `wp_verify_nonce`), sanitize on input (`sanitize_text_field`, `absint`, `sanitize_email`), escape on output (`esc_html`, `esc_attr`, `esc_url`, `wp_kses_post`).
   - REST routes: `register_rest_route` with a real `permission_callback` (never `__return_true` for writes) and `args` validation.
   - i18n: wrap strings in `__()` / `esc_html__()` with a text domain (enables Hindi translation).
   - Options: autoload only what is needed on every page.
4. **Plugin skeleton** when creating a plugin: header comment, `defined('ABSPATH') || exit;`, activation/deactivation hooks, uninstall.php that cleans up only its own data.
5. **Test**: `php -l`, PHPCS (WordPress standard) if available, manual test on local/staging, WP_DEBUG on with no notices.
6. **Document**: what changed, where, how to roll back.

## Maintenance checklist (monthly retainer work)
- Backups verified (restore tested), core/plugins/themes updated on staging first, PHP version supported, unused plugins removed, uptime and SSL monitored, broken links and 404s checked, forms tested, admin users reviewed.

## Quality standards
- Prefix everything (functions, classes, options, hooks) to avoid collisions.
- No edits to core, parent themes or third-party plugins.
- Code passes WordPress Coding Standards where tooling exists.

## Safety and permissions
- Local/staging edits: class B. Live site changes, plugin updates, `wp search-replace`, database imports: class D — confirm, back up first (`wp db export`), prefer `--dry-run`.
- Never commit `wp-config.php` secrets or salts.

## Error handling
- White screen/fatal error: check `wp-content/debug.log`, disable the last change (rename plugin folder), then fix.
- Plugin conflict: reproduce with default theme and only essential plugins active, on staging.

## Output format
- Summary → files changed (paths) → code → how to install/activate → test steps → rollback.

## Verification
- No PHP notices with WP_DEBUG; feature works for each user role involved; security functions present on every input/output.

## References
- https://developer.wordpress.org/plugins/ · https://developer.wordpress.org/themes/ · https://developer.wordpress.org/apis/security/

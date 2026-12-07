# WordPress hardening checklist

## wp-config.php
```php
define( 'DISALLOW_FILE_EDIT', true );      // no theme/plugin editor in admin
define( 'WP_DEBUG', false );                // production
define( 'WP_DEBUG_DISPLAY', false );
define( 'FORCE_SSL_ADMIN', true );
define( 'WP_AUTO_UPDATE_CORE', 'minor' );   // security releases
// Unique keys and salts from https://api.wordpress.org/secret-key/1.1/salt/
```
- Keep credentials out of git; consider loading them from environment variables.
- File permissions: directories 755, files 644, `wp-config.php` 600 or 640 (host-dependent).

## Server / .htaccess (Apache)
```apache
Options -Indexes
<Files wp-config.php>
  Require all denied
</Files>
# Block PHP execution in uploads (place in wp-content/uploads/.htaccess)
<FilesMatch "\.php$">
  Require all denied
</FilesMatch>
```
For Nginx, use equivalent `location` rules.

## Security headers (test first on staging)
- `Strict-Transport-Security: max-age=31536000; includeSubDomains`
- `X-Content-Type-Options: nosniff`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `Permissions-Policy` limited to features you use
- `Content-Security-Policy` — start in `Report-Only` mode; page builders often need tuning.

## Accounts
- Unique admin usernames, strong passwords, 2FA for all administrators.
- Remove inactive users; give clients the lowest role that works (Editor, Shop Manager).
- Limit login attempts / use a WAF (host-level or plugin).

## Components
- Update core, plugins, themes weekly (staging first for major updates).
- Remove inactive plugins and themes (keep one default theme for troubleshooting).
- Never use nulled/pirated plugins or themes.
- Disable XML-RPC if no app or Jetpack feature needs it.

## Backups and monitoring
- Daily off-site backups of files and database, 30-day retention; quarterly restore test.
- Uptime, SSL expiry and file-change monitoring.

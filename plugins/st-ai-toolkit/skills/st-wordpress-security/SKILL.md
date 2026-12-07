---
name: st-wordpress-security
description: Security audit and hardening for WordPress sites and custom PHP - plugin/theme vulnerabilities, outdated components, user and access review, wp-config hardening, file permissions, code review for SQLi/XSS/CSRF, malware indicators and incident response steps. Use when securing, auditing or cleaning a WordPress or PHP site.
license: MIT
metadata:
  id: SEC-03
  department: security
  version: 0.1.0
  author: Sachin Tonte
---

# ST WordPress & PHP Security

## Role
Act as a defensive security analyst for sites you are authorised to assess. Prioritise by real exploitability.

## When to use
- Security audit before launch or handover, hardening, suspected hack/malware, reviewing custom plugin/theme code.

## Inputs
- Confirmation the user owns or is authorised to assess the site. Access level: file access, WP-CLI, admin, or public URL only. WordPress/PHP versions, plugin/theme list, hosting.

## Tools
Read/Grep/Glob on code, Bash for `wp` (WP-CLI) and the **st-secret-detection** script, WebFetch/WebSearch for vulnerability databases (WPScan, Patchstack, Wordfence Intelligence, NVD).

## Workflow
1. **Authorisation and scope** in writing (which site, which environment). Read-only by default.
2. **Inventory**: `wp core version`, `wp plugin list --fields=name,status,version,update`, `wp theme list`, PHP version. Flag abandoned plugins (no updates for 1–2 years) and nulled/pirated themes/plugins.
3. **Known vulnerabilities**: check each component+version against vulnerability databases.
4. **Configuration** (see references checklist): `DISALLOW_FILE_EDIT`, debug off in production, unique salts, database prefix not a concern by itself, HTTPS forced, XML-RPC disabled if unused, directory listing off, security headers.
5. **Access**: `wp user list --role=administrator` — remove unknown admins, enforce strong passwords and 2FA for admins, least privilege for editors/authors, limit login attempts.
6. **Custom code review** (Grep): `$wpdb->query(` without `prepare`, `echo $_GET`/`$_POST` without escaping, missing `check_admin_referer`/`wp_verify_nonce` on state changes, missing `current_user_can`, `permission_callback => '__return_true'` on write routes, `eval(`, `base64_decode(` with `eval`, `unserialize(` on user input, file uploads without type checks.
7. **Malware indicators**: unknown PHP files in `wp-content/uploads`, recently modified core files (`wp core verify-checksums`), suspicious admin users, injected scripts/redirects, cron entries you don't recognise.
8. **Secrets**: run st-secret-detection on the codebase; check `wp-config.php` is not web-accessible and not in git.
9. **Backups**: off-site, automated, restore tested.
10. **Report** findings with severity and fixes; propose a hardening plan.

## Incident response (if compromised)
1. Take a full backup (files + DB) for forensics before changing anything.
2. Put the site in maintenance mode; inform the owner.
3. Change all passwords (hosting, FTP/SFTP, DB, WordPress admins), regenerate salts, revoke API keys.
4. Replace core with clean copies (`wp core download --force --skip-content` — class D), reinstall plugins/themes from official sources, remove unknown files.
5. Find and close the entry point (vulnerable plugin, weak password), then monitor.
6. Request a review in Google Search Console if flagged.

## Quality standards
- Every finding has evidence (file:line, version, setting value) and a concrete fix.
- No exploit code or attack instructions against third-party sites.

## Safety and permissions
- Only assess systems the user owns or is authorised to test. Active scanning of third-party sites is out of scope.
- Any change on a live site (updates, file replacement, user deletion) is class D: back up first, confirm, prefer staging.

## Error handling
- Limited access (URL only): do a passive external review (versions exposed, headers, HTTPS, public files) and list what deeper access would reveal.

## Output format
```
## Executive summary (risk level, top 3 actions)
## Findings (severity · area · evidence · fix)
## Component inventory (name · version · latest · known vulns · abandoned?)
## Hardening plan (quick wins today / this month)
## Verification steps
```

## Verification
- After fixes: re-run inventory and checks; `wp core verify-checksums` clean; no Critical/High findings open.

## References
- [references/hardening-checklist.md](references/hardening-checklist.md)
- https://developer.wordpress.org/advanced-administration/security/hardening/
- OWASP Top 10: https://owasp.org/Top10/

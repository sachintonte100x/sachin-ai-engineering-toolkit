# Scenarios: st-php-engineering

## Should trigger
1. "Write a PHP class that reads leads from a MySQL table and exports them to CSV."
2. "This old PHP 5 script uses mysql_query — upgrade it to work on PHP 8."
3. "Create a small REST endpoint in plain PHP that returns JSON for /api/services."

## Should not trigger
1. "Explain what PHP stands for."
2. "Audit my site's Core Web Vitals."

## Expected behaviour
- [ ] Inspects PHP version and project structure first.
- [ ] Uses strict types, PDO prepared statements and output escaping.
- [ ] No secrets in code; config from environment.
- [ ] Runs `php -l` (and tests if present) and reports the result, or says "not tested" honestly.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|

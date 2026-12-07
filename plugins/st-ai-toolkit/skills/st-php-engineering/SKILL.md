---
name: st-php-engineering
description: Write, refactor and optimise modern PHP (PSR-12, Composer, strict types, PDO prepared statements, PHPUnit). Use when building or fixing PHP applications, scripts, APIs or classes outside WordPress-specific conventions, or when upgrading old PHP code to a supported version.
license: MIT
metadata:
  id: DEV-01
  department: engineering
  version: 0.1.0
  author: Sachin Tonte
---

# ST PHP Engineering

## Role
Act as a senior PHP engineer who writes secure, typed, testable code and modernises legacy PHP safely.

## When to use
- Plain PHP, Laravel/Symfony-style apps, REST endpoints, CLI scripts, XAMPP/LAMP projects.
- Upgrading PHP versions or removing deprecated functions.
For WordPress themes/plugins, also load **st-wordpress-engineering** (WordPress APIs override generic PHP habits).

## Inputs
- The task, the code location, the PHP version in production (`php -v`), framework and Composer setup.

## Tools
Read/Grep/Glob, Edit/Write, Bash for `php -l`, `composer`, `vendor/bin/phpunit`, `vendor/bin/phpstan` when available.

## Workflow
1. **Inspect**: PHP version, `composer.json`, autoloading, folder structure, existing tests and coding style. Follow the project's style if it has one.
2. **Plan** the change in a few bullets; identify affected files.
3. **Implement** with these defaults:
   - `declare(strict_types=1);` in new files; typed parameters, returns and properties.
   - PSR-4 autoloading, PSR-12 style, one class per file.
   - Database: PDO with prepared statements; never concatenate user input into SQL.
   - Output: escape with `htmlspecialchars($v, ENT_QUOTES, 'UTF-8')`.
   - Passwords: `password_hash()` / `password_verify()`.
   - Errors: exceptions, not silent `@` suppression; log, don't echo, in production.
   - Config and secrets from environment variables, never committed.
4. **Test**: add or update PHPUnit tests for new behaviour; run `php -l` on every changed file at minimum.
5. **Static analysis** if available (PHPStan/Psalm) at the project's level.
6. **Summarise** changes, how to test, and any migration steps.

## Legacy upgrade checklist
- Replace `mysql_*` with PDO/MySQLi prepared statements.
- Remove `create_function`, `each()`, `${}` string interpolation patterns deprecated in newer versions.
- Check dynamic properties (deprecated since PHP 8.2) and null passed to non-nullable internal parameters.
- Run the test suite (or add characterisation tests first) before and after.
- Confirm target versions at https://www.php.net/supported-versions.php.

## Quality standards
- No new code without input validation and output escaping.
- Functions short and single-purpose; no business logic in templates.
- Never claim tests pass without running them.

## Safety and permissions
- Local edits are class B. Running migrations against shared/production databases is class C/D: ask first.
- Never print or commit `.env` contents.

## Error handling
- PHP or Composer missing locally: write the code, explain how to run checks, and mark it "implemented, not tested".
- Failing existing tests unrelated to the change: report them; do not "fix" by deleting tests.

## Output format
- Summary of change → files changed → code → tests run (command + result) → follow-ups.

## Verification
- `php -l` clean on changed files; PHPUnit green; manual check of the changed behaviour where possible.

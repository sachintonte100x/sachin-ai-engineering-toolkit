# Integrations and MCP servers

Skills work without any integration, but become far more useful with real data. This page lists options found as of **December 2026**. MCP servers change quickly: **read each project's current README and security notes before installing**, and prefer read-only access.

Principles:
1. Prefer official servers maintained by the vendor.
2. Connect **read-only** first; add write access only for a specific task, then remove it.
3. Keep credentials in environment variables or your OS keychain — never in this repo or in project files you commit.
4. Never assume an integration exists just because an API exists; when none is suitable, use the API with a small script, or export data to CSV.

| Service | Option | Official? | Access | Auth | Notes |
|---|---|---|---|---|---|
| GitHub | github/github-mcp-server (local or remote) | Yes (GitHub) | Read/write by token scopes | PAT or OAuth | Use fine-grained tokens limited to chosen repos |
| Google Analytics 4 | googleanalytics/google-analytics-mcp (`analytics-mcp` on PyPI) | Yes (Google) | Read-only | Google Application Default Credentials | Python 3.10+ with pipx/uv. Google also documents a remote Data API MCP endpoint |
| Google Search Console | Community servers only (several on PyPI/npm) | No | Mostly read-only | Service account or OAuth | Review code before use; or export Performance/Pages reports to CSV for `st-technical-seo-audit` |
| Google Tag Manager | No official MCP server found | — | — | — | Use GTM API with a script, or export the container JSON and let `st-ga4-gtm-engineering` review it |
| WordPress | WordPress/mcp-adapter (plugin on WordPress.org) | Yes (WordPress AI team) | Exposes registered "abilities" | WP-CLI (`wp mcp-adapter serve`) or application passwords | Replaces Automattic's archived wordpress-mcp. Test on staging; give a dedicated low-privilege user |
| Browser testing | microsoft/playwright-mcp | Yes (Microsoft) | Controls a browser | None | Use with staging sites; `st-qa-automation` also writes normal Playwright tests |
| Google Drive | Claude's built-in Google Drive connector (claude.ai) | Yes (Anthropic) | Read | OAuth | For Claude Code, export files or use Google's APIs |
| MySQL / PostgreSQL | Community servers or vendor tools | Varies | Configure a **read-only DB user** | DB credentials | Never point at production with a write-capable user |
| n8n | Built-in MCP Server Trigger and MCP Client nodes | Yes (n8n) | What your workflow exposes | n8n auth | Good way to expose safe, narrow actions |
| Jira / Confluence | Atlassian remote MCP server | Yes (Atlassian) | Read/write by permissions | OAuth | |
| Salesforce, Eloqua | Check vendor documentation for current MCP/agent offerings | Varies | — | — | Until verified, use exported reports |

## Adding an MCP server to Claude Code
```bash
# Example: official Google Analytics server (read-only), user scope
claude mcp add google-analytics --scope user -- pipx run analytics-mcp
# Credentials come from your environment, e.g.:
#   GOOGLE_APPLICATION_CREDENTIALS=C:\keys\ga-readonly.json   (keep outside any repo)
#   GOOGLE_PROJECT_ID=<your-project>
claude mcp list
```
Check the server's README for the exact command and variables; they change between versions.

## Integration test checklist (record in tests/skill-tests or an issue)
- [ ] Server starts and `claude mcp list` shows it connected.
- [ ] A harmless read works (list properties, list repos).
- [ ] A write attempt is refused when the token is read-only.
- [ ] Credentials are not printed in logs or transcripts.
- [ ] Cost implications noted (some APIs and hosted servers are paid or quota-limited).

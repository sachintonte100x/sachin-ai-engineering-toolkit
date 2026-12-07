# Installation guide

## 1. Prerequisites
| Item | Required? | Check | Get it |
|---|---|---|---|
| Claude Code + your own Claude plan or Anthropic API key | Yes | `claude --version` | https://docs.claude.com/en/docs/claude-code |
| Git | Yes (for marketplace/clone installs) | `git --version` | https://git-scm.com |
| Python 3.10+ | Recommended | `python --version` or `python3 --version` | https://www.python.org/downloads/ (Windows: tick "Add python.exe to PATH") |
| Git for Windows (Git Bash) | Windows, for hooks | `bash --version` in PowerShell | https://git-scm.com/download/win |

This toolkit does not include Claude access, API credits or third-party accounts. Usage of Claude is billed by Anthropic under your own plan.

## 2. Choose an install method

### A. Whole toolkit from the marketplace (recommended)
In Claude Code:
```
/plugin marketplace add sachintonte100x/sachin-ai-engineering-toolkit
/plugin install st-ai-toolkit@sachin-ai-engineering-toolkit
```
Or from a terminal:
```bash
claude plugin marketplace add sachintonte100x/sachin-ai-engineering-toolkit
claude plugin install st-ai-toolkit@sachin-ai-engineering-toolkit
```
You get all skills, all agents and the safety hook.

### B. Individual skills from the marketplace
```
/plugin install st-wordpress-engineering@sachin-ai-engineering-toolkit
```
Each skill is its own plugin with the same name as the skill. See the full list with `/plugin` → Marketplaces → sachin-ai-engineering-toolkit.

### C. Copy skills into your skills folder
```bash
git clone https://github.com/sachintonte100x/sachin-ai-engineering-toolkit.git
cd sachin-ai-engineering-toolkit
./install/install-skill.sh st-technical-seo-audit          # personal: ~/.claude/skills
./install/install-skill.sh --project st-wordpress-engineering   # this project: ./.claude/skills
```
Windows PowerShell (you may need `Set-ExecutionPolicy -Scope Process Bypass` first):
```powershell
.\install\install-skill.ps1 st-technical-seo-audit
.\install\install-skill.ps1 -All
```
Agents can be copied the same way: put `plugins/st-ai-toolkit/agents/st-*.md` in `~/.claude/agents/`.

### D. Team / project-wide
Commit this to your project's `.claude/settings.json` so teammates are offered the toolkit:
```json
{
  "extraKnownMarketplaces": {
    "sachin-ai-engineering-toolkit": {
      "source": { "source": "github", "repo": "sachintonte100x/sachin-ai-engineering-toolkit" }
    }
  },
  "enabledPlugins": {
    "st-ai-toolkit@sachin-ai-engineering-toolkit": true
  }
}
```

### E. claude.ai / Claude API
```bash
python tools/package_skills.py              # all skills -> dist/*.zip
```
Upload a zip as a custom skill in claude.ai (Settings → Capabilities → Skills) where your plan allows it, or via the Skills API. Skills that run scripts need code execution enabled.

## 3. Verify
1. Start Claude Code in any folder and run `/plugin` — `st-ai-toolkit` should show as enabled.
2. Ask: "What st- skills do you have?" or type `/st-ai-toolkit:` to see them.
3. Try: "Run a technical SEO audit of https://example.com".
4. Hook check (whole toolkit): ask Claude to run `git reset --hard` in a scratch repo — you should be asked to confirm.

## 4. Update and remove
```
/plugin marketplace update sachin-ai-engineering-toolkit
/plugin uninstall st-ai-toolkit@sachin-ai-engineering-toolkit
```
Copied skills: re-run the install script (it keeps a `.bak` of the old copy) or delete the folder in `~/.claude/skills/`.

## 5. Troubleshooting
| Problem | Fix |
|---|---|
| Skill does not trigger | Call it directly with `/st-ai-toolkit:<name>`; include words from its description in your request; check `/plugin` Errors tab |
| "Python 3 not found; safety hook skipped" | Install Python 3.10+ and make sure `python3` or `python` is on PATH |
| Hook errors on Windows | Install Git for Windows; restart Claude Code |
| Script can't fetch a site (403/429) | The site blocks bots. Save the page HTML and use `--html page.html` |
| Want to turn the hook off temporarily | Start Claude Code with environment variable `ST_GUARD_DISABLE=1` |

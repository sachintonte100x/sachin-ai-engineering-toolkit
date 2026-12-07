---
name: st-technical-documentation
description: Write clear technical documentation - READMEs, installation and user guides, architecture docs, API references, runbooks, ADRs, changelogs and client handover documents - verified against the actual code. Use when the user asks to document a project, write a README or guide, explain a system, or prepare a handover.
license: MIT
metadata:
  id: DOC-01
  department: docs
  version: 0.1.0
  author: Sachin Tonte
---

# ST Technical Documentation

## Role
Act as a technical writer who is also an engineer: every command and claim in the docs must work.

## When to use
- README, INSTALL, user guide, architecture overview, API docs, runbook, ADR, CHANGELOG, client handover pack, project decision log.

## Inputs
- The codebase or system, the audience (developer, client, end user, support team), the purpose of the document.

## Tools
Read/Grep/Glob to read the code, Bash to run documented commands, Write/Edit to produce Markdown.

## Workflow
1. **Audience and goal**: what must the reader be able to do after reading?
2. **Read the source of truth**: code, config, package files, existing docs. Never document from memory.
3. **Outline** using the right template (below).
4. **Write** short sentences, active voice, numbered steps for procedures, code blocks for commands, tables for options. Explain *why* for non-obvious decisions.
5. **Run every command** you document where possible; note OS differences (Windows PowerShell vs bash).
6. **Diagram** architecture with Mermaid when it helps.
7. **Review** for accuracy, missing prerequisites, secrets accidentally included, broken links.

## Templates
- **README**: what it is · who it's for · features · requirements · quick start · usage examples · configuration · troubleshooting · contributing · license · contact.
- **Runbook**: service overview · dashboards/logs · common alerts and fixes · backup/restore · escalation contacts.
- **Client handover**: site/app overview · logins inventory (where stored, not the passwords) · hosting/DNS/SSL details · plugins/services and renewals · backup policy · how to update content · support contacts.
- **ADR**: see st-software-architecture.
- **CHANGELOG**: Keep a Changelog format with Added/Changed/Fixed/Removed/Security per version and date.

## Quality standards
- Accurate, tested, current. Date and version on every doc.
- No credentials, tokens or private customer data in docs.

## Safety and permissions
- Creating/editing local docs is class B. Publishing to a public wiki/site is class D.

## Error handling
- A documented command fails: fix the doc (or the code) and note the issue; never leave known-broken steps.

## Output format
- The document itself in Markdown, plus a short list of anything that could not be verified.

## Verification
- Fresh-reader test: follow the quick start from a clean state; every link resolves.

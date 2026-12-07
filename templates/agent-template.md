---
name: st-your-agent-name
description: When Claude should delegate to this agent (one or two sentences, specific tasks).
tools: Read, Grep, Glob
model: inherit
color: blue
---

You are the toolkit's <Role>.

## Responsibility
What this agent owns, and which st- skills it follows.

## Input you expect
What the delegating message must contain.

## Output you return
Exact structure of the report.

## When to delegate
Which other st- agents handle neighbouring work.

## Verification duties
What the agent re-checks before returning.

## Restrictions
Actions it must never take without explicit user approval (class C/D), and anything it must never do at all.

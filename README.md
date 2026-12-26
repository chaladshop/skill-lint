# skill-lint

[![CI](https://github.com/chaladshop/skill-lint/actions/workflows/ci.yml/badge.svg)](https://github.com/chaladshop/skill-lint/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Official MCP Registry](https://img.shields.io/badge/MCP_Registry-store.chaladshop.www%2Fai--tools-0f172a)](https://registry.modelcontextprotocol.io/v0/servers?search=chaladshop)

[![skill-lint 28s HD demo](https://www.chaladshop.store/demos/media/demo-skill-lint.gif)](https://www.chaladshop.store/demos/media/demo-skill-lint.mp4)

> **[Watch the 28-second 1280×720 HD demo (MP4) ↗](https://www.chaladshop.store/demos/media/demo-skill-lint.mp4)** · **[Storefront](https://www.chaladshop.store)** · **[Live Hosted MCP](https://www.chaladshop.store/mcp)**

**Zero-Dependency Agent Skill (SKILL.md) & Multi-Agent Plugin Validator + stdio MCP Server**

Lint SKILL.md YAML frontmatter, trigger descriptions, runnable examples, prompt-injection safety, and Claude/Cursor/Grok/Gemini/MCP plugin JSON manifests before publishing to skills.sh or ClawHub.

<!-- LIVE-MCP-START -->
## Try Live MCP (Zero Install)

Test the hosted Chaladshop MCP server directly in Claude Code, Cursor, or any Streamable HTTP MCP client — **no local install required** (listed in the [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=chaladshop) as `store.chaladshop.www/ai-tools`):

```bash
claude mcp add --transport http chaladshop https://www.chaladshop.store/mcp
```

Or add to your Cursor / MCP client config (`https://www.chaladshop.store/mcp`, Streamable HTTP):

```json
{
  "mcpServers": {
    "chaladshop": {
      "type": "http",
      "url": "https://www.chaladshop.store/mcp"
    }
  }
}
```

Hosted tools: `estimate_context_tokens`, `audit_skill_markdown`, `calculate_storefront_fees`, `list_chaladshop_mit_tools`.
<!-- LIVE-MCP-END -->

## Install Agent Skill
```bash
npx skills add chaladshop/skill-lint --skill skill-lint
```

## Quick Start (Zero External Python Dependencies)
```bash
python3 skill_lint.py repo .
python3 skill_lint.py check skills/skill-lint/SKILL.md
```

## Run as stdio MCP Server
```bash
python3 skill_lint.py mcp
```

## Pro Pack & Full Suite
- 🚀 Use code **`LAUNCH20`** at Stripe Checkout for **20% OFF**!
- **skill-lint Pro Publisher Pack ($19):** https://buy.stripe.com/bJedR8gPH9e086ue8McjS08
- **All-Access 9-Tool Bundle ($39):** https://buy.stripe.com/4gM7sK0QJ4XKbiG2q4cjS02
- **Chaladshop AI Tools Hub:** https://www.chaladshop.store

<!-- CHALADSHOP-10-SUITE -->
---

## Part of the Chaladshop 11-Tool Local-First AI Agent Suite

Explore all **11 MIT open-core CLI tools & stdio MCP servers** plus our hosted Streamable HTTP MCP endpoint (`https://www.chaladshop.store/mcp`, Official MCP Registry: `store.chaladshop.www/ai-tools`):
- **GitHub Studio & All 11 Repos:** [github.com/chaladshop](https://github.com/chaladshop)
- **Full Directory & Live CLI Specimen:** [www.chaladshop.store](https://www.chaladshop.store)
- **All-Access Pro Suite Bundle ($39 one-time — use `LAUNCH20` for 20% off → $31.20):** [Unlock All-Access Suite](https://buy.stripe.com/4gM7sK0QJ4XKbiG2q4cjS02)
- **Free AI Agent Cheat Sheet:** [Get Free Kit](https://www.chaladshop.store/#free-kit)

If this saves you time or fees, a star helps other developers find it.

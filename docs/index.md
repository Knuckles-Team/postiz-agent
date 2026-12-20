# Postiz

Connects Postiz so you can schedule posts to social channels, upload media, check analytics, and review comments on published posts.

**Ask your agent**

- What posts are scheduled for the next two weeks?
- How did last week's posts perform on each channel?
- Upload this video and schedule it for Friday morning.

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="Postiz tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install postiz-agent
```

**What needs your approval.** Anything that changes data asks first, for example `postiz_create_post`, `postiz_update_post_settings`, `postiz_change_post_status`, `postiz_delete_post`.

## Overview

`postiz-agent` wraps the [Postiz](https://postiz.com/) Public API with typed,
deterministic MCP tools and a Pydantic-AI agent server. It provides:

- **`PostizApi`** — a `requests`-based REST facade over the Postiz Public API,
  aggregating the integrations, posts, uploads, video, notifications, and analytics
  surfaces into one client.
- **Action-routed MCP tools** across six domains (integrations, posts, uploads,
  video, notifications, analytics), each gated by an environment toggle.
  capability to other agents over the agent-to-agent protocol.

Every domain remains inactive when its tool toggle is disabled, so the deployed
surface is exactly what the operator configure.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-server-network: **[Deployment](deployment.md)** — run the MCP and agent servers, Docker Compose, Caddy + Technitium.
- :material-console: **[Usage](usage.md)** — the MCP tools, the `PostizApi` client, and the CLI.
- :material-database-cog: **[Backing Platform](platform.md)** — deploy a self-hosted Postiz instance with Docker.
- :material-sitemap: **[Overview](overview.md)** — the connector's role, architecture, and enterprise posture.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:PA-*` registry.

</div>

## Quick start

```bash
pip install postiz-agent
postiz-mcp                       # stdio MCP server (default transport)
```

Connect it to a Postiz instance:

```bash
export POSTIZ_URL=<configured-endpoint>
export POSTIZ_TOKEN=<runtime-secret>
postiz-mcp --transport streamable-http --host 0.0.0.0 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
full matrix (PyPI extras, Docker image, all transports, the agent server, reverse
proxy, and DNS).

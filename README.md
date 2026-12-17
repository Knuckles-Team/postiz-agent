# Postiz

[Pages](https://knuckles-team.github.io/postiz-agent/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=postiz-agent) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/postiz-agent)](https://pypi.org/project/postiz-agent/) [![License](https://img.shields.io/pypi/l/postiz-agent)](LICENSE) [![CI](https://github.com/Knuckles-Team/postiz-agent/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/postiz-agent/actions/workflows/connector.yml)

Plan, write, schedule and review social media posts across your connected channels in Postiz, and read how they perform.

## What you can ask

- Schedule this announcement on my LinkedIn and Bluesky channels for next Tuesday at 9am.
- Which posts are planned for the next two weeks, and which channels have a broken connection?
- How did last month's posts on my Instagram channel perform?

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Postiz tools")`. Arbora serves this connector as the fleet server `postiz-agent`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `postiz-agent`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install postiz-agent
POSTIZ_URL=https://postiz.example.com POSTIZ_TOKEN=your-api-key postiz-agent --transport stdio
```

## Example

Returns the social channels connected to your Postiz organisation; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "postiz-agent",
        "tool": "postiz_list_integrations",
        "arguments": {},
    },
)
```

## Tools by purpose

41 tools; 22 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Posts | List the content calendar, create drafts and scheduled posts, move them between draft and scheduled, edit their settings and delete them. | `postiz_change_post_status`, `postiz_create_post`, `postiz_delete_post`, `postiz_delete_post_by_group`, `postiz_update_post_settings`, `postiz_update_release_id` |
| Review and comments | Share a preview of a post and read or leave review comments on it. | `postiz_create_post_comment` |
| Channels | List connected channels, check their health and posting rules, get a link to connect a new one, run a channel's provider tools or delete one. | `postiz_delete_channel`, `postiz_trigger_integration_tool` |
| Analytics | Read audience and engagement figures for a channel or a single published post. | none |
| Media library | List the media library and add images or video from a file, from base64 content or from a public link. | `postiz_upload_file`, `postiz_upload_file_content`, `postiz_upload_from_url` |
| Video and clips | Generate videos and cut long videos into short vertical clips. | `postiz_generate_video`, `postiz_start_clipping`, `postiz_video_function` |
| Account and administration | Check the connection, see which organisation the key belongs to, read notifications and, with an admin key, users, activity and credits. | `postiz_reset_credits` |
| Knowledge graph | Load posts, channels and analytics into the knowledge graph. | `postiz_ingest_analytics`, `postiz_ingest_integrations`, `postiz_ingest_posts` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `POSTIZ_URL` | yes | Address of your Postiz server. |
| `POSTIZ_TOKEN` | yes | Your Postiz public API key. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).

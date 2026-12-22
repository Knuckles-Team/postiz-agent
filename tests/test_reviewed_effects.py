"""CONN-POSTIZ-AGENT-R013: the effect of every served tool, reviewed one by one."""

from __future__ import annotations

import asyncio

import pytest
from fastmcp.tools import Tool
from scion_sdk.connector import build_server

from postiz_agent.connector_contracts import EFFECTS

#: Each entry was read in the client method: a read sends only GET, ``write`` changes only the
#: graph, and every other tool changes Postiz, so it is destructive. Two tools run a function
#: that the caller names, so their effect is unknown and they are destructive too.
REVIEWED = {
    "postiz_change_post_status": "destructive",
    "postiz_check_connection": "read",
    "postiz_create_post": "destructive",
    "postiz_create_post_comment": "destructive",
    "postiz_delete_channel": "destructive",
    "postiz_delete_post": "destructive",
    "postiz_delete_post_by_group": "destructive",
    "postiz_find_slot": "read",
    "postiz_generate_video": "destructive",
    "postiz_get_account_overview": "read",
    "postiz_get_analytics": "read",
    "postiz_get_channel_health": "read",
    "postiz_get_clipping": "read",
    "postiz_get_integration_settings": "read",
    "postiz_get_integration_url": "read",
    "postiz_get_me": "read",
    "postiz_get_missing_content": "read",
    "postiz_get_org_activity": "read",
    "postiz_get_post_analytics": "read",
    "postiz_get_post_preview": "read",
    "postiz_get_post_timeline": "read",
    "postiz_ingest_analytics": "write",
    "postiz_ingest_integrations": "write",
    "postiz_ingest_posts": "write",
    "postiz_list_clippings": "read",
    "postiz_list_groups": "read",
    "postiz_list_integrations": "read",
    "postiz_list_media": "read",
    "postiz_list_notifications": "read",
    "postiz_list_post_comments": "read",
    "postiz_list_posts": "read",
    "postiz_list_users": "read",
    "postiz_reset_credits": "destructive",
    "postiz_start_clipping": "destructive",
    "postiz_trigger_integration_tool": "destructive",
    "postiz_update_post_settings": "destructive",
    "postiz_update_release_id": "destructive",
    "postiz_upload_file": "destructive",
    "postiz_upload_file_content": "destructive",
    "postiz_upload_from_url": "destructive",
    "postiz_video_function": "destructive",
}
HINTS = {"read": (True, False), "write": (False, False), "destructive": (False, True)}


def served() -> dict[str, Tool]:
    server = build_server("postiz_agent", command_args=[])[1]
    return {tool.name: tool for tool in asyncio.run(server.list_tools())}


@pytest.mark.spec("CONN-POSTIZ-AGENT-R013")
def test_every_served_tool_has_its_reviewed_effect() -> None:
    """A new, renamed or changed tool fails here until somebody has read its code."""
    tools = served()
    hints = {
        name: (tool.annotations.read_only_hint, tool.annotations.destructive_hint)
        for name, tool in tools.items()
    }
    assert hints == {name: HINTS[effect] for name, effect in REVIEWED.items()}
    assert {name: REVIEWED[name] for name in EFFECTS} == EFFECTS
    asks = {
        name
        for name, tool in tools.items()
        if "confirm" in tool.parameters["properties"]
    }
    assert asks == {
        name for name, effect in REVIEWED.items() if effect == "destructive"
    }

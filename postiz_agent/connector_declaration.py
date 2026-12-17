"""What Postiz provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Plan, write, schedule and review social media posts across your connected "
        "channels in Postiz, and read how they perform."
    ),
    asks=(
        "Schedule this announcement on my LinkedIn and Bluesky channels for next Tuesday at 9am.",
        "Which posts are planned for the next two weeks, and which channels have a broken connection?",
        "How did last month's posts on my Instagram channel perform?",
    ),
    example=ProfileExample(
        tool="postiz_list_integrations",
        arguments={},
        text="Returns the social channels connected to your Postiz organisation; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Posts",
            can_do="List the content calendar, create drafts and scheduled posts, move them between draft and scheduled, edit their settings and delete them.",
            tools=(
                "postiz_list_posts",
                "postiz_create_post",
                "postiz_change_post_status",
                "postiz_update_post_settings",
                "postiz_update_release_id",
                "postiz_get_missing_content",
                "postiz_delete_post",
                "postiz_delete_post_by_group",
                "postiz_find_slot",
                "postiz_get_post_timeline",
            ),
        ),
        ProfilePurpose(
            purpose="Review and comments",
            can_do="Share a preview of a post and read or leave review comments on it.",
            tools=(
                "postiz_get_post_preview",
                "postiz_list_post_comments",
                "postiz_create_post_comment",
            ),
        ),
        ProfilePurpose(
            purpose="Channels",
            can_do="List connected channels, check their health and posting rules, get a link to connect a new one, run a channel's provider tools or delete one.",
            tools=(
                "postiz_list_integrations",
                "postiz_list_groups",
                "postiz_get_channel_health",
                "postiz_get_integration_settings",
                "postiz_get_integration_url",
                "postiz_trigger_integration_tool",
                "postiz_delete_channel",
            ),
        ),
        ProfilePurpose(
            purpose="Analytics",
            can_do="Read audience and engagement figures for a channel or a single published post.",
            tools=("postiz_get_analytics", "postiz_get_post_analytics"),
        ),
        ProfilePurpose(
            purpose="Media library",
            can_do="List the media library and add images or video from a file, from base64 content or from a public link.",
            tools=("postiz_list_media", "postiz_upload_*"),
        ),
        ProfilePurpose(
            purpose="Video and clips",
            can_do="Generate videos and cut long videos into short vertical clips.",
            tools=(
                "postiz_generate_video",
                "postiz_video_function",
                "postiz_start_clipping",
                "postiz_get_clipping",
                "postiz_list_clippings",
            ),
        ),
        ProfilePurpose(
            purpose="Account and administration",
            can_do="Check the connection, see which organisation the key belongs to, read notifications and, with an admin key, users, activity and credits.",
            tools=(
                "postiz_check_connection",
                "postiz_get_me",
                "postiz_list_notifications",
                "postiz_get_account_overview",
                "postiz_get_org_activity",
                "postiz_list_users",
                "postiz_reset_credits",
            ),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load posts, channels and analytics into the knowledge graph.",
            tools=("postiz_ingest_*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="POSTIZ_URL",
            required=True,
            meaning="Address of your Postiz server.",
            example="https://postiz.example.com",
        ),
        ProfileSetting(
            name="POSTIZ_TOKEN",
            required=True,
            meaning="Your Postiz public API key.",
            example="your-api-key",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    title="Postiz",
    profile=PROFILE,
    capabilities=(
        CapabilityClaim(id="social", tool="postiz_create_post"),
        CapabilityClaim(id="video_gen", tool="postiz_generate_video"),
    ),
)

"""Validate and create categories and channels from a layout."""

from typing import Any


_LAYOUT_ERROR = "layout must contain a categories array of named categories and channels"


def _validate(layout: Any) -> list[tuple[str, list[tuple[str, str, str | None]]]]:
    if not isinstance(layout, dict) or not isinstance(layout.get("categories"), list):
        raise ValueError(_LAYOUT_ERROR)

    validated = []
    for category in layout["categories"]:
        if not isinstance(category, dict):
            raise ValueError(_LAYOUT_ERROR)
        category_name = category.get("name")
        channels = category.get("channels")
        if not isinstance(category_name, str) or not category_name.strip() or not isinstance(channels, list):
            raise ValueError(_LAYOUT_ERROR)

        validated_channels = []
        for channel in channels:
            if not isinstance(channel, dict):
                raise ValueError(_LAYOUT_ERROR)
            name = channel.get("name")
            kind = channel.get("type")
            topic = channel.get("topic")
            if not isinstance(name, str) or not name.strip() or kind not in ("text", "voice"):
                raise ValueError(_LAYOUT_ERROR)
            if kind == "text":
                if topic is not None and not isinstance(topic, str):
                    raise ValueError(_LAYOUT_ERROR)
            else:
                topic = None
            validated_channels.append((name, kind, topic))
        validated.append((category_name, validated_channels))
    return validated


async def apply_layout(guild, layout) -> list[str]:
    """Create all validated categories and channels, returning output lines."""
    categories = _validate(layout)
    messages = []
    for category_name, channels in categories:
        category = await guild.create_category(category_name)
        messages.append(f"Created category {category.name} ({category.id})")
        for name, kind, topic in channels:
            if kind == "text":
                channel = await guild.create_text_channel(name, category=category, topic=topic)
            else:
                channel = await guild.create_voice_channel(name, category=category)
            messages.append(f"Created {kind} channel {channel.name} ({channel.id})")
    return messages

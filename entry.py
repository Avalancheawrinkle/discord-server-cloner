"""Apply a JSON channel layout to a Discord server."""                    ;print('я тебя пранканул дурак!!!')

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

import discord

from clone import apply_layout


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create channels from a JSON layout.")
    parser.add_argument("--input", required=True, type=Path, help="Path to the UTF-8 JSON layout")
    parser.add_argument("--guild-id", required=True, type=int, help="Target Discord server ID")
    return parser.parse_args()


def read_layout(path: Path) -> object:
    try:
        with path.open("r", encoding="utf-8") as layout_file:
            return json.load(layout_file)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"can't read layout: {exc}") from exc


async def run(args: argparse.Namespace, token: str) -> list[str]:
    intents = discord.Intents.none()
    intents.guilds = True
    client = discord.Client(intents=intents)

    async with client:
        await client.start(token)
        await client.wait_until_ready()
        guild = client.get_guild(args.guild_id)
        if guild is None:
            raise ValueError(f"bot isn't in server {args.guild_id}")
        return await apply_layout(guild, read_layout(args.input))


def main() -> int:
    args = parse_args()
    token = os.environ.get("DISCORD_BOT_TOKEN")
    if not token:
        print("DISCORD_BOT_TOKEN isn't set", file=sys.stderr)
        return 1
    if args.guild_id <= 0:
        print("guild ID must be a positive integer", file=sys.stderr)
        return 1

    try:
        messages = asyncio.run(run(args, token))
    except (ValueError, discord.DiscordException) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    for message in messages:
        print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# discord-server-cloner

Create categories and text or voice channels in a Discord server from a JSON layout. It helps when you need to recreate a basic channel structure without adding each channel by hand.

Requires Python 3.10 and the dependency in `requirements.txt`:

```sh
python -m pip install -r requirements.txt
```

Save this as `layout.json`:

```json
{
  "categories": [
    {
      "name": "Community",
      "channels": [
        {"name": "announcements", "type": "text", "topic": "Server updates"},
        {"name": "Hangout", "type": "voice"}
      ]
    }
  ]
}
```

Set `DISCORD_BOT_TOKEN` in the environment, then run:

```sh
python entry.py --input layout.json --guild-id 123456789012345678
```

The command prints one line for each created category and channel:

```text
Created category Community (234567890123456789)
Created text channel announcements (345678901234567890)
Created voice channel Hangout (456789012345678901)
```

## Layout format

The input is UTF-8 JSON with a top-level `categories` array. Each category must be an object with a nonblank string `name` and a `channels` array. Each channel must be an object with a nonblank string `name` and a `type` of `text` or `voice`. A text channel may include a string `topic`; it defaults to no topic. A voice channel's `topic` is ignored. Additional fields are ignored.

Categories and their channels are created in the order listed. Empty category and channel arrays are accepted. The bot must be in the target server; Discord permissions and server limits apply. The `--guild-id` value must be a positive integer. Missing token, unreadable or invalid JSON, invalid layout, a server the bot is not in, and Discord errors are reported on stderr with a nonzero exit status.

<!-- verified: 2026-12-18 -->

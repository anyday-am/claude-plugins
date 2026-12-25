# Anyday for Claude

Every city, any venue, every show. Ask Claude what's on, and it answers from [Anyday](https://www.anyday.am): upcoming music, theater, film and exhibitions, city by city, each with its day, time, venue and a link to its Anyday page, where the official ticket link is.

No account and no sign-in. The plugin only reads: it does not buy tickets, save anything or change anything.

## Install

In Claude Code:

```
/plugin marketplace add anyday-am/claude-plugins
/plugin install anyday@anyday
```

## Try

- "What live music is on in Berlin this weekend?"
- "What's coming up at Berghain?"
- "Any jazz in Amsterdam in January?"
- `/anyday:shows Tel Aviv tonight`

## What it adds

- **MCP server `anyday`** at `https://www.anyday.am/mcp`, with four read-only tools: `find_shows`, `find_places`, `profile_shows` and `list_cities`.
- **Skill `find-shows`**: how Claude answers "what's on" questions.
- **Command `/anyday:shows`**: a city, venue or artist, and when.

## Privacy

Claude sends Anyday the request it needs answered: for example a city, a venue name and the days you asked about. Read the [privacy policy](https://www.anyday.am/privacy).

## Help

The [help page](https://www.anyday.am/connect) covers setup in Claude and other assistants. For anything else, write to support@anyday.am.

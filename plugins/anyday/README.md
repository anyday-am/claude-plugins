# Anyday for Claude

Ask Claude what's on. This plugin connects Claude to [Anyday](https://www.anyday.am), which lists the upcoming shows (music, theater, film and exhibitions) at the venues it follows, city by city.

## Install

```
/plugin install anyday --marketplace anyday-am/claude-plugins
```

## What it adds

- **MCP server `anyday`** at `https://www.anyday.am/mcp`: read-only, no sign-in. Tools: `find_shows`, `find_places`, `profile_shows`, `list_cities`.
- **Skill `find-shows`**: how Claude should answer "what's on" questions.
- **Command `/anyday:shows`**: e.g. `/anyday:shows Tel Aviv this weekend`, `/anyday:shows Barby`.

## Try

- "What's on in London this Friday?"
- "When does Berghain have shows next week?"
- "Any jazz in Aarhus in February?"

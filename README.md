# Anyday Claude plugins

Every city, any venue, every show: Anyday's plugin marketplace for Claude Code.

```
/plugin marketplace add anyday-am/claude-plugins
/plugin install anyday@anyday
```

| Plugin | What it does |
|---|---|
| [anyday](plugins/anyday) | Ask Claude what's on: upcoming shows by city, venue, artist or festival. |

The same server works in any assistant that takes a remote MCP server: `https://www.anyday.am/mcp` (Streamable HTTP, no sign-in). Steps for each one are on the [help page](https://www.anyday.am/connect).

## One repository for every assistant

Every assistant uses the same server, so only the listing details differ.

| Assistant | What it uses |
|---|---|
| Claude | `plugins/anyday`, read straight from this repository |
| ChatGPT | `dist/anyday-openai.zip`, built from `plugins/anyday` plus OpenAI's own fields in `openai/` |
| Others | The server address above; no package |

Edit the skill, icon, version and server address in `plugins/anyday` only. To build the ChatGPT package:

```
python3 scripts/build-openai.py
```

MIT licence. The licence covers the files in this repository, not Anyday's name, logo or show listings.

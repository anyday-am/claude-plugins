#!/usr/bin/env python3
"""Build dist/anyday-openai.zip, the package uploaded to OpenAI's plugin portal.

The skill, icon, version and server URL come from plugins/anyday (the Claude
plugin), so they are kept in one place. Only OpenAI's own fields live in openai/.
"""
import json
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLAUDE = ROOT / "plugins" / "anyday"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    claude = load(CLAUDE / ".claude-plugin" / "plugin.json")
    plugin = load(ROOT / "openai" / "plugin.json")
    mcp = load(ROOT / "openai" / "mcp.json")

    plugin["version"] = claude["version"]
    for name, server in load(CLAUDE / ".mcp.json")["mcpServers"].items():
        mcp["mcpServers"][name]["url"] = server["url"]

    openai = plugin["extensions"]["com.openai"]
    ui, cases = openai["interface"], openai["review"]["test_cases"]
    problems = []
    for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000)):
        if len(ui[field]) > limit:
            problems.append(f"{field} is over {limit} characters")
    if len(ui["defaultPrompt"]) > 3 or any(len(p) > 128 for p in ui["defaultPrompt"]):
        problems.append("defaultPrompt allows 3 prompts of 128 characters")
    if (len(cases["positive"]), len(cases["negative"])) != (5, 3):
        problems.append("test_cases needs exactly 5 positive and 3 negative")
    if any("url" not in s for s in mcp["mcpServers"].values()):
        problems.append("a server in openai/mcp.json is not in the Claude plugin")
    if problems:
        sys.exit("Not built:\n- " + "\n- ".join(problems))
    if not openai["review"].get("demo_recording_url"):
        print("Note: review.demo_recording_url is not set. OpenAI requires it before review.")

    out = ROOT / "dist" / "anyday-openai.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("plugin.json", json.dumps(plugin, indent=2, ensure_ascii=False) + "\n")
        z.writestr("mcp.json", json.dumps(mcp, indent=2) + "\n")
        z.write(CLAUDE / ".claude-plugin" / "icon.png", "assets/icon.png")
        z.write(CLAUDE / "LICENSE", "LICENSE")
        for skill in sorted((CLAUDE / "skills").rglob("*")):
            if skill.is_file() and not skill.name.startswith("."):
                z.write(skill, skill.relative_to(CLAUDE).as_posix())
    print(f"Built {out.relative_to(ROOT)}, version {plugin['version']}")


if __name__ == "__main__":
    main()

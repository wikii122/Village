#!/usr/bin/env python3
"""Adapt the Claude-format source roles for the separate Copilot package."""

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE_AGENTS = ROOT / "claude" / "agents"
SOURCE_PAPA = ROOT / "claude" / "skills" / "papa" / "SKILL.md"
OUTPUT = ROOT / "copilot" / "agents"
TOOL_MAP = {
    "Read": "read",
    "Grep": "search",
    "Glob": "search",
    "Edit": "edit",
    "Write": "edit",
    "Bash": "execute",
}


def render(source, expected_name, papa=False):
    """Parse the deliberately narrow source format, rejecting unknown metadata."""
    text = source.read_text(encoding="utf-8").replace("\r\n", "\n")
    match = re.fullmatch(
        r"---\nname: ([a-z-]+)\ndescription: ([^\n]+)\n"
        r"(?:tools: ([^\n]+)\n)?---\n\n([\s\S]*\S)\n",
        text,
    )
    if not match or match[1] != expected_name:
        raise ValueError(f"Unexpected source format or name: {source}")
    name, description, tools, body = match.groups()
    tools_line = ""
    if tools is not None:
        translated = []
        for tool in tools.split(", "):
            if tool not in TOOL_MAP:
                raise ValueError(f"Unsupported Claude tool {tool!r} in {source}")
            mapped = TOOL_MAP[tool]
            if mapped not in translated:
                translated.append(mapped)
        tools_line = f"tools: {json.dumps(translated)}\n"
    if papa:
        body = re.sub(r"\bvillage:([a-z-]+)\b", r"village/village-\1", body)
    label = "Village Chief" if papa else f"village-{name}"
    visibility = "" if papa else "user-invocable: false\n"
    return (
        f"---\nname: {label}\ndescription: {description}\n"
        f"{visibility}{tools_line}---\n\n{body}\n"
    )


def build_outputs(source_agents=SOURCE_AGENTS, source_papa=SOURCE_PAPA):
    files = sorted(source_agents.glob("*.md"))
    if not files:
        raise ValueError(f"No source agents in {source_agents}")
    outputs = {}
    for source in files:
        if source.stem == "papa":
            raise ValueError("Papa must be a skill, not a source agent")
        outputs[f"village-{source.stem}.agent.md"] = render(source, source.stem)
    outputs["village-papa.agent.md"] = render(source_papa, "papa", papa=True)
    return outputs


def sync(outputs, output_dir=OUTPUT, check=False):
    """Check or update only expected adapters; never remove unexpected files."""
    existing = {file.name for file in output_dir.glob("*.agent.md")}
    extra = existing - outputs.keys()
    if extra:
        raise ValueError(f"Unexpected adapter files (not removed): {', '.join(sorted(extra))}")
    stale = []
    for name, content in outputs.items():
        target = output_dir / name
        current = target.read_text(encoding="utf-8") if target.exists() else None
        if current != content:
            stale.append(name)
            if not check:
                target.write_text(content, encoding="utf-8", newline="\n")
    return stale


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report drift without writing")
    args = parser.parse_args()
    try:
        outputs = build_outputs()
        stale = sync(outputs, check=args.check)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    if args.check and stale:
        print("Missing or stale adapters: " + ", ".join(stale), file=sys.stderr)
        return 1
    print(f"{'Verified' if args.check else 'Generated'} {len(outputs)} Copilot roles.")
    if not args.check and stale:
        print("Updated: " + ", ".join(stale))
    return 0


if __name__ == "__main__":
    sys.exit(main())

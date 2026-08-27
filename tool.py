#!/usr/bin/env python3
"""ToolGuest experiment tool (third-party git source).

Entrypoint contract (aq_tool_sdk/examples/README.md):
  - reads ONE JSON object from stdin (the tool arguments);
  - prints ONE JSON object to stdout (the tool result);
  - exit code 0 on success.

Real logic: style-dependent greeting + name analytics (length, word count,
uppercased form). Deliberately more than an echo so the product result
proves the tool actually ran.
"""
import json
import sys

TEMPLATES = {
    "friendly": "Hey {name}, welcome to ToolGuest!",
    "formal": "Dear {name}, we are pleased to welcome you to ToolGuest.",
}


def main() -> None:
    data = json.load(sys.stdin)
    name = str(data.get("name", "guest")).strip() or "guest"
    style = data.get("style", "friendly")
    if style not in TEMPLATES:
        style = "friendly"
    result = {
        "greeting": TEMPLATES[style].format(name=name),
        "shout": name.upper(),
        "name_length": len(name),
        "word_count": len(name.split()),
        "style_used": style,
    }
    print(json.dumps(result))


if __name__ == "__main__":
    main()

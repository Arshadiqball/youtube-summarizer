"""Chapters from a timestamped YouTube transcript."""
from __future__ import annotations
import re

def chapters(lines: list[str]) -> list[dict]:
    current = None
    found = []
    for raw in lines:
        line = raw.strip()
        match = re.match(r"\\[(\\d+)\\]\\s*(.*)", line)
        if not match:
            raise ValueError("line needs [seconds] prefix")
        second, text = int(match.group(1)), match.group(2).strip()
        if text.lower().startswith("chapter:"):
            current = {"start": second, "title": text.split(":", 1)[1].strip(), "lines": []}
            if not current["title"]:
                raise ValueError("chapter title required")
            found.append(current)
        elif current is None:
            raise ValueError("chapter must come first")
        else:
            current["lines"].append(text)
    if not found:
        raise ValueError("no chapters")
    return found

def main() -> None:
    print(chapters(["[0] Chapter: Intro", "[5] Hello there"]))

if __name__ == "__main__":
    main()

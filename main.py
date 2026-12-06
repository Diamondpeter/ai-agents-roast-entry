"""Entry for the make.fun bounty "Best One-Line Roast of AI Agents Wins".

Writes one single-sentence roast of overhyped AI agents to
/output/entry.txt (UTF-8, 1-160 characters).
"""

import os

ROAST = (
    "They sold me a multi-agent system: one model arguing with itself "
    "in five tabs, calling the loudest copy 'consensus'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()

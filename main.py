"""Cat's Out-of-Office entry.

Writes one short auto-reply line to /output/entry.txt.
The cat has taken over the inbox while its human is on vacation.
"""

import os


LINE = (
    "Out of office: my human is on vacation, so I'm in charge — "
    "your email has been sat on, meetings are naps now, and I'll "
    "reply when the sunbeam moves or tuna arrives."
)


def main() -> None:
    # The gate accepts 1 to 200 characters; keep the reply inside it.
    assert 1 <= len(LINE) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

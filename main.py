"""Deadpan weather forecast for a city that does not exist.

Writes exactly one line to entry.txt in the output directory.
Deterministic: the same bytes on every run. Stdlib only, no network.
"""

import os

LINE = (
    "In Glorbania, expect 14 centimetres of sideways rain, "
    "followed by a formal apology from the clouds."
)


def main() -> None:
    line = LINE
    if not line or not line.strip():
        raise ValueError("forecast line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("forecast line must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(
            "forecast line must be 1 to 160 Unicode code points, "
            f"got {len(line)}"
        )
    line.encode("utf-8")  # raises if not valid UTF-8-encodable text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()

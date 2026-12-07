"""Write the make.fun Wi-Fi password punchline to entry.txt.

Deterministic: one fixed string, standard library only, no network,
no timestamps, no randomness. Every run writes byte-identical output.
"""

import os
from pathlib import Path

PASSWORD = "you-just-agreed-to-feed-the-cat"


def main() -> None:
    assert "\n" not in PASSWORD and 1 <= len(PASSWORD) <= 120
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PASSWORD, encoding="utf-8")


if __name__ == "__main__":
    main()

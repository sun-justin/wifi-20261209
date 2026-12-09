# SPDX-License-Identifier: MIT
"""Wi-Fi Password Punchline Sprint — one-line joke about Wi-Fi passwords.

Writes a single line of comedy to /output/entry.txt (one line, <= 140 chars).
Standard library only.
"""

from pathlib import Path

ENTRY = (
    "The password for 'FBI Surveillance Van' is taped under the router, "
    "so everyone here is online except the genius who taped it there."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

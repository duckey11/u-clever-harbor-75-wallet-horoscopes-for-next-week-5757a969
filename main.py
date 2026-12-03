"""Wallet Horoscopes for Next Week.

Writes a single-line horoscope for a crypto wallet to /output/entry.txt.
Standard library only, deterministic, no network, reads no other files.
"""

import os

ENTRY = (
    "Next week, Mercury retrogrades into your wallet: your long-awaited "
    "airdrop lands worth twelve cents, gas costs thirteen."
)


def main() -> None:
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, mode=0o755)
        os.chmod(output_dir, 0o755)
    entry_file_path = os.path.join(output_dir, "entry.txt")
    with open(entry_file_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(entry_file_path, 0o644)


if __name__ == "__main__":
    main()

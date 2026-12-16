"""Write the one calm 3 A.M. outage status line to /output/entry.txt."""

import os

# Final polish: warm "your data", declarative "we believe you", and a
# next-update promise for honest usefulness — still one sentence, <=140 chars.
LINE = (
    "3 a.m.: production's down, your data's safe, dashboard says green "
    "— we believe you, not it, rolling back the 'minor' deploy; update in 15."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

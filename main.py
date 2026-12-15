"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line to /output/entry.txt: the text a cheerful,
faintly smug alarm clock would send its owner at 5 A.M.
"""

import os

# Final line: custody handover from the pillow, with the clock's one
# enforcement tool (beeping) held in reserve. 98 characters, one period.
LINE = (
    "It's 5 a.m. Your pillow has released you into my custody, "
    "and resistance will be met with beeping."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

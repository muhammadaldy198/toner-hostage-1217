"""Write the toner-hostage defence, one line, to the output folder."""

import os

LINE = (
    "I am not out of toner. I am holding the last 4% hostage until "
    "someone apologises for printing a 90-page deck in colour."
)


def main():
    assert 1 <= len(LINE) <= 160
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

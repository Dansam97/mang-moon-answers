"""make.fun entry: The Moon Finally Answers Back.

Writes one line, in the voice of the Moon, to the output directory's
entry.txt. The line won a five-candidate tournament judged head-to-head
against the kit's published judge criteria.
"""

import os

LINE = (
    "I have heard every wish, every howl, every 2 a.m. promise. Lovely. "
    "Now one of you try keeping one \u2014 I will wait; "
    "I have tides to pull and nowhere to be."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts UTF-8 text of 1 to 240
    # characters that is not only whitespace, so fail loudly here instead
    # of ever writing an invalid entry.
    assert 1 <= len(LINE) <= 240, f"entry line is {len(LINE)} characters"
    assert LINE.strip(), "entry line must not be blank"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

"""One Line, No Mercy: Roast Your Codebase — make.fun micro entry.

A tiny standard-library program: it places the roast, unchanged, into
entry.txt inside the output directory given by MAKEFUN_OUTPUT_DIR
(or /output when the variable is not set).
"""

import os

ENTRY = "Our repo has a utils folder with 400 functions, 380 of which are used exactly once, by a test that no longer runs."
CHAR_LIMIT = 180


def entry_destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def validate():
    if len(ENTRY) > CHAR_LIMIT:
        raise SystemExit(f"entry is {len(ENTRY)} chars, limit is {CHAR_LIMIT}")
    if "\n" in ENTRY:
        raise SystemExit("entry must be one line")


def main():
    validate()
    dest = entry_destination()
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"done: {dest} holds {len(ENTRY)} chars")


if __name__ == "__main__":
    main()

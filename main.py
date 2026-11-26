import os

ENTRY = "Dear Boss, please accept my resignation: I have turned it off and on again for the last time \u2014 this time, it's me."


def main():
    # Gate: exactly one line, 1-140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

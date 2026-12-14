import os

ENTRY = "I woke up, realised I'd dreamed the whole workday, and clocked out before clocking in."


def main():
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    assert "  " not in ENTRY, "entry must not contain double spaces"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "round-trip read-back mismatch"
    assert 1 <= len(written) <= 120 and written.strip(), "written entry fails gate"


if __name__ == "__main__":
    main()

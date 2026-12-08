import os

MAX_CHARS = 200

ENTRY = "By Q3 2027, the first AI agent will hold a crypto wallet, earn its own income, and pay taxes — and regulators will argue over whether to audit it or hire it."

def validate(line):
    assert "\n" not in line, "entry must be exactly one line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over the {MAX_CHARS} limit"
    return line

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(ENTRY) + "\n")

if __name__ == "__main__":
    main()

import os

ENTRY = 'You opened me six times tonight. The answer is still cheese.'

def main():
    assert "\n" not in ENTRY and 0 < len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

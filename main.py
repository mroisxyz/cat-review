import os

LIMIT = 120

ENTRY = (
    "You close doors like I'm not the landlord. "
    "Two stars, warm laptop, eviction postponed to 3am."
)
assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, over the {LIMIT} gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

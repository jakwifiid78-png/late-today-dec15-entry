import os

# One-line late excuse: a toddler, a toy oven, and a ransom in cookies.
ENTRY = "My neighbor's toddler hid my keys in a toy oven and charged me three imaginary cookies to bake them back."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

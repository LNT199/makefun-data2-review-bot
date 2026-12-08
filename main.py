"""Write the one-line entry for the data2 bounty to the output file."""

import os

ENTRY = "I renamed every variable to data2 because the review bot approves any name it has seen before, and it has now seen data2 3,000 times. It approved the whole file in nine seconds."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

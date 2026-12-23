"""First-to-pass even-square sum.

Reads the single input file from MAKEFUN_INPUT_DIR (fallback /input):
one line of space-separated decimal integers (optional minus sign, up
to 1,000 digits each, up to 500,000 of them). Writes the sum of the
squares of the even integers to the matching .out file in
MAKEFUN_OUTPUT_DIR (fallback /output).

Python's exact integers handle the huge values; parity is x & 1, which
is correct for negative integers too (-2 & 1 == 0, -3 & 1 == 1).
"""

import os


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as f:
        data = f.read()
    total = 0
    for token in data.split():
        x = int(token)
        if not x & 1:
            total += x * x
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "w") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()

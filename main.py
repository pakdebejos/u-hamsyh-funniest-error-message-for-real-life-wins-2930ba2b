"""Error Message - Variant C (cannot be unsent): one-line entry for make.fun.

The program writes exactly one line - a real-life error message: ERR_MSG_MISDIRECTED - your message reached your boss instead of your best friend, and it cannot be unsent - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 105 UTF-8 characters, inside the 1-180 gate.
"""
import os

LINE = 'ERR_MSG_MISDIRECTED: Your message reached your boss instead of your best friend, and it cannot be unsent.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()

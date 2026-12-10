# A deadpan one-line excuse for being late, written out to entry.txt.

import os
import sys

LINE = "I was late because the bus driver pulled over to rescue a runaway tortoise crossing the road."

MAX_LENGTH = 120


def main():
    if not LINE or len(LINE) > MAX_LENGTH or "\n" in LINE or "\r" in LINE:
        print("error: excuse line must be a single line of 1-120 characters", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(output_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

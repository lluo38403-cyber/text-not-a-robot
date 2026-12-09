"""Funniest "I'm Not a Robot" Proof Wins — make.fun bounty entry."""

import os

ENTRY = """I once burnt toast, blamed the toaster, apologised to the toaster, and then ate the evidence so nobody would ever know."""


def main():
    if not ENTRY.strip():
        raise SystemExit("empty entry")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(ENTRY)
    print(ENTRY)
    print("done:", target, f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

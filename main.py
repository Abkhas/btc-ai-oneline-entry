#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — writes the entry sentence to /output/entry.txt."""
import os

LINE = "By Friday, Bitcoin's largest holder will be an AI agent that got rich charging humans for permission to ask it about Bitcoin."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

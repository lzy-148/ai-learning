#!/usr/bin/env python
"""CLI entry point for ai-learning."""

import sys


def main():
    """Main CLI entry point."""
    if len(sys.argv) > 1 and sys.argv[1] == "train":
        from ai_learning.train import train
        train()
    else:
        print("Usage: ai-learning train")
        sys.exit(1)


if __name__ == "__main__":
    main()
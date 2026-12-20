#!/usr/bin/env python3
"""Move the next programs from queue/ into 11-practice/ and refresh the manifest."""
import shutil
import sys
from pathlib import Path

from build_manifest import ROOT, build

QUEUE = ROOT / "queue"
TARGET = ROOT / "11-practice"


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    pending = sorted(p for p in QUEUE.iterdir() if p.is_dir()) if QUEUE.exists() else []
    batch = pending[:count]

    if not batch:
        print("Queue is empty, nothing to release.")
        return

    TARGET.mkdir(exist_ok=True)
    for item in batch:
        shutil.move(str(item), str(TARGET / item.name))
        print("released", item.name)

    build()
    print(f"{len(pending) - len(batch)} programs left in the queue")


if __name__ == "__main__":
    main()

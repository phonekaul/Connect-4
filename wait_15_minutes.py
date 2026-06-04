#!/usr/bin/env python3
"""Test script that waits for 15 minutes using time.sleep()."""

import time

WAIT_SECONDS = 15 * 60


def main() -> None:
    print(f"Starting 15-minute wait ({WAIT_SECONDS} seconds)...")
    start = time.time()
    time.sleep(WAIT_SECONDS)
    elapsed = time.time() - start
    print(f"Wait complete. Elapsed: {elapsed:.2f} seconds ({elapsed / 60:.2f} minutes)")


if __name__ == "__main__":
    main()

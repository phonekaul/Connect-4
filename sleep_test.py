#!/usr/bin/env python3
"""Test script that waits for 30 seconds using time.sleep()."""

import time


def wait_thirty_seconds() -> None:
    """Sleep for 30 seconds."""
    time.sleep(30)


if __name__ == "__main__":
    print("Starting 30-second wait...")
    start = time.time()
    wait_thirty_seconds()
    elapsed = time.time() - start
    print(f"Done. Waited {elapsed:.2f} seconds.")

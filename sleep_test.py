"""Test script that waits for 30 seconds using time.sleep()."""

import time


def wait_thirty_seconds() -> None:
    """Wait for 30 seconds."""
    print("Starting 30-second wait...")
    time.sleep(30)
    print("Finished waiting 30 seconds.")


if __name__ == "__main__":
    wait_thirty_seconds()

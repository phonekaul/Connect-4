"""Test script that waits for 15 minutes using time.sleep()."""

import time

WAIT_SECONDS = 15 * 60


def wait_fifteen_minutes() -> None:
    """Block for fifteen minutes."""
    print(f"Starting {WAIT_SECONDS}-second (15 minute) wait...")
    time.sleep(WAIT_SECONDS)
    print("Finished 15 minute wait.")


if __name__ == "__main__":
    wait_fifteen_minutes()

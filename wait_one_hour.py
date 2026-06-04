"""Test script: waits for one hour using time.sleep(). For testing long-running work orders."""

import time

ONE_HOUR_SECONDS = 60 * 60


def wait_one_hour() -> None:
    print(f"Starting 1-hour wait ({ONE_HOUR_SECONDS} seconds)...")
    time.sleep(ONE_HOUR_SECONDS)
    print("1-hour wait complete.")


if __name__ == "__main__":
    wait_one_hour()

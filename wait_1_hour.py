"""Test script: waits 1 hour using time.sleep(). For testing purposes only."""

import time

WAIT_SECONDS = 60 * 60  # 1 hour


def main() -> None:
    print(f"Starting {WAIT_SECONDS // 60}-minute wait at {time.strftime('%Y-%m-%d %H:%M:%S')}")
    time.sleep(WAIT_SECONDS)
    print(f"Finished wait at {time.strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()

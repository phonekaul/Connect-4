"""Test script: waits 15 minutes using time.sleep(). For testing purposes only."""

import time

WAIT_SECONDS = 15 * 60  # 15 minutes


def main() -> None:
    print(f"Starting {WAIT_SECONDS // 60}-minute wait at {time.strftime('%Y-%m-%d %H:%M:%S')}")
    time.sleep(WAIT_SECONDS)
    print(f"Finished wait at {time.strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()

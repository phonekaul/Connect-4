"""Test script: waits 30 seconds using time.sleep(). For testing purposes only."""

import time

WAIT_SECONDS = 30


def main() -> None:
    print(f"Starting {WAIT_SECONDS}-second wait at {time.strftime('%Y-%m-%d %H:%M:%S')}")
    time.sleep(WAIT_SECONDS)
    print(f"Finished wait at {time.strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()

"""Simple auto clicker using pynput.

Press F8 to toggle clicking on/off. Press F9 to exit.
"""
from __future__ import annotations

import argparse
import threading
import time
from dataclasses import dataclass

from pynput import keyboard, mouse


@dataclass
class ClickerConfig:
    interval: float
    button: mouse.Button
    exit_key: keyboard.Key | keyboard.KeyCode
    toggle_key: keyboard.Key | keyboard.KeyCode


class AutoClicker:
    def __init__(self, config: ClickerConfig) -> None:
        self._config = config
        self._mouse = mouse.Controller()
        self._clicking = False
        self._stop_event = threading.Event()
        self._lock = threading.Lock()

    def start(self) -> None:
        worker = threading.Thread(target=self._run, daemon=True)
        worker.start()
        with keyboard.Listener(on_press=self._on_press) as listener:
            listener.join()
        self._stop_event.set()
        worker.join(timeout=1)

    def _on_press(self, key: keyboard.Key | keyboard.KeyCode) -> None:
        if key == self._config.toggle_key:
            with self._lock:
                self._clicking = not self._clicking
            state = "on" if self._clicking else "off"
            print(f"Auto clicker toggled {state}.")
            return

        if key == self._config.exit_key:
            print("Exiting auto clicker.")
            self._stop_event.set()
            return False

    def _run(self) -> None:
        while not self._stop_event.is_set():
            with self._lock:
                clicking = self._clicking
            if clicking:
                self._mouse.click(self._config.button)
                time.sleep(self._config.interval)
            else:
                time.sleep(0.05)


def parse_args() -> ClickerConfig:
    parser = argparse.ArgumentParser(description="Simple auto clicker")
    parser.add_argument(
        "--interval",
        type=float,
        default=0.1,
        help="Seconds between clicks (default: 0.1).",
    )
    parser.add_argument(
        "--button",
        choices=["left", "right", "middle"],
        default="left",
        help="Mouse button to click.",
    )
    args = parser.parse_args()

    button_map = {
        "left": mouse.Button.left,
        "right": mouse.Button.right,
        "middle": mouse.Button.middle,
    }

    return ClickerConfig(
        interval=max(0.01, args.interval),
        button=button_map[args.button],
        toggle_key=keyboard.Key.f8,
        exit_key=keyboard.Key.f9,
    )


def main() -> None:
    config = parse_args()
    print("Press F8 to toggle clicking on/off. Press F9 to quit.")
    AutoClicker(config).start()


if __name__ == "__main__":
    main()

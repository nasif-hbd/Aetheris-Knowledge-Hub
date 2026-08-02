"""
Opens any application by name, cross-platform (Windows, macOS, Linux).

Usage:
    python open_app.py notepad
    python open_app.py "Visual Studio Code"
    python open_app.py /usr/bin/firefox
"""

import argparse
import platform
import subprocess
import sys


def open_app(name: str) -> None:
    system = platform.system()

    try:
        if system == "Windows":
            # os.startfile handles both registered apps and file paths.
            import os

            os.startfile(name)  # type: ignore[attr-defined]
        elif system == "Darwin":
            subprocess.Popen(["open", "-a", name])
        else:  # Linux and other Unix-like systems
            subprocess.Popen([name])
    except (FileNotFoundError, OSError) as exc:
        print(f"Could not open '{name}': {exc}")
        sys.exit(1)

    print(f"Opened '{name}'.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Open any application by name.")
    parser.add_argument("app", help="Application name or path to open.")
    args = parser.parse_args()
    open_app(args.app)


if __name__ == "__main__":
    main()

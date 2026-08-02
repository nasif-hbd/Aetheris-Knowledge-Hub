"""
Closes any running application by process name, cross-platform.

Usage:
    python close_app.py notepad.exe
    python close_app.py Safari
    python close_app.py firefox --force

Requires:
    pip install psutil
"""

import argparse
import sys

import psutil


def close_app(name: str, force: bool = False) -> int:
    closed = 0
    name_lower = name.lower()

    for proc in psutil.process_iter(["pid", "name"]):
        proc_name = (proc.info.get("name") or "").lower()
        if name_lower in proc_name:
            try:
                if force:
                    proc.kill()
                else:
                    proc.terminate()
                closed += 1
                print(f"Closed '{proc.info['name']}' (pid {proc.info['pid']}).")
            except (psutil.NoSuchProcess, psutil.AccessDenied) as exc:
                print(f"Could not close pid {proc.info['pid']}: {exc}")

    return closed


def main() -> None:
    parser = argparse.ArgumentParser(description="Close any running application by process name.")
    parser.add_argument("app", help="Process/application name to close (partial match, case-insensitive).")
    parser.add_argument("--force", action="store_true", help="Force kill instead of a graceful terminate.")
    args = parser.parse_args()

    closed = close_app(args.app, force=args.force)
    if closed == 0:
        print(f"No running process matching '{args.app}' was found.")
        sys.exit(1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Find desktop and system software for the get-good skill.

Big apps (Blender, Krita, Godot, GIMP...) mostly do not live on GitHub, so
GitHub search misses them. This script checks whether each name is already
installed, then searches every package manager present on this machine.
It only searches: it never installs anything.

Usage:
  python3 find_software.py blender krita godot
"""

from __future__ import annotations

import shutil
import subprocess
import sys

# (manager command, search arguments, label). The name is appended last.
MANAGERS = [
    ("pacman", ["-Ss"], "pacman (Arch, CachyOS, Manjaro)"),
    ("apt", ["search", "--names-only"], "apt (Debian, Ubuntu)"),
    ("dnf", ["search"], "dnf (Fedora)"),
    ("zypper", ["search"], "zypper (openSUSE)"),
    ("flatpak", ["search"], "flatpak (any Linux, can install per user)"),
    ("snap", ["find"], "snap"),
    ("brew", ["search"], "Homebrew (macOS, Linux)"),
    ("winget", ["search"], "winget (Windows)"),
    ("choco", ["search"], "Chocolatey (Windows)"),
    ("scoop", ["search"], "Scoop (Windows)"),
]


def run(cmd: list[str]) -> str:
    try:
        out = subprocess.run(
            cmd, capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=60, check=False,
        )
        return (out.stdout or "").strip()
    except (subprocess.TimeoutExpired, OSError) as err:
        return f"(search failed: {err})"


def version_of(path: str) -> str:
    text = run([path, "--version"])
    return text.splitlines()[0][:100] if text else "version unknown"


def main() -> None:
    names = sys.argv[1:]
    if not names:
        sys.exit("Usage: python3 find_software.py <name> [<name> ...]")
    present = [m for m in MANAGERS if shutil.which(m[0])]
    print("Package managers found: " + (", ".join(m[2] for m in present) or "none"))
    for name in names:
        print(f"\n===== {name}")
        path = shutil.which(name)
        print(f"Installed: yes, {path} ({version_of(path)})" if path else "Installed: not on PATH")
        for cmd, args, label in present:
            lines = [ln for ln in run([cmd, *args, name]).splitlines() if ln.strip()]
            if lines and not lines[0].lower().startswith(("no matches", "no packages")):
                print(f"-- {label}")
                for ln in lines[:6]:
                    print("   " + ln[:150])


if __name__ == "__main__":
    main()

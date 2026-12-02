#!/usr/bin/env python3
"""
EO Framework -- Draw.io to PNG Exporter

Exports architecture-application.drawio and architecture-technology.drawio
to their .png renders. The .drawio files are authoritative; the .png is
always exported from them, never edited separately
(architecture-diagrams.md, Conventions > Source).

Detection order (highest to lowest fidelity):
  1. drawio CLI in PATH (Linux native / snap)
  2. Draw.io desktop on Windows (WSL only -- path auto-detected)

There is no code-generated fallback for this solution: both views have a
.drawio source, so the Python `diagrams`-library fallback the specification
allows does not apply here.

Usage (run from this directory):
    python3 export_drawio.py
    python3 export_drawio.py --scale 2
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

VIEWS = ["architecture-application", "architecture-technology"]

_WINDOWS_DRAWIO_PATHS = [
    "/mnt/c/Program Files/draw.io/draw.io.exe",
    "/mnt/c/Program Files (x86)/draw.io/draw.io.exe",
]


def _find_linux_drawio() -> str | None:
    for candidate in ("drawio", "/snap/bin/drawio", "/usr/bin/drawio", "/usr/local/bin/drawio"):
        resolved = shutil.which(candidate) or (candidate if Path(candidate).exists() else None)
        if resolved:
            return resolved
    return None


def _find_windows_drawio() -> str | None:
    candidates = list(_WINDOWS_DRAWIO_PATHS)
    users_root = Path("/mnt/c/Users")
    if users_root.exists():
        for user_dir in users_root.iterdir():
            candidates.append(str(user_dir / "AppData/Local/Programs/draw.io/draw.io.exe"))
    for path in candidates:
        if Path(path).exists():
            return path
    return None


def _wsl_to_win(path: Path) -> str | None:
    result = subprocess.run(["wslpath", "-w", str(path)], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def _export(exe_or_cli: str, is_windows: bool, drawio_file: Path, output_png: Path, scale: int) -> bool:
    if is_windows:
        win_in = _wsl_to_win(drawio_file)
        win_out = _wsl_to_win(output_png)
        if not win_in or not win_out:
            print("  Could not convert paths to Windows format -- skipping.")
            return False
        cmd = [exe_or_cli, "--export", "--format", "png", "--scale", str(scale), "--output", win_out, win_in]
    else:
        cmd = [exe_or_cli, "--export", "--format", "png", "--scale", str(scale),
               "--output", str(output_png), str(drawio_file)]

    result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if result.returncode == 0 and output_png.exists():
        return True
    print(f"  Export failed: {result.stderr.strip() or result.stdout.strip()}")
    return False


def main():
    parser = argparse.ArgumentParser(description="Export both architecture views to PNG.")
    parser.add_argument("--scale", type=int, default=2, help="Export scale factor (default: 2 for high-DPI)")
    args = parser.parse_args()

    cwd = Path.cwd()
    linux_cli = _find_linux_drawio()
    win_exe = _find_windows_drawio()

    if not linux_cli and not win_exe:
        print("No draw.io CLI or desktop install found (checked PATH and the Windows")
        print("Program Files locations). Install draw.io desktop to export locally,")
        print("or open each .drawio file in the draw.io web app and export manually.")
        sys.exit(1)

    all_ok = True
    for view in VIEWS:
        drawio_file = cwd / f"{view}.drawio"
        output_png = cwd / f"{view}.png"
        print(f"\nExporting: {drawio_file.name} -> {output_png.name}")
        if not drawio_file.exists():
            print(f"  Source not found: {drawio_file}")
            all_ok = False
            continue
        ok = False
        if linux_cli:
            ok = _export(linux_cli, False, drawio_file, output_png, args.scale)
        if not ok and win_exe:
            ok = _export(win_exe, True, drawio_file, output_png, args.scale)
        if ok:
            print(f"  Exported -> {output_png}")
        else:
            all_ok = False

    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()

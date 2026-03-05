"""
Single-file Launcher for Scene Cleanup Tool (modular)

Place this file next to the `scene_check_tool/` folder.

Expected folder layout:
- SceneCheck_Launcher.py
- scene_check_tool/
    - __init__.py
    - constants.py
    - core.py
    - ui.py
    - launcher.py

Usage from Maya (Script Editor / Shelf):
---------------------------------------
import importlib.util, sys

p = r"E:/00_Programas/AutodeskMaya/Maya2026/Tools/00_Tools/2026/Tool_CheckScene/SceneCheck_Launcher.py"

spec = importlib.util.spec_from_file_location("SceneCheck_Launcher", p)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)

mod.launch()
"""

from __future__ import annotations

import os
import sys


def _ensure_package_on_syspath():
    tool_dir = os.path.dirname(os.path.abspath(__file__))
    if tool_dir not in sys.path:
        sys.path.insert(0, tool_dir)
    return tool_dir


def launch():
    _ensure_package_on_syspath()
    from scene_check_tool import launcher as pkg_launcher
    return pkg_launcher.launch()


if __name__ == "__main__":
    launch()

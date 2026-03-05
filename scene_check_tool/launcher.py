# -*- coding: utf-8 -*-
"""scene_check_tool.launcher

Safe entrypoint for the Scene Cleanup / Check tool.
"""
from __future__ import annotations

from .ui import show_clean_scene_ui


def launch():
    """Launch the Scene Cleanup UI."""
    return show_clean_scene_ui()

"""scene_check_tool.ui

Maya cmds UI for the Scene Cleanup / Check tool.
"""
from __future__ import annotations

from maya import cmds # type: ignore
from .constants import TOOL_VERSION
from .core import clean_scene_with_log


def show_clean_scene_ui():
    window_name = "cleanSceneUI"
    if cmds.window(window_name, exists=True):
        cmds.deleteUI(window_name)

    window = cmds.window(
        window_name,
        title=f"Cleanup Tool V{TOOL_VERSION}",
        widthHeight=(500, 950),
        sizeable=False
    )

    form = cmds.formLayout()

    scroll_field = cmds.scrollField(editable=False, wordWrap=True)

    clean_button = cmds.button(label="Run Cleanup", height=40, bgc=(0.5, 0.7, 0.5))
    rename_button = cmds.button(label="Auto-Rename Duplicated Meshes", height=40, bgc=(0.5, 0.6, 0.8))
    clear_log_button = cmds.button(label="Clear Log", height=30)

    def on_clean_button(*_):
        log_text = clean_scene_with_log(rename_duplicates=False)
        cmds.scrollField(scroll_field, edit=True, text=log_text)

    def on_rename_duplicates(*_):
        log_text = clean_scene_with_log(rename_duplicates=True)
        cmds.scrollField(scroll_field, edit=True, text=log_text)
        cmds.select(clear=True)

    def on_clear_log(*_):
        cmds.scrollField(scroll_field, edit=True, text="")

    cmds.button(clean_button, edit=True, command=on_clean_button)
    cmds.button(rename_button, edit=True, command=on_rename_duplicates)
    cmds.button(clear_log_button, edit=True, command=on_clear_log)

    cmds.formLayout(
        form,
        edit=True,
        attachForm=[
            (scroll_field, 'top', 10), (scroll_field, 'left', 10), (scroll_field, 'right', 10),
            (clean_button, 'left', 10),
            (rename_button, 'right', 10),
            (clear_log_button, 'left', 10), (clear_log_button, 'right', 10), (clear_log_button, 'bottom', 10)
        ],
        attachControl=[
            (scroll_field, 'bottom', 10, clean_button),
            (clean_button, 'bottom', 5, clear_log_button),
            (rename_button, 'bottom', 5, clear_log_button)
        ],
        attachPosition=[
            (clean_button, 'right', 5, 50),
            (rename_button, 'left', 5, 50)
        ]
    )

    cmds.showWindow(window)
    return window

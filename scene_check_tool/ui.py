"""scene_check_tool.ui

Maya cmds UI for the Scene Cleanup / Check tool.
"""
from __future__ import annotations

from maya import cmds # type: ignore
from . import styles
from .constants import TOOL_AUTHOR, TOOL_DATE, TOOL_VERSION
from .core import clean_scene_with_log


def show_clean_scene_ui():
    window_name = "cleanSceneUI"
    if cmds.window(window_name, exists=True):
        cmds.deleteUI(window_name)

    window = cmds.window(
        window_name,
        title=f"Scene Check Tool {TOOL_VERSION}",
        widthHeight=(420, 950),
        backgroundColor=(0.059, 0.063, 0.071),
        sizeable=False
    )

    def on_clean_button(*_):
        log_text = clean_scene_with_log(rename_duplicates=False)
        cmds.scrollField(scroll_field, edit=True, text=log_text)

    def on_rename_duplicates(*_):
        log_text = clean_scene_with_log(rename_duplicates=True)
        cmds.scrollField(scroll_field, edit=True, text=log_text)
        cmds.select(clear=True)

    def on_clear_log(*_):
        cmds.scrollField(scroll_field, edit=True, text="")

    form = cmds.formLayout()
    title = cmds.text(
        label="Scene Check Tool",
        height=24,
        align="left",
        annotation=f"{TOOL_AUTHOR} | {TOOL_DATE}"
    )
    styles.tag(title, "appName")
    actions_label = cmds.text(
        label="ACTIONS",
        font="smallBoldLabelFont",
        align="left"
    )
    button_row = cmds.formLayout(height=32)
    run_button = cmds.button(
        label="Run Cleanup",
        height=32,
        backgroundColor=(0.349, 0.831, 0.596),
        enableBackground=True,
        command=on_clean_button
    )
    rename_button = cmds.button(
        label="Auto-Rename Duplicated Meshes",
        height=32,
        backgroundColor=(0.369, 0.416, 0.824),
        enableBackground=True,
        command=on_rename_duplicates
    )
    cmds.formLayout(
        button_row,
        edit=True,
        attachForm=[
            (run_button, "top", 0),
            (run_button, "bottom", 0),
            (rename_button, "top", 0),
            (rename_button, "bottom", 0),
        ],
        attachPosition=[
            (run_button, "left", 0, 0),
            (run_button, "right", 4, 50),
            (rename_button, "left", 4, 50),
            (rename_button, "right", 0, 100),
        ]
    )
    cmds.setParent("..")
    log_label = cmds.text(
        label="LOG",
        font="smallBoldLabelFont",
        align="left"
    )
    scroll_field = cmds.scrollField(
        editable=False,
        wordWrap=True,
        backgroundColor=(0.09, 0.094, 0.106),
        enableBackground=True
    )
    clear_log_button = cmds.button(
        label="Clear Log",
        height=28,
        backgroundColor=(0.122, 0.129, 0.149),
        enableBackground=True,
        command=on_clear_log
    )

    cmds.formLayout(
        form,
        edit=True,
        attachForm=[
            (title, "top", 12),
            (title, "left", 12),
            (title, "right", 12),
            (actions_label, "left", 12),
            (actions_label, "right", 12),
            (button_row, "left", 12),
            (button_row, "right", 12),
            (log_label, "left", 12),
            (log_label, "right", 12),
            (scroll_field, "left", 12),
            (scroll_field, "right", 12),
            (clear_log_button, "left", 12),
            (clear_log_button, "right", 12),
            (clear_log_button, "bottom", 16),
        ],
        attachControl=[
            (actions_label, "top", 8, title),
            (button_row, "top", 4, actions_label),
            (log_label, "top", 12, button_row),
            (scroll_field, "top", 4, log_label),
            (scroll_field, "bottom", 8, clear_log_button),
        ]
    )

    cmds.showWindow(window)
    styles.apply(window)
    return window

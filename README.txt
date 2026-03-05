Scene Cleanup / Check Tool (Modular)

This is a modularized version of check_scene_V10.py.

Modules:
- scene_check_tool/constants.py : version, ignore lists
- scene_check_tool/core.py      : cleanup phases + clean_scene_with_log()
- scene_check_tool/ui.py        : cmds UI window
- scene_check_tool/launcher.py  : entrypoint launch()

Single-file launcher:
- SceneCheck_Launcher.py (place next to the package folder)

How to run (recommended):
------------------------
1) Put the folder somewhere on disk, e.g. E:/Tools/SceneCheck/
2) Ensure layout:
   - SceneCheck_Launcher.py
   - scene_check_tool/...
3) Run from Maya via file-path loader and call launch().

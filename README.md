# Scene Check Tool V1.1

Scene Check Tool is a Maya scene-preparation utility for cleaning common scene
issues before review or handoff. It runs an eight-phase pass on the open scene,
covering control defaults, unused shading nodes, external references, display
layers, mesh display settings, timeline values and hidden Outliner objects.

The final phase checks mesh transforms for duplicate short names. 
Use **Auto-Rename Duplicated Meshes** to rename them automatically. 
Each phase and its result is written to the
window's log, so you can review what the tool found and changed.

## Features

- Reset keyable control attributes to their defaults, except controls listed in
  `scene_check_tool/constants.py`.
- Delete unused shading nodes, loaded external references, and empty
  non-default display layers.
- Turn off `displayEdges` on meshes and reset the timeline and animation range
  to 0-30.
- Find and delete objects with `hiddenInOutliner` enabled.
- Find duplicate-named mesh transforms, select them for review, or rename them
  automatically.

## Screenshot

<img src="scene_check_tool/images/SceneSelectToolV1.1.png" alt="Scene Check Tool V1.1 interface" width="360">


## Requirements

- Autodesk Maya with `maya.cmds` and `maya.mel`.
- No third-party Python packages are required.

## Installation

1. Download or extract the project folder.
2. Open Autodesk Maya.
3. Drag `install_scene_check.py` into the Maya viewport.
4. The installer copies the package and launcher into Maya's user scripts
   folder and adds a **Scene Check** button to the selected shelf.
5. Click the shelf button to open the tool.

### Updating

Run the installer again after updating the source files. Restart Maya to load
the updated installed copy and clear cached Python modules.

## Run from the Script Editor

```python
import SceneCheck_Launcher
SceneCheck_Launcher.launch()
```

## Project Structure

```text
scene_check_tool/
    __init__.py
    constants.py
    core.py
    launcher.py
    ui.py
    icons/
        checkSceneIcon.png
    docs/
        UI_COLORS.md

SceneCheck_Launcher.py
    Standalone launcher

install_scene_check.py
    Drag-and-drop installer for Maya

README.md
    Project documentation

LICENSE
    MIT license
```

## Author

[JaimeBM](https://github.com/JBMOL)

## License

[MIT](LICENSE)

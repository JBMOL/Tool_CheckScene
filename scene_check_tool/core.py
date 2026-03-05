"""scene_check_tool.core

Core scene cleanup logic (maya.cmds + maya.mel only).
No UI code here.
"""
from __future__ import annotations

from maya import cmds # type: ignore
from maya import mel # type: ignore
from collections import defaultdict

from .constants import TOOL_VERSION, IGNORE_CONTROLS


def reset_ctrl_attributes(log: list[str]) -> bool:
    log.append("+Phase 1/8:")
    log.append("  -Resetting control attributes...")

    controls_in_scene = cmds.ls("*ctrl*", "*CTRL*", type="transform")
    changed_count = 0

    if not controls_in_scene:
        log.append("   No controls found in the scene.\n")
        return True

    for obj in controls_in_scene:
        if obj in IGNORE_CONTROLS:
            continue

        attrs = cmds.listAttr(obj, keyable=True) or []
        for attr in attrs:
            if not cmds.getAttr(f"{obj}.{attr}", lock=True):
                default = cmds.attributeQuery(attr, node=obj, listDefault=True)
                if default:
                    current = cmds.getAttr(f"{obj}.{attr}")
                    if current != default[0]:
                        cmds.setAttr(f"{obj}.{attr}", default[0])
                        changed_count += 1

    if changed_count:
        log.append(f"   Reset {changed_count} attributes.\n")
        return False
    else:
        log.append("   All attributes already at default.\n")
        return True


def delete_unused_nodes(log: list[str]) -> bool:
    log.append("+Phase 2/8:")
    log.append("  -Deleting unused nodes via HyperShade...")

    before_nodes = set(cmds.ls(type="shadingDependNode"))
    mel.eval('hyperShadePanelMenuCommand("hyperShadePanel1", "deleteUnusedNodes")')
    after_nodes = set(cmds.ls(type="shadingDependNode"))

    deleted_nodes = before_nodes - after_nodes
    if deleted_nodes:
        log.append(f"   Deleted {len(deleted_nodes)} unused nodes.")
    else:
        log.append("   No unused nodes found.")

    log.append("")
    return not bool(deleted_nodes)


def delete_reference_nodes(log: list[str]) -> bool:
    log.append("+Phase 3/8:")
    log.append("  -Searching and deleting unnecessary references...")

    deleted = 0
    file_refs = cmds.ls(type="reference") or []
    for ref_node in file_refs:
        try:
            if not cmds.referenceQuery(ref_node, isLoaded=True):
                continue
            ref_file = cmds.referenceQuery(ref_node, filename=True)
            cmds.file(ref_file, removeReference=True)
            deleted += 1
        except Exception as e:
            log.append(f"   [Warning] Could not delete reference '{ref_node}': {e}")

    if deleted:
        log.append(f"   Deleted {deleted} external references.\n")
        return False

    log.append("   No unnecessary references found.\n")
    return True


def delete_empty_display_layers(log: list[str]) -> bool:
    log.append("+Phase 4/8:")
    log.append("  -Deleting empty display layers...")

    layers = cmds.ls(type='displayLayer') or []
    deleted = 0
    for layer in layers:
        if layer != 'defaultLayer':
            members = cmds.editDisplayLayerMembers(layer, query=True)
            if not members:
                cmds.delete(layer)
                deleted += 1

    if deleted:
        log.append(f"   Deleted {deleted} empty display layers.\n")
        return False
    else:
        log.append("   No empty display layers found.\n")
        return True


def reset_display_edges(log: list[str]) -> bool:
    log.append("+Phase 5/8:")
    log.append("  -Adjusting displayEdges on all meshes...")

    meshes = cmds.ls(type="mesh")
    adjusted = []

    if not meshes:
        log.append("   No meshes found in the scene.")
    else:
        for mesh in meshes:
            if cmds.getAttr(mesh + ".displayEdges") != 0:
                cmds.setAttr(mesh + ".displayEdges", 0)
                adjusted.append(mesh)
        if adjusted:
            log.append(f"   Adjusted {len(adjusted)} meshes.")
        else:
            log.append("   All meshes were already correct.")

    log.append("")
    return not bool(adjusted)


def reset_timeline_settings(log: list[str]) -> bool:
    log.append("+Phase 6/8:")
    log.append("  -Resetting timeline and animation range settings...")

    changes_made = False

    if cmds.playbackOptions(query=True, minTime=True) != 0:
        cmds.playbackOptions(minTime=0)
        changes_made = True
    if cmds.playbackOptions(query=True, maxTime=True) != 30:
        cmds.playbackOptions(maxTime=30)
        changes_made = True

    if cmds.currentTime(query=True) != 0:
        cmds.currentTime(0)
        changes_made = True

    if cmds.playbackOptions(query=True, animationStartTime=True) != 0:
        cmds.playbackOptions(animationStartTime=0)
        changes_made = True
    if cmds.playbackOptions(query=True, animationEndTime=True) != 30:
        cmds.playbackOptions(animationEndTime=30)
        changes_made = True

    if changes_made:
        log.append("   Timeline and animation range reset to 0-30.")
    else:
        log.append("   Timeline and animation range were already correct.")

    log.append("")
    return not changes_made


def find_hidden_in_outliner(log: list[str]) -> bool:
    log.append("+Phase 7/8:")
    log.append("  -Searching for nodes with 'hiddenInOutliner' enabled...")

    hidden_objects = []
    all_objects = cmds.ls(dag=True, long=True)

    for obj in all_objects:
        if cmds.attributeQuery("hiddenInOutliner", node=obj, exists=True):
            if cmds.getAttr(f"{obj}.hiddenInOutliner"):
                hidden_objects.append(obj)

    if hidden_objects:
        log.append("   Hidden objects found:")
        for obj in hidden_objects:
            log.append(f"    - {obj}")
        cmds.delete(hidden_objects)
        log.append(f"   Deleted {len(hidden_objects)} hidden Outliner objects.\n")
        return False

    log.append("   No hidden objects found.\n")
    return True


def detect_duplicate_meshes(log: list[str], rename_duplicates: bool = False):
    log.append("+Phase 8/8:")
    log.append("  -Searching for meshes with duplicate names...")

    all_transforms = cmds.listRelatives(cmds.ls(type='mesh', long=True), parent=True, fullPath=True) or []
    original_paths = {"|" + cmds.ls(transform, shortNames=True)[0]: transform for transform in all_transforms}
    normalized_transforms = list(original_paths.keys())

    name_dict = defaultdict(list)
    for transform in normalized_transforms:
        short_name = transform.split("|")[-1]
        name_dict[short_name].append(transform)

    duplicates = {name: paths for name, paths in name_dict.items() if len(paths) > 1}

    if duplicates:
        duplicated_nodes = []
        for name, paths in duplicates.items():
            for i, path in enumerate(paths):
                if cmds.objExists(path):
                    duplicated_nodes.append(path)
                    if rename_duplicates and i > 0:
                        new_name = f"{name}_{i:02d}"
                        try:
                            new_name = cmds.rename(path, new_name)
                            log.append(f"   Renamed: {name} --> {new_name}")
                        except Exception:
                            log.append(f"   Error renaming {path} to {new_name}")

        if duplicated_nodes:
            if not rename_duplicates:
                cmds.select(duplicated_nodes, replace=True)
                log.append(f"   Found and selected {len(duplicated_nodes)} duplicated meshes.")
                log.append("   Waiting to be renamed...\n")
                return "pending"
            else:
                log.append(f"   Renamed {len(duplicated_nodes)-1} duplicated meshes.\n")
                return "fixed"

    log.append("   No duplicated meshes found.\n")
    return "clean"


def clean_scene_with_log(rename_duplicates: bool = False) -> str:
    log: list[str] = []
    log.append(f"====== STARTING SCENE CLEANUP (V{TOOL_VERSION}) ======\n")

    ctrls_ok = reset_ctrl_attributes(log)
    unused_ok = delete_unused_nodes(log)
    refs_ok = delete_reference_nodes(log)
    display_layers_ok = delete_empty_display_layers(log)
    edges_ok = reset_display_edges(log)
    timeline_ok = reset_timeline_settings(log)
    hidden_ok = find_hidden_in_outliner(log)
    duplicates_status = detect_duplicate_meshes(log, rename_duplicates=rename_duplicates)

    all_ok = all([
        ctrls_ok, unused_ok, refs_ok, display_layers_ok,
        edges_ok, timeline_ok, hidden_ok,
        duplicates_status == "clean"
    ])

    if all_ok:
        log.append("\n===== Scene clean and error-free =====\n")
    else:
        log.append("\n===== Issues were found and resolved in the scene =====\n")

    summary = {
        "Reset Attributes": not ctrls_ok,
        "Deleted Unused Nodes": not unused_ok,
        "Deleted References": not refs_ok,
        "Deleted Empty Display Layers": not display_layers_ok,
        "Reset Display Edges": not edges_ok,
        "Reset Timeline": not timeline_ok,
        "Deleted Hidden Objects": not hidden_ok,
        "Handled Duplicate Meshes": duplicates_status == "fixed",
        "Pending actions for Duplicates": duplicates_status == "pending"
    }

    log.append("===== SCENE CLEANUP COMPLETE =====\n")

    actions_done = [action for action, changed in summary.items() if changed]
    if actions_done:
        log.append("===== SUMMARY OF ACTIONS =====")
        log.append(f"   +Total actions: {len(actions_done)}\n")
        for action in actions_done:
            log.append(f"   -{action}")

    return "\n".join(log)

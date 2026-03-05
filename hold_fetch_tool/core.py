"""hold_fetch_tool.core

Core hold/fetch operations (maya.cmds only).
No UI code here.
"""
from __future__ import annotations

import os
from maya import cmds # type: ignore

TEMP_FILENAME = "HoldSaveTemp.mb"


def _validate_folder(folder_path: str) -> bool:
    if not folder_path:
        cmds.warning("Please specify a save path.")
        return False
    if not os.path.exists(folder_path):
        try:
            os.makedirs(folder_path)
        except Exception as e:
            cmds.warning(f"Could not create folder: {folder_path} ({e})")
            return False
    return True


def hold_selected(folder_path: str) -> str | None:
    """Export current selection as a temporary Maya Binary file into folder_path."""
    if not _validate_folder(folder_path):
        return None

    selection = cmds.ls(selection=True)
    if not selection:
        cmds.warning("No object selected.")
        return None

    temp_filepath = os.path.join(folder_path, TEMP_FILENAME)

    cmds.select(selection, replace=True)
    cmds.file(temp_filepath, force=True, options="v=0", typ="mayaBinary", es=True)
    print("Saved file to:", temp_filepath)
    return temp_filepath


def fetch_into_scene(folder_path: str) -> str | None:
    """Import the temporary file from folder_path into the current scene."""
    if not _validate_folder(folder_path):
        return None

    temp_filepath = os.path.join(folder_path, TEMP_FILENAME)
    if not os.path.exists(temp_filepath):
        cmds.warning("Temporary file not found. Use Hold first.")
        return None

    cmds.file(temp_filepath, i=True, ignoreVersion=True, ra=True, mergeNamespacesOnClash=False, namespace=":")
    print("Loaded file from:", temp_filepath)
    return temp_filepath

"""
hold_fetch_tool.ui

Maya cmds UI for Hold & Fetch.
"""
from __future__ import annotations

from maya import cmds  # type: ignore

from .constants import TOOL_VERSION, TOOL_DATE, TOOL_AUTHOR, WINDOW_NAME, TOOL_NAME
from .paths import default_holdfetch_dir, ensure_dir
from . import core


def _toggle_path_lock(save_path_field: str, browse_button: str, lock_checkbox: str, *_):
    """Lock/unlock BOTH the path field and the browse button."""
    locked = cmds.checkBox(lock_checkbox, query=True, value=True)
    cmds.textField(save_path_field, edit=True, editable=not locked)
    cmds.button(browse_button, edit=True, enable=not locked)


def _browse_folder(save_path_field: str, *_):
    # Maya returns a list of selected folders (or None)
    result = cmds.fileDialog2(dialogStyle=2, fileMode=3, caption="Select Hold/Fetch Folder")
    if result and result[0]:
        cmds.textField(save_path_field, edit=True, text=result[0])


def _on_hold(save_path_field: str, *_):
    folder_path = cmds.textField(save_path_field, query=True, text=True)
    core.hold_selected(folder_path)


def _on_fetch(save_path_field: str, *_):
    folder_path = cmds.textField(save_path_field, query=True, text=True)
    core.fetch_into_scene(folder_path)


def show_ui():
    # Force Maya to forget previous size/position and close any existing instance
    if cmds.window(WINDOW_NAME, exists=True):
        cmds.deleteUI(WINDOW_NAME)
    if cmds.windowPref(WINDOW_NAME, exists=True):
        cmds.windowPref(WINDOW_NAME, remove=True)

    cmds.refresh()

    win = cmds.window(
        WINDOW_NAME,
        title=f"Hold & Fetch v{TOOL_VERSION}",
        sizeable=False
    )
    # Force size after creation (Maya windowPref can override initial widthHeight)
    cmds.window(win, edit=True, widthHeight=(280, 117))

    cmds.columnLayout(adj=True, parent=win)

    cmds.separator(style="in", height=10)

    # Header row
    cmds.rowLayout(numberOfColumns=3, adjustableColumn=2, columnWidth=[(1, 57), (2, 60), (3, 80)])
    cmds.text(label="")
    cmds.text(
        label=f"~{TOOL_NAME}~",
        annotation=f"{TOOL_AUTHOR} | {TOOL_DATE}"
    )
    lock_checkbox = cmds.checkBox(label="Lock", value=True)
    cmds.setParent("..")

    cmds.separator(style="in", height=10)

    # Buttons row (make both buttons identical)
    cmds.rowLayout(numberOfColumns=2, columnWidth2=(140, 140))
    hold_btn = cmds.button(label="Hold", width=140, height=25, command=lambda *_: _on_hold(save_path_field))
    fetch_btn = cmds.button(label="Fetch", width=140, height=25, command=lambda *_: _on_fetch(save_path_field))
    cmds.setParent("..")

    cmds.separator(style="in", height=10)

    # Path row with Browse button (expandable textfield)
    cmds.rowLayout(
        numberOfColumns=3,
        adjustableColumn=2,
        columnWidth=[(1, 70), (3, 40)],
        columnAlign=[(1, "left"), (2, "left"), (3, "right")]
    )

    cmds.text(label="HoldPath:")

    default_path = ensure_dir(default_holdfetch_dir())
    save_path_field = cmds.textField(text=default_path, editable=False)

    browse_button = cmds.button(
        label="...",
        width=40,
        command=lambda *_: _browse_folder(save_path_field)
    )
    cmds.setParent("..")

    # Lock behavior affects BOTH the textField and the browse button
    cmds.checkBox(
        lock_checkbox,
        edit=True,
        changeCommand=lambda *_: _toggle_path_lock(save_path_field, browse_button, lock_checkbox)
    )
    # Apply initial lock state
    _toggle_path_lock(save_path_field, browse_button, lock_checkbox)

    cmds.separator(style="in", height=10)
    cmds.showWindow(win)
    return win
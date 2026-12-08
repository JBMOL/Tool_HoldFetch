"""
hold_fetch_tool.ui

Maya cmds UI for Hold & Fetch.
"""
from __future__ import annotations

from maya import cmds  # type: ignore
from maya import OpenMayaUI

try:
    from PySide6 import QtWidgets
    from shiboken6 import wrapInstance
except ImportError:
    from PySide2 import QtWidgets
    from shiboken2 import wrapInstance

from .constants import TOOL_VERSION, TOOL_DATE, TOOL_AUTHOR, WINDOW_NAME, TOOL_NAME
from .paths import default_holdfetch_dir, ensure_dir
from . import core


STYLE = """
QWidget { background-color: #0F1012; color: #F7F8F8; font-size: 11px; font-weight: 400; }
QLabel#appName { font-size: 14px; font-weight: 700; }
QLabel#sectionLabel { color: #8A8F98; font-size: 9px; font-weight: 600; }
QPushButton { background-color: #1F2126; border: 1px solid #2C2E34; border-radius: 6px; padding: 0px 8px; }
QPushButton:hover { background-color: #26282D; }
QPushButton:focus, QPushButton:pressed { border: 2px solid #828FFF; }
QPushButton#accent { background-color: #5E6AD2; color: #FFFFFF; font-weight: 600; border: none; }
QPushButton#accent:hover { background-color: #4F5BC0; }
QPushButton#confirm { background-color: #59D498; color: #0B0C0E; font-weight: 600; border: none; }
QPushButton#confirm:hover { background-color: #6BDDA8; }
QPushButton#accent:focus, QPushButton#accent:pressed,
QPushButton#confirm:focus, QPushButton#confirm:pressed { border: 2px solid #828FFF; }
QLineEdit { background-color: #17181B; border: 1px solid #2C2E34; border-radius: 6px; padding: 0px 8px; }
QLineEdit:focus { border: 2px solid #828FFF; }
QPushButton:disabled { background-color: #17181B; color: #5A5E66; border: none; }
"""


def _widget(control: str, *, window: bool = False):
    pointer = (
        OpenMayaUI.MQtUtil.findWindow(control)
        if window else OpenMayaUI.MQtUtil.findControl(control)
    )
    if not pointer:
        raise RuntimeError(f"Could not find Maya UI control: {control}")
    return wrapInstance(int(pointer), QtWidgets.QWidget)


def _tag(control: str, role: str):
    _widget(control).setObjectName(role)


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
    if cmds.window(WINDOW_NAME, exists=True):
        cmds.deleteUI(WINDOW_NAME)
    if cmds.windowPref(WINDOW_NAME, exists=True):
        cmds.windowPref(WINDOW_NAME, remove=True)
    cmds.refresh()

    default_path = default_holdfetch_dir()
    path_locked = True
    try:
        ensure_dir(default_path)
    except OSError as error:
        path_locked = False
        cmds.warning(
            f"Could not create default Hold/Fetch folder: {default_path} ({error}). "
            "Choose another folder."
        )

    win = cmds.window(
        WINDOW_NAME,
        title=f"Hold & Fetch V{TOOL_VERSION}",
        sizeable=False,
    )
    cmds.window(win, edit=True, widthHeight=(360, 184))

    root = cmds.columnLayout(
        adjustableColumn=True,
        rowSpacing=0,
        columnAttach=("both", 12),
        parent=win,
    )

    cmds.separator(style="none", height=12)

    cmds.rowLayout(
        numberOfColumns=2,
        adjustableColumn=1,
        columnWidth=[(2, 70)],
        columnAlign=[(1, "left"), (2, "right")],
        parent=root,
    )
    _tag(cmds.text(
        label=TOOL_NAME,
        annotation=f"{TOOL_AUTHOR} | {TOOL_DATE}",
        height=24,
        align="left",
    ), "appName")
    lock_checkbox = cmds.checkBox(
        label="Lock path",
        value=path_locked,
        height=24,
    )
    cmds.setParent("..")

    cmds.separator(style="none", height=12)

    cmds.columnLayout(adjustableColumn=True, rowSpacing=4, parent=root)
    _tag(cmds.text(
        label="ACTIONS",
        height=12,
        align="left",
    ), "sectionLabel")
    cmds.rowLayout(
        numberOfColumns=2,
        columnWidth2=(166, 166),
        columnAttach=[(1, "both", 0), (2, "both", 0)],
        generalSpacing=4,
    )
    _tag(cmds.button(
        label="Hold",
        height=30,
        command=lambda *_: _on_hold(save_path_field),
    ), "accent")
    _tag(cmds.button(
        label="Fetch",
        height=30,
        command=lambda *_: _on_fetch(save_path_field),
    ), "confirm")
    cmds.setParent("..")
    cmds.setParent("..")

    cmds.separator(style="none", height=12)

    cmds.columnLayout(adjustableColumn=True, rowSpacing=4, parent=root)
    _tag(cmds.text(
        label="SAVE LOCATION",
        height=12,
        align="left",
    ), "sectionLabel")
    cmds.rowLayout(
        numberOfColumns=3,
        adjustableColumn=2,
        columnWidth=[(1, 68), (3, 36)],
        columnAlign=[(1, "left"), (2, "left"), (3, "right")],
        generalSpacing=8,
    )

    cmds.text(label="Hold path")

    save_path_field = cmds.textField(
        text=default_path,
        editable=False,
        height=28,
    )

    browse_button = cmds.button(
        label="...",
        width=36,
        height=28,
        command=lambda *_: _browse_folder(save_path_field)
    )
    cmds.setParent("..")
    cmds.setParent("..")

    cmds.checkBox(
        lock_checkbox,
        edit=True,
        changeCommand=lambda *_: _toggle_path_lock(save_path_field, browse_button, lock_checkbox)
    )
    _toggle_path_lock(save_path_field, browse_button, lock_checkbox)

    cmds.separator(style="none", height=16)
    _widget(win, window=True).setStyleSheet(STYLE)
    cmds.showWindow(win)
    return win
import os
import shutil
import maya.cmds as cmds
import maya.mel as mel

from hold_fetch_tool.constants import TOOL_NAME, TOOL_VERSION, TOOL_AUTHOR

def install():
    user_scripts = cmds.internalVar(userScriptDir=True)
    current_dir = os.path.dirname(os.path.abspath(__file__))

    source_tool_dir = os.path.join(current_dir, "hold_fetch_tool")
    destination_tool_dir = os.path.join(user_scripts, "hold_fetch_tool")

    source_launcher = os.path.join(current_dir, "HoldFetch_Launcher.py")
    destination_launcher = os.path.join(user_scripts, "HoldFetch_Launcher.py")

    if not os.path.exists(source_tool_dir):
        raise RuntimeError("The 'hold_fetch_tool' folder was not found.")

    if not os.path.exists(source_launcher):
        raise RuntimeError("'HoldFetch_Launcher.py' was not found.")

    if os.path.exists(destination_tool_dir):
        shutil.rmtree(destination_tool_dir)

    shutil.copytree(source_tool_dir, destination_tool_dir)
    shutil.copy2(source_launcher, destination_launcher)


def create_shelf_button():
    top_shelf = mel.eval("$tmpVar=$gShelfTopLevel")
    current_shelf = cmds.tabLayout(top_shelf, query=True, selectTab=True)

    icon_path = os.path.join(
        cmds.internalVar(userScriptDir=True),
        "hold_fetch_tool",
        "icons",
        "holdfetch_icon.png"
    )

    cmds.shelfButton(
        parent=current_shelf,
        command="import HoldFetch_Launcher; HoldFetch_Launcher.run()",
        annotation="Launch HoldFetch",
        label="HoldFetch",
        image1=icon_path,
        sourceType="Python",
        backgroundColor=(0.628, 1.0, 0.628),
        enableBackground=True
    )


def onMayaDroppedPythonFile(*args):
    install()
    create_shelf_button()

    cmds.confirmDialog(
        title=f"{TOOL_NAME} Installed",
        message=(
            f"{TOOL_NAME} v{TOOL_VERSION} has been installed successfully.\n\n"
            "A shelf button has been created for quick access.\n\n"
            f"Author: {TOOL_AUTHOR}"
        ),
        button=["OK"]
    )
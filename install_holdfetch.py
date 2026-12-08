import importlib
import os
import shutil
import sys
import tempfile
import maya.cmds as cmds
import maya.mel as mel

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

    staging_dir = tempfile.mkdtemp(prefix="holdfetch_install_", dir=user_scripts)
    staged_tool_dir = os.path.join(staging_dir, "hold_fetch_tool")
    staged_launcher = os.path.join(staging_dir, "HoldFetch_Launcher.py")
    backup_tool_dir = os.path.join(staging_dir, "previous_hold_fetch_tool")
    backup_launcher = os.path.join(staging_dir, "previous_HoldFetch_Launcher.py")
    cleanup_staging = True

    try:
        shutil.copytree(source_tool_dir, staged_tool_dir)
        shutil.copy2(source_launcher, staged_launcher)

        tool_backed_up = False
        launcher_backed_up = False
        tool_installed = False
        launcher_installed = False
        try:
            if os.path.exists(destination_tool_dir):
                os.replace(destination_tool_dir, backup_tool_dir)
                tool_backed_up = True
            if os.path.exists(destination_launcher):
                os.replace(destination_launcher, backup_launcher)
                launcher_backed_up = True

            os.replace(staged_tool_dir, destination_tool_dir)
            tool_installed = True
            os.replace(staged_launcher, destination_launcher)
            launcher_installed = True
        except Exception:
            try:
                if launcher_installed:
                    os.remove(destination_launcher)
                if tool_installed:
                    shutil.rmtree(destination_tool_dir)
                if launcher_backed_up:
                    os.replace(backup_launcher, destination_launcher)
                if tool_backed_up:
                    os.replace(backup_tool_dir, destination_tool_dir)
            except Exception as rollback_error:
                cleanup_staging = False
                raise RuntimeError(
                    f"Installation rollback failed. Backups were kept at: {staging_dir}"
                ) from rollback_error
            raise
    finally:
        if cleanup_staging:
            shutil.rmtree(staging_dir)

    for module_name in tuple(sys.modules):
        if (
            module_name == "HoldFetch_Launcher"
            or module_name == "hold_fetch_tool"
            or module_name.startswith("hold_fetch_tool.")
        ):
            del sys.modules[module_name]
    importlib.invalidate_caches()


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
    try:
        install()
        from hold_fetch_tool.constants import TOOL_NAME, TOOL_VERSION, TOOL_AUTHOR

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
    finally:
        if __name__ != "__main__":
            sys.modules.pop(__name__, None)
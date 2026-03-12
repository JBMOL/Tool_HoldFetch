import sys
import os
import importlib
import maya.cmds as cmds

def run():
    scripts_dir = cmds.internalVar(userScriptDir=True)

    if scripts_dir not in sys.path:
        sys.path.append(scripts_dir)

    tool_dir = os.path.join(scripts_dir, "hold_fetch_tool")
    if tool_dir not in sys.path:
        sys.path.append(tool_dir)

    import hold_fetch_tool.launcher as launcher
    importlib.reload(launcher)
    launcher.launch()
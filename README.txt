Hold & Fetch (Modular)

Changes vs original:
- Default HoldPath is now computed automatically per-user:
  Desktop/TEMP/HoldFetch (created if missing)
- Added a '...' Browse button to choose a different folder via fileDialog2

Modules:
- hold_fetch_tool/paths.py     : desktop detection + default path + mkdir
- hold_fetch_tool/core.py      : hold/fetch logic
- hold_fetch_tool/ui.py        : Maya cmds window
- hold_fetch_tool/launcher.py  : entrypoint

Single-file launcher:
- HoldFetch_Launcher.py

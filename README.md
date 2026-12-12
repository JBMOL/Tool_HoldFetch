# Hold & Fetch

**Maya Utility Tool**  
**Version 1.4**

Hold & Fetch is a simple Maya utility that lets users temporarily store selected objects and quickly fetch them back into the scene.
It uses a temporary file saved by default on the user's PC and provides a minimal UI.

## Author

- **JaimeBM**
- https://github.com/JBMOL

## Features

- Quickly store and retrieve object states using Hold / Fetch.
- Default Hold path automatically created per user.
- Custom Hold directory can be selected using the Browse button.
- Simple and lightweight Maya UI.
- Modular architecture for easier maintenance.

## Default Hold Location

By default the tool creates a folder at:

Desktop/TEMP/HoldFetch

If the folder does not exist it will be created automatically.

You can also choose a different location using the **...** Browse button.

## Module Structure

```text
hold_fetch_tool/
    paths.py      - Desktop detection and default path creation
    core.py       - Hold / Fetch logic
    ui.py         - Maya UI
    launcher.py   - Tool entry point

HoldFetch_Launcher.py
    Standalone launcher for running the tool
```

## Installation

1. Open Maya
2. Drag "install_holdfetch.py" into the Maya viewport
3. A shelf button will be created automatically

If updating from an earlier version, restart Maya before reinstalling so Maya does not reuse a previously loaded installer.

## Running the Tool

Click the HoldFetch shelf button

Or run in the Script Editor:

```python
import HoldFetch_Launcher
HoldFetch_Launcher.run()
```

## Compatibility

Tested with:
Autodesk Maya 2026


## License

See LICENSE file included in this package.
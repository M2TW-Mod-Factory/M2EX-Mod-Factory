# Belotool

> [!Warning]
> You must have Python 3.10+ installed

> [!Note]
> This tool is cross-compatible (windows, max, linux)and doesn't require any additionnal install except python

Clone or download the repo in the mods folder, the same as americas, crusades, etc... (folder should stay named "belotool")

The tool will give you minimal info in the console, a full log will be created in the "results" folder (even if you don't have one the tool will create it for you)



## Usage

> [!Note]
> on linux/macOS you must first make `launch.sh` executable

To launch :
- open a terminal and run `main.py`
- or use `launch.bat` on windows
- or use `launch.sh` on linux/macOS

Then follow the instructions on the console : this is a simple command line tool. It will ask you to choose a mod folder first, then a tool to apply to it.

## Logging

There is five log levels: 
1. INFO: Used for general information that don't necesssarily need fixing. Logs to file only.
2. WARN: Used for important issues that don't cause crashes. Logs to file only.
3. ERROR: Used for issues that will certainly crash the game. Logs to file only.
4. CRITICAL: Used for tool error messages. Logs to both console and file.
5. ALWAYS: Used for tool messages (loading, launching, etc.). Logs to both console and file.

## Tools

### Battle models textures and meshes checker
> [!Warning]
> Your modeldb must be formatted in the same way as for IWTE

Checks textures and meshes listed in `data/unit_models/battle_models.modeldb` against files in `data/unit_models` (I will soon add vanilla textures support). Reports any missing files.

This tool is case-insensitive and handles whitespaces in file names.

### Event checker
Checks historic events, disasters, etc. for text and picture.
Assumes unique event names regardless of case (e.g., testEvent and TestEvent are treated as different events).

Also checks for unused .tga files in data/ui/*/eventpics folders.

### Map and binary cleaner
Removes .strings.bin files in `data/text` (except battle.txt, shared.txt, strat.txt, and tooltips.txt) and all .rwm files in `data/world/maps`.

### Quotes checker
Checks for quotes integrity, and optionaly for the presence of translations
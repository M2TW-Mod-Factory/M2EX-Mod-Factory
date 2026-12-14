# Native imports
import os
import sys
import traceback
from pathlib import Path

# helpers imports
import helpers.colors as colors
import helpers.logging as log
from .helpers.funcs import clear_console_lines

# tools imports
import tools.map_and_bin_cleaner as cleaner
# import tools.settlements_coordinates as sett_coords
import tools.quotes as quotes
import tools.battle_models_texture_meshes_checker as battle_models_checker
import tools.event_checker as event_checker
import tools.loading_screens as loading_screens

log.always(f'launched belotool')

# Define available tools
TOOLS = [
    ("Battle models textures and meshes checker", battle_models_checker.main),
    ("Event checker", event_checker.main),
    ("Map and binary cleaner", cleaner.main),
    ("Quotes checker", quotes.main),
    #("Loading screens checker", loading_screens.main)
]

# ensure results folder exists
results_path = Path(__file__).parent / 'results'
results_path.mkdir(exist_ok=True)

# check if tool is in the right place
tool_directory = Path(__file__).parent
if tool_directory.name != 'belotool':
    log.crit('the tool folder should be named "belotool"')
    sys.exit(1)
if tool_directory.parent.name != 'mods':
    log.crit('"belotool" folder should be in the "mods" folder')
    sys.exit(1)

# ensures we are in the right path
os.chdir(tool_directory)

# list mods, ask user to choose one, set it as base folder
available_mods = [mod_path for mod_path in tool_directory.parent.iterdir() if mod_path.name != 'belotool' and mod_path.is_dir()]
print(colors.blue+'found mods : '+colors.end)
print('\t[e] Exit')
for index, mod_path in enumerate(available_mods):
    print(f'\t[{index+1}] {mod_path.name}')

mod_selection = input(colors.blue+'input the number of the mod you want to select : '+colors.end)
if mod_selection.lower() == 'e' : sys.exit(0)
try:
    mod_index = int(mod_selection)-1
    selected_mod = available_mods[mod_index]
except (ValueError, IndexError):
    log.crit('Invalid mod selection!')
    sys.exit(1)

clear_console_lines(num_lines=len(available_mods)+2)
log.always(f'selected mod folder : {selected_mod.name}')

show_tools = True
while show_tools:
    print(colors.blue + 'Available tools:' + colors.end)
    print('\t[e] Exit')
    for index, (name, _) in enumerate(TOOLS) : print(f'\t[{index+1}] {name}')
    tool_selection = input(colors.blue + 'Choose tool number: ' + colors.end)
    if tool_selection.lower() == 'e' : sys.exit(0)
    try:
        tool_number = int(tool_selection)-1
        if 0 <= tool_number < len(TOOLS):
            tool_name, tool_func = TOOLS[tool_number]
            clear_console_lines(len(TOOLS)+3)
            log.always(f'Starting {tool_name}...')
            try:
                os.chdir(tool_directory)
                tool_func(selected_mod/'data')
                log.always(f"{tool_name} finished.")
            except Exception as e:
                error_traceback = traceback.format_exc()
                log.crit(f"\nError running {tool_name}: {e}")
                log.crit(f"\nDetailed error information:")
                log.crit(error_traceback)
                log.crit(f"Error in {tool_name}: {e}")
                log.crit(f"Traceback: {error_traceback}")
        else : print(colors.red + 'Invalid tool number' + colors.end)
    except ValueError : print(colors.red + 'Please enter a valid number' + colors.end)

input('Press Enter to exit')

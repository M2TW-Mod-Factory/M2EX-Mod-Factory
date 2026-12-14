from pathlib import Path
from ..helpers.funcs import list_all_files
from ..helpers import logging as log


def main (datafolder: Path) : 
    screenfolder = datafolder / 'loading_screen'
    loading_screens = list_all_files(screenfolder)
    index_list = []
    for file in loading_screens : 
        filename = file.name.lower()
        if 'loading_screen' in filename:
            index_list.append(int(filename[15:-4]))
    index_list.sort()
    
    # Check for missing indices
    max_index = max(index_list)
    missing_indices = [i for i in range(1, max_index + 1) if i not in index_list]
    for index in missing_indices : log.error(f'Missing loading_screen_{index}.tga')    
    log.output_and_reset()
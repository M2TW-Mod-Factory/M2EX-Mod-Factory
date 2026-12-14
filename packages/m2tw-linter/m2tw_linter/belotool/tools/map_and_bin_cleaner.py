from pathlib import Path
from typing import List
from ..helpers import logging as log 

def main(datafolder: str) -> None:
    """Removes .strings.bin files from data/text (except battle, shared, strat, tooltips) and .rwm map files from data/world/maps folder."""
    todelete: List[str] = []
    maps_path = Path(datafolder) / "world" / "maps"
    text_path = Path(datafolder) / "text"

    # Protected text files that shouldn't be deleted
    protected = {'battle.txt', 'shared.txt', 'strat.txt', 'tooltips.txt'}

    try:
        # Find bin text files to delete
        for path in text_path.glob("*.strings.bin"):
            if path.name not in protected :
                todelete.append(path)

        # Find map files to delete (only in data/world/maps)
        if maps_path.exists():
            for path in maps_path.rglob("*.rwm"):
                todelete.append(path)
        else:
            log.crit(f"Maps directory not found: {maps_path}")

        # Delete files
        if not todelete:
            log.always('No files to delete')
            return

        for path in todelete:
            name = Path(path).relative_to(datafolder)
            log.always(f'Deleting file: {name}')
            try:
                path.unlink()
            except OSError as e:
                log.crit(f'Failed to delete {name}: {e}')

    except Exception as e:
        log.crit(f'An error occurred: {e}')

import os
import sys
from pathlib import Path
import importlib.metadata
from ..helpers import colors as colors
from ..helpers import logging as log
def check_pillow_installation():
    """Check and install Pillow if not present."""
    log.info('Checking for required module (PIL)')
    try:
        importlib.metadata.distribution('pillow')
        log.info('Pillow is already installed')
        return True
    except importlib.metadata.PackageNotFoundError:
        log.warn('PIL is not installed, attempting automatic setup')
        try:
            import subprocess
            python_cmd = 'py' if os.name == 'nt' else 'python'
            subprocess.run([python_cmd, '-m', 'ensurepip', '--upgrade'], check=True)
            subprocess.run([python_cmd, '-m', 'pip', 'install', '--upgrade', 'Pillow'], check=True)
            return True
        except Exception as e:
            log.error(f'Failed to install Pillow: {e}')
            log.error('Please install manually: https://pillow.readthedocs.io/en/stable/installation/basic-installation.html')
            return False

def get_map_files(datafolder: str) -> list[Path]:
    """Recursively search for map_regions.tga files in the mod's maps directory.
    
    Args:
        datafolder: Path to the mod's data directory
        
    Returns:
        List of Paths to map_regions.tga files
    """
    maps_dir = Path(datafolder) / 'world' / 'maps'
    if not maps_dir.exists():
        log.error(f'Maps directory not found: {maps_dir}')
        sys.exit(1)
        
    # Recursively search for map_regions.tga
    map_files = list(maps_dir.rglob('map_regions.tga'))
    
    if not map_files:
        log.error(f'Could not find map_regions.tga in {maps_dir} or its subdirectories')
        sys.exit(1)
    
    if len(map_files) > 1:
        print(colors.blue + '\nFound multiple map files:' + colors.end)
        print('\t[a] Process all files')
        for i, path in enumerate(map_files):
            print(f'\t[{i}] {path.relative_to(maps_dir)}')
        
        while True:
            try:
                choice = input(colors.blue + 'Enter the number of the map file to use (or "a" for all): ' + colors.end)
                if choice.lower() == 'a':
                    return map_files
                map_path = map_files[int(choice)]
                return [map_path]
            except (ValueError, IndexError):
                print(colors.red + 'Please enter a valid number or "a"' + colors.end)
    else:
        return map_files

def process_map_coordinates(img_path: Path, output_path: Path):
    """Process the map and extract settlement coordinates."""
    try:
        from PIL import Image
    except ImportError:
        log.error('Failed to import PIL module')
        sys.exit(1)

    with Image.open(img_path) as img:
        width, height = img.size
        log.info(f'Map size: {width}x{height}')
        
        map_name = img_path.parent.name
        
        if not output_path.exists():
            with output_path.open('w') as result:
                result.write("map name,settlement number,x coordinate,y coordinate\n")
        
        with output_path.open('a') as result:
            log.info('Exporting settlement coordinates')
            
            settlement_count = 0
            for x in range(width):
                for y in range(height):
                    color = img.getpixel((x, y))
                    if (color[0], color[1], color[2]) == (0, 0, 0):
                        settlement_count += 1
                        coord_y = height - 1 - y
                        result.write(f"{map_name},{settlement_count},{x},{coord_y}\n")
                        log.info(f"Settlement {settlement_count} at x:{x}, y:{coord_y}")
            
            log.info(f'Found {settlement_count} settlements')

def ensure_results_folder() -> Path:
    """Create results folder if it doesn't exist and return its path."""
    results_dir = Path(__file__).parent.parent / 'results'
    results_dir.mkdir(exist_ok=True)
    return results_dir

def main(datafolder:Path):
    """Main function to process settlement coordinates from map."""
    try:
        if not check_pillow_installation():
            sys.exit(1)
            
        map_files = get_map_files(datafolder)
        results_dir = ensure_results_folder()
        
        output_file = results_dir / 'settlements_coordinates.csv'
        
        for map_file in map_files:
            log.info(f'Processing map: {map_file.relative_to(Path(datafolder))}')
            process_map_coordinates(map_file, output_file)
            
        log.info('Settlement coordinate extraction completed')
        log.info(f'Results saved in: {output_file}')
        
    except Exception as e:
        log.error(f'An error occurred: {e}')
        sys.exit(1)

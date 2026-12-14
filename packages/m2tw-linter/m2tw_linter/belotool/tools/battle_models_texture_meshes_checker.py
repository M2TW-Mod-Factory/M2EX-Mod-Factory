from ..helpers.funcs import list_all_files, print_progress, count_file_lines, strip_path_before, try_open
from ..helpers import logging as log
from pathlib import Path

def main(mod_data_path):
    # Initialize sets for tracking
    missing_paths = set()
    vanilla_models = set()

    with try_open(Path('./data/vanilla_battle_models.txt')) as file:
        for line in file:
            vanilla_models.add(str(Path('data/unit_models').joinpath(line.strip().lower())))

    found_files = [str(strip_path_before(file)).lower() for file in list_all_files(mod_data_path / 'unit_models')]
    total_lines = count_file_lines(file_path=mod_data_path / 'unit_models' / 'battle_models.modeldb')
    log.always('NOTE: missing textures (or meshes) are only reported once per texture (or mesh)\n          So every report here is a different problem to fix ;)\n')

    # Process the file with progress bar
    # TODO classify logs better : missing mesh is warning, missing texture is error
    with try_open(mod_data_path / 'unit_models' / 'battle_models.modeldb') as modeldb:
        for num, line in enumerate(iterable=modeldb, start=1):
            tokens = line.split()
            if len(tokens) > 1:
                # If last token is a number, exclude it from the path
                last_token = tokens[-1]
                path_tokens = tokens[1:-1] if last_token.isdigit() else tokens[1:]
                pathNames = ' '.join(path_tokens).split('/')

                if len(pathNames) > 0:
                    if pathNames[0].lower() == 'unit_models':
                        path = Path(*pathNames[1:])
                        full_path = str(Path('data/unit_models').joinpath(path)).lower()

                        if full_path not in found_files and full_path not in vanilla_models and full_path not in missing_paths:
                            missing_paths.add(full_path)
                            log.error(f"File not found (line {num}): {full_path}")

            print_progress(num, total_lines, len(missing_paths))
        print('\n')
        log.output_and_reset()

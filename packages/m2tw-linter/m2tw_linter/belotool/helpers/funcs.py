import sys
from pathlib import Path
from . import colors as colors
from . import logging as log

def clean_line(line:str, comment_symbol=';') :
    '''
        Remove starting and trailing whitespace and remove comments
        Returns the cleaned line as string (empty string if line empty or only comments)
    '''
    line = line.strip()
    comment_index = line.find(comment_symbol)
    if comment_index == -1:
        return line
    return line[:comment_index].strip() if comment_index > 0 else ''

def list_all_files(path:Path) :
    '''list all files found recursively in a folder'''
    return [file for file in path.rglob('*') if file.is_file]


def strip_path_before(path:Path, string='data') :
    '''return a path starting at the provided string'''
    parts = path.parts
    try: 
        index = parts.index(string)
        return Path(*parts[index:])
    except ValueError :
        log.warn(f'could not find expected string {string} in path {str(path)}')
        return path

def print_progress(current:int, total:int, log_count:int, prefix='Progress:', length=100) :
    """Print a progress bar to the terminal"""
    # TODO refator log_count to suffix message
    # Store current position
    sys.stdout.write('\r')

    # Calculate progress
    percent = float(current) * 100 / total
    filled_length = int(length * current // total)

    # Create progress bar with green equals signs
    bar = colors.green + '=' * filled_length + colors.end + '-' * (length - filled_length)

    # Print progress bar in bold with missing count
    sys.stdout.write(f'{colors.blue}{prefix}{colors.end} |{bar}| {colors.blue}{percent:.1f}% (Log entries: {log_count}){colors.end}')
    sys.stdout.flush()

def clear_console_lines(num_lines=1) :
    """Clear a specified number of lines in the console."""
    # Move up num_lines lines
    sys.stdout.write(f'\033[{num_lines}A')
    # Clear from cursor to end of screen
    sys.stdout.write('\033[J')
    sys.stdout.flush()

def split_at_index(string:str, index:int) :
    """Split a string at a specific index."""
    return string[:index], string[index:]

def contains_directory(path: Path, directory: str) -> bool:
    return directory in path.parts

def count_file_lines(file_path:Path):
    """Count the number of lines in a file."""
    with try_open(file_path) as file:
        return sum(1 for _ in file)

def try_open(file_path : Path):
    encodings = ['utf8', 'utf-16-le', 'cp1252', 'cp1250', 'cp1251']
    for i in encodings:
        try:
            file = open(file_path, 'r', encoding=i)
            file.readlines()
            file.seek(0)
            return file
        except UnicodeDecodeError:
            continue
    return None

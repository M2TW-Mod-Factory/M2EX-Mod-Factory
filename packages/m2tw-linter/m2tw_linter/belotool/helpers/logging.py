from pathlib import Path
from . import colors as colors
import time

log_file = Path(__file__).parent.parent/'results'/f'log_{time.strftime("%Y-%m-%d_%H-%M-%S")}.txt'
global error_count
error_count = 0
global warning_count
warning_count = 0
global info_count
info_count = 0

# Ensure the results directory exists
log_file.parent.mkdir(exist_ok=True)

# Create the log file if it doesn't exist
if not log_file.exists():
    log_file.touch()

def log(level: str, message: str, print_to_console=False) -> None:
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    # Format for console output with colors
    if level == "ALWAYS":
        console_prefix = f'{colors.gray}| ALWAYS  | {colors.end}'
        print(f"{console_prefix}{message}")
    elif level == "CRITICAL":
        console_prefix = f'{colors.red}| CRITICAL | {colors.end}'
        print(f"{console_prefix}{message}")
    else:
        console_prefix = f"| {level} |"

    # Write to log file
    with open(file=log_file, mode='a', encoding='utf-8') as f:
        f.write(f"{timestamp} | {level} | {message}\n")

# Create specific level functions
def info(message: str) -> None:
    '''Use for stuff that don't need fixing. Logs to file only'''
    global info_count
    info_count += 1
    log("INFO", message)

def warn(message: str) -> None:
    '''Use for important stuff that doesn't create CTD. Logs to file only'''
    global warning_count
    warning_count += 1
    log("WARN", message)

def error(message: str) -> None:
    global error_count
    error_count += 1
    '''Use for stuff that will certainly crash the game. Logs to file only'''
    log("ERROR", message)

def crit(message: str) -> None:
    '''Use for tool error messages. Logs to both console and file'''
    log("CRITICAL", message, True)

def always(message: str) -> None:
    '''Use for tool messages (loading, launching, etc...). Logs to both console and file'''
    log("ALWAYS", message, True)

# output and reset
def output_and_reset() :
    global error_count
    global warning_count
    global info_count
    from .funcs import strip_path_before
    always(f'Found {error_count} errors, {warning_count} warnings and {info_count} infos. Full log is in {str(strip_path_before(log_file, 'belotool'))}')
    error_count = 0
    warning_count = 0
    info_count = 0
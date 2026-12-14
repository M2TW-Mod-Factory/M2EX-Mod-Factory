import os

# colors for terminal output
if os.name == 'nt':  # Windows
    red = '\033[91m'
    yellow = '\033[93m'
    green = '\033[92m'
    blue = '\033[94m'
    gray = '\033[90m'
    end = '\033[0m'
else:  # Linux and others
    red = '\033[91;1m'
    yellow = '\033[93;1m'
    green = '\033[92;1m'
    blue = '\033[94;1m'
    gray = '\033[90;1m'
    end = '\033[0;1m'

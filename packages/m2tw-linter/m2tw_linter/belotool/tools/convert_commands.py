"""Script to convert Medieval 2: Total War script commands.txt to a simple parameter mapping."""
from typing import Dict, List
from ..helpers.funcs import try_open

def infer_type_from_sample(value: str) -> str:
    """Infer parameter type from a sample value."""
    value = value.lower().strip()
    if value.replace('.', '').replace('-', '').isdigit():
        return 'number'
    if value in ('true', 'false', '0', '1'):
        return 'boolean'
    if value.startswith(('(', '[')) and value.endswith((')', ']')):
        return 'coordinates'
    return 'string'

def parse_command_file(file_path: str) -> Dict[str, List[str]]:
    """Parse commands file and return dict of command names to parameter lists."""
    commands: Dict[str, List[str]] = {}
    current_command: str = ""
    current_params: str = ""
    current_sample: str = ""
    
    with try_open(file_path) as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
                
            if line.startswith('Identifier:'):
                # Process current command if exists
                if current_command:
                    process_command(commands, current_command, current_params, current_sample)
                current_command = line.replace('Identifier:', '').strip()
                current_params = ""
                current_sample = ""
            elif line.startswith('Parameters:'):
                if current_params:
                    print(f"WARNING: Line {line_num}: Parameters for '{current_command}' are being overwriten, previous params are : '{current_params}'")
                current_params = line.replace('Parameters:', '').strip()
            elif line.startswith('Sample use:'):
                current_sample = line.replace('Sample use:', '').strip()
    
    # Process last command
    if current_command:
        process_command(commands, current_command, current_params, current_sample)
    
    return commands

def process_command(commands: Dict[str, List[str]], command: str, params: str, sample: str) -> None:
    """Process a single command entry with its parameters and sample usage."""
    param_list = []
    param_types = []
    
    if params and params.lower() != 'n/a':  # Only process params if they exist
        # Split parameters
        param_entries = [p.strip() for p in params.replace(', ', ',').split(',')]
        
        for param in param_entries:
            param = param.strip()
            param_name = param.split(' ')[0] if ' ' in param else param
            param_list.append(param_name)
            
            # Determine parameter type
            param_lower = param.lower()
            if param_lower in ['switch', 'on/off']:
                param_type = 'string'
            elif param_lower in ['true/false', '[true/false]']:
                param_type = 'boolean'
            elif param_lower in ['group_label', 'unit_label', 'character_name',] :
                param_type = 'number'
            else:
                param_type = 'undefined'
                
            param_types.append(param_type)
    
    commands[command] = [param_list, param_types]

def generate_python_dict(commands: Dict[str, List[str]]) -> str:
    """Generate Python code with simplified command dictionary."""
    python_code = '''"""Medieval 2: Total War script commands parameter mapping."""
from typing import Dict, List

SCRIPT_COMMANDS: Dict[str, List[str]] = {
'''
    
    for cmd_name, params in commands.items():
        python_code += f'    "{cmd_name}": {params},\n'

    python_code += '}\n'
    return python_code

def generate_csv(commands: Dict[str, List[str]]) -> str:
    """Generate CSV with command parameters."""
    csv_content = "name;parameter type list;parameter name list\n"
    
    for cmd_name, (param_names, param_types) in commands.items():
        types_str = "|".join(param_types) if param_types else ""
        names_str = "|".join(param_names) if param_names else ""
        csv_content += f"{cmd_name};{types_str};{names_str}\n"
    
    return csv_content

def main():
    input_file = "script commands.txt"
    output_py_file = "script_commands.py"
    output_csv_file = "script_commands.csv"
    
    commands = parse_command_file(input_file)
    
    # Generate and save Python file
    python_code = generate_python_dict(commands)
    with open(output_py_file, 'w', encoding='utf-8') as f:
        f.write(python_code)
    
    # Generate and save CSV file
    csv_content = generate_csv(commands)
    with open(output_csv_file, 'w', encoding='utf-8') as f:
        f.write(csv_content)
    
    print(f"Successfully converted {len(commands)} commands")
    print(f"Output written to: {output_py_file}")
    print(f"Output written to: {output_csv_file}")

if __name__ == "__main__":
    main()

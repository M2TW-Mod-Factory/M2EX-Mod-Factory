'''
Checks historical events integrity
- list all events in all campaign_script.txt including regionnal campaigns
- list all events in all descr_events.txt including regionnal campaigns
- keep track of which file and line event is defined in, and which file and line it is called in
- list all entries in data/text/event_strings.txt (event name, title entry and text entry)
- TODO should have a list of vanilla texts and images as fallback
'''

#MARK: imports
from pathlib import Path
from ..helpers.classes import HistoricEvent
from ..helpers.funcs import clean_line, strip_path_before, list_all_files, count_file_lines, split_at_index, contains_directory, print_progress, try_open
from ..helpers import logging as log
from ..helpers.colors import blue, end

#MARK: variables

historic_events: list[HistoricEvent] = []

#MARK: helpers

def is_defined_with_other_case(ID: str) -> bool:
    lowerID = ID.lower()
    for event in historic_events:
        testID = event.ID.lower()
        if lowerID == testID and ID != testID : return True
    return False

def get_event_by_ID(ID: str) -> HistoricEvent|None:
    for event in historic_events:
        if event.ID == ID : return event
    return None

def get_event_by_upper(name: str) -> HistoricEvent:
    """Retrieve an event by its uppercase ID."""
    for event in historic_events:
        if event.upperID == name : return event
    return None

#MARK: files processing

def parse_code_file(path_obj: Path, datafolder: Path) :
    stripped_path = strip_path_before(path=path_obj, string=datafolder.parent.name)
    with try_open(path_obj) as file:
        for index, line in enumerate(iterable=file, start=1):
            line = clean_line(line=line)
            if line == '' : continue
            tokens = line.split()
            keyword = tokens[0]
            if keyword not in {'event', 'historic_event','set_event_counter'} : continue
            eventName = ''
            if keyword == 'event' : 
                # only two items in tokens mean the event has no name (likely a disaster, volcano etc...)
                if len(tokens) > 2  : eventName = tokens[2]
                else : continue
            else : eventName = tokens[1]
            currentEvent: HistoricEvent = get_event_by_ID(ID=eventName)
            if currentEvent:
                currentEvent.add_setted_data(file_path=stripped_path, line_number=index)
                if keyword == 'historic_event' : currentEvent.triggerScroll = True
            elif is_defined_with_other_case(eventName) :
                log.error(f'Case error in event ID {eventName} in line {index} in file {stripped_path}')
            else:
                newEvent = HistoricEvent(ID=eventName, definition_file=stripped_path, definition_line=index)
                if keyword == 'historic_event' : newEvent.triggerScroll = True
                historic_events.append(newEvent)

def parse_event_txt(path: Path):
    """Parse the historic_events.txt file and extract event text information."""

    totalLines = count_file_lines(file_path=path)
    currentText = ''; currentEvent: HistoricEvent = None; textType = ''

    def store_text():
        if textType == 'title' and currentEvent : currentEvent.add_title_text(currentText)
        if textType == 'body' and currentEvent : currentEvent.add_body_text(currentText)

    with open(path, 'r', encoding='utf-16-le') as file:
        for index, line in enumerate(iterable=file, start=1):
            line = clean_line(line, '¬')
            if line == '' : continue
            if line.startswith('{'):
                store_text()
                # reset variables
                currentText = ''; currentEvent = None; textType = ''
                key, text = split_at_index(string=line[1:], index=line.find('}'))
                if not key.isupper() : log.error(f'line {index} in historical_events.txt : key "{key}" is not uppercase')
                if "_TITLE}" in key:
                    textType = 'title'
                    key = key.replace('_TITLE}', '')
                if "_BODY}" in key:
                    textType = 'body'
                    key = key.replace('_BODY}', '')
                currentEvent = get_event_by_upper(name=key.upper())
                if not currentEvent : log.warn(f'entry {key} from historic_events is not used')
                currentText = ' '.join([currentText, text])
            else : currentText = ' '.join([currentText, line])
            if index == totalLines  : store_text()

def parse_eop_code(path_obj: Path, datafolder: Path) :
    stripped_path = strip_path_before(path=path_obj, string=datafolder.parent.name)
    # TODO should also support execScriptEvent
    # TODO fin a way to restrict only to files called from luaPluginScript
    # TODO should also work when the title of the event is a variable whose value is defined elsewhere (make a list of all variables defined in the same file, then check for correspondence)
    with try_open(path_obj) as file:
        for index, line in enumerate(iterable=file, start=1):
            line = clean_line(line, '--')
            if line == '' : continue
            command_index = line.find('.historicEvent(')
            if command_index != -1 :
                line = line[command_index+14:]
                line = line.strip('(').strip(')')
                tokens = line.split(',')
                eventName = tokens[0].strip('"').strip("'")
                if eventName == 'nil' : continue
                currentEvent: HistoricEvent = get_event_by_ID(ID=eventName)
                if currentEvent:
                    currentEvent.add_setted_data(file_path=stripped_path, line_number=index)
                    if not currentEvent.title_entry : currentEvent.title_entry = tokens[1]
                    if not currentEvent.body_entry : currentEvent.body_entry = tokens[2]
                    currentEvent.triggerScroll = True
                elif is_defined_with_other_case(eventName) :
                    log.error(f'Case error in event ID {eventName} in line {index} in file {stripped_path}')
                else:
                    newEvent = HistoricEvent(ID=eventName, definition_file=stripped_path, definition_line=index)
                    newEvent.triggerScroll = True
                    newEvent.title_entry = tokens[1]
                    newEvent.body_entry = tokens[2]
                    historic_events.append(newEvent)

def find_and_match_tga(datafolder) :
    unused_tga = []
    ui_folders = Path(datafolder/'ui').rglob(pattern='eventpics/*.tga', case_sensitive=False)
    for file in ui_folders :
        event = get_event_by_upper(file.name.upper()[:-4])
        if event :
            event.picture_paths.append(file.relative_to(datafolder))
            # TODO add list of vanilla event pictures and check against it
            if contains_directory(file, 'southern_european') : event.has_southern_tga = True
        else :
            log.warn(f'Found unused tga : {file.relative_to(datafolder.parent)}')
            unused_tga.append(file)
    return unused_tga


#MARK: main

def main(datafolder: Path):
    """Main function to process and validate historic events."""

    log.always('\tParsing descr_event files...')
    event_files = [file for file in list_all_files(datafolder/'world'/'maps') if file.name == 'descr_events.txt']
    for event_file in event_files:
        if event_file : parse_code_file(event_file, datafolder)

    log.always('\tParsing campaign_script files...')
    campaign_scripts = [file for file in list_all_files(datafolder/'world'/'maps') if file.name == 'campaign_script.txt']
    for campaign_script in campaign_scripts:
        if campaign_script : parse_code_file(campaign_script, datafolder)
 
    log.always('\tParsing historic_events file...')
    parse_event_txt(datafolder / 'text' / 'historic_events.txt') # TODO add a way to load vanilla descr event if there is none present in the mod

    log.always('\tParsing lua files...')
    lua_files = [file for file in list_all_files(datafolder.parent/'eopData'/'eopScripts') if file.name[-3:] == 'lua' and not file.name in ['LuaDocs.lua', 'LuaImGuiDocs.lua', 'myconfigs.lua']]
    for file in lua_files :
        if file: parse_eop_code(file, datafolder)

    unused_tga = find_and_match_tga(datafolder)
    for event in historic_events : event.validate()
    log.output_and_reset()
    wait_input = True
    unused_count = len(unused_tga)
    if unused_count == 0 : wait_input = False
    while wait_input :
        print(f'{blue}There is {unused_count} unused tga files. What do you want to do ?{end} \
              \n\t[1] backup files, then delete them \
              \n\t[2] delete files \
              \n\t[3] do nothing')
        choice = input(f'{blue}What do you want to do ? {end}')
        if choice == '1' :
            wait_input = False
            backup_folder = datafolder.parent / 'unused_files'
            backup_folder.mkdir(exist_ok=True)
            for index, file in enumerate(unused_tga) :
                print_progress(index+1, unused_count, unused_count)
                target_path = backup_folder / strip_path_before(file, datafolder.parent.name)
                target_path.parent.mkdir(parents=True, exist_ok=True)
                file.rename(target_path)
            log.always(f'Files have been saved in {str(backup_folder)}')
        if choice == '2' :
            wait_input = False
            for index, file in enumerate(unused_tga) :
                file.unlink()
                print_progress(index+1, unused_count, unused_count)
        if choice == '3' :
            wait_input = False

    # to use later if connecting modules ?
    # return historic_events
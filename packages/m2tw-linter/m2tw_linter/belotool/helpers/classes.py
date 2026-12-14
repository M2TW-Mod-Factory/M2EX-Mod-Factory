"""
Classes related to Medieval 2: Total War game entities and data structures.
These classes are used across different tools and scripts in the project.
"""

from . import logging as log
from pathlib import Path

class HistoricEvent:

    def __init__(self, ID: str, definition_file: str, definition_line: int):
        self.ID = ID
        self.upperID = ID.upper()
        self.setted_locations = [] # list of locations where the event is setted (using set_event_counter, add_event, historic_event,or in descr_event)
        self.setted_scopes = [] # list of campaign folders where the event is defined (script or event.txt)
        self.call_scopes = [] # list of scopes where the event is called in script
        self.call_locations = []  # List of (file, line) tuples
        self.title_entry = ""
        self.body_entry = ""
        self.triggerScroll = False
        self.picture_paths = []
        self.has_southern_tga = False
        self.add_setted_data(definition_file, definition_line)

    def add_setted_data(self, file_path: str, line_number: int):
        """Add a location where the event is set."""
        self.setted_locations.append((file_path, line_number))
        scope = Path(file_path).parent.name
        if scope not in self.setted_scopes : self.setted_scopes.append(scope)

    def add_call_location(self, file_path:str, line_number:int):
        """Add a location where this event is called from a script."""
        self.call_locations.append((file_path, line_number))
        scope = Path(file_path).parent.name
        if scope not in self.call_scopes : self.call_scopes.append(scope)

    def get_summary(self):
        """
        Get a detailed summary of the historic event.

        Returns:
            str: A multi-line string containing a summary of the event's properties.
        """
        summary = [
            f"Event ID: {self.ID}",
            f"Upper ID: {self.upperID}",
            f"Set in: {', '.join([f'{entry[0]} line {entry[1]}' for entry in self.setted_locations])}",
            f"Tested at : {', '.join([f'{entry[0]} line {entry[1]}' for entry in self.call_locations]) or 'Not tested'}",
            f"Title entry: {self.title_entry or 'No entry'}",
            f"Body entry: {self.body_entry or 'No entry'}",
            f"Picture: {', '.join(self.picture_paths) or 'No picture'}",
            f"Triggers scroll: {self.triggerScroll}",
            f"Has southern tga: {self.has_southern_tga}",
        ]
        return "\n".join(summary)
    
    def add_title_text(self, text: str):
        if self.title_entry : log.warn(f'Event {self.ID} has multiple title text entries')
        self.title_entry = text

    def add_body_text(self, text: str):
        if self.body_entry : log.warn(f'Event {self.ID} has multiple body text entries')
        self.body_entry = text

    def validate(self):
        """
        Check for text entries, and at least a southern_european tga
        """
        if self.triggerScroll:
            if not self.title_entry and not self.body_entry :
                log.warn(f'Event {self.ID} has neither TITLE nor BODY text entries. Could be just missing, or there is a typo or a case error in the name')
            elif not self.title_entry:
                log.error(f'Event {self.ID} has no title entry')
            elif not self.body_entry:
                log.error(f'Event {self.ID} has no body entry')
        if not self.has_southern_tga : log.warn(f'Event {self.ID} has no southern_european tga')
        if not self.picture_paths : log.warn(f'Event {self.ID} has no event picture')
            
# TODO: Implement RegularEvent class

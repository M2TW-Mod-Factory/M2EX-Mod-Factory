# read quotes.txt first, then check if all entries are found in transition_screen
# add entries names from quotes.txt as properties, and try to find them in transition_screen

# MARK: imports
###############

from pathlib import Path
from ..helpers import colors as colors
from ..helpers import funcs as funcs
from ..helpers import logging as log

# MARK: Quote class
#####################

# Is used to store all quote-related data
class Quote:
    ''' Strings and ID are taken from `data/text/quotes.txt`
        All entries from `data/descr_transition_screen.txt` must match the IDs found in quotes.txt
    '''
    def __init__(self, quoteID):
        self.quoteString = ''
        self.quoteID = quoteID
        self.translationString = ''
        self.translationID = ''
        self.authorString = ''
        self.authorID = ''

# MARK: helpers
###############

def addstring(line: list, entry_type: int, line_num: int, current_quote: object):
    ''' 
        Takes a string entry from quotes.txt and stores it in the corresponding Quote.
        Line must be passed without the ID in curly bracket.
    '''
    # First turn back line into a string
    line = ' '.join(line)
    # then add the string to the relevant entry
    match entry_type:
        case 1:
            current_quote.quoteString = line
        case 2:
            current_quote.authorString = line
        case 3:
            current_quote.translationString = line
        case _:
            # TODO this should not trigger on line 1! 
            # for now this is a workaround, but should find why at some point
            if line_num > 1:
                log.warn(f' line {line_num} | the tool cannot understand if this line is the quote, quoted or trans part of a quote defined in descr_transition_screen.txt')

def toggle_translation_check():
    ''' 
        ask the user if he wants to check translations of not
        and return the result (default is NO)
    '''
    result = False
    usr_input = input(f'\t{colors.blue}Do you want to check for quotes without translations ?\n\t{colors.gray}Obviously say no if your quotes have no translation entries...\n\tAnswer with y (yes) or anything (no) :{colors.end}')
    if usr_input == 'y':
        result = True
    print(f'{colors.green}\tthe tool WILL check translations{colors.end}' if result else f'{colors.green}\tthe tool will NOT check translations{colors.end}')
    return result

def process_transition_screen_file(path: Path):
    ''' 
        process the descr_transition_screen.txt file
        return all the Quotes objects created in a list
    '''
    result = []
    with funcs.try_open(path) as screnfile:
        #holds quotes IDs, used to flag duplicates
        quotes_ids = []
        for num, line in enumerate(iterable=screnfile, start=1):
            # clean line, and go to next if line is empty
            line = funcs.clean_line(line)
            if line == '':
                continue
            # tokenize
            line = line.split()
            # if this is a `quote` entry : create new Quote, set it as current_quote and push it to quotes_list
            match line[0]:
                case 'quote':
                    if line[1] in quotes_ids:
                        log.warn(f' line {num} | quote ID "{line[1]}" is already in use')
                    current_quote = Quote(line[1].strip('"'))
                    result.append(current_quote)
                    quotes_ids.append(line[1])
                case 'quoted':
                    if current_quote.authorID == '':
                        current_quote.authorID = line[1].strip('"')
                    else:
                        log.error(f' line {num} | quote {current_quote.quoteID} already has a "quoted" entry')
                case 'trans':
                    if current_quote.translationID == '':
                        current_quote.translationID = line[1].strip('"')
                    else:
                        log.error(f' line {num} | quote {current_quote.quoteID} already has a "trans" entry')
                # valid keywords
                case 'quotes' : continue
                case 'logo' : continue
                # any other case is an error
                case _ : log.error(f' line {num} | unrecognised keyword {line[0]}')
    return result

def parse_quotes_ids(quotes_list: list, check_translation: bool):
    '''
        parses all collected quotes to find missing or duplicated IDs
        also return a dict (ID/quote) for each category : quote_dict, quoted_dict and trans_dict
        (for easier quotes recall later)
    '''
    quote_dict = {}
    quoted_dict = {}
    trans_dict = {}
    for obj in quotes_list:
        quote_dict[obj.quoteID] = obj
        # process author entry
        if obj.authorID:
            if obj.authorID in quoted_dict :
                log.error(f'Author ID "{obj.authorID}" is duplicated in descr_transition_screen.txt')
            else:
                quoted_dict[obj.authorID] = obj
        else:
            log.info(f'{obj.quoteID} has no author ID defined in descr_transition_screen.txt')
        # process translation entry
        if obj.translationID:
            if obj.translationID in trans_dict :
                log.error(f'Translation ID "{obj.translationID}" is duplicated in descr_transition_screen.txt')
            else:
                trans_dict[obj.translationID] = obj
        elif check_translation:
            log.info(f'{obj.quoteID} has no translation ID defined in descr_transition_screen.txt')
    return 	quote_dict, quoted_dict, trans_dict

def process_quotes_file(path: Path, quote_dict: dict, quoted_dict: dict, trans_dict: dict):
    '''
        process the quotes.txt file
    '''
    current_quote = {}
    with open(file=path, mode='r', encoding='utf-16-le') as quotefile:
        # declare an enum used to know what type of entry we should be processing.
        # this is used to store the next line or the end of current line in the current_quote
        # 0 => no entry detected, 1 => quoteID, 2 => authorID, 3 => translationID
        entry_type = 0
        for num, line in enumerate(iterable=quotefile, start=1):
            # clean line, and go to next if line is empty
            line = funcs.clean_line(line, '¬')
            if line == '':
                continue
            # split line in tokens for later usage
            line = line.replace('}', ' ').split()
            # Check if the line start with a curly bracket, if yes it is a key for quote, quoted or trans
            if line[0][0] == '{':
                # extract keyword
                # TODO refactor to work when there is no space between the } and the string
                key = line[0].replace('{', '')
                if key in quote_dict:
                    current_quote = quote_dict[key]
                    entry_type = 1
                elif key in quoted_dict:
                    current_quote = quoted_dict[key]
                    entry_type = 2
                elif key in trans_dict:
                    current_quote = trans_dict[key]
                    entry_type = 3
                else:
                    log.warn(f' line {num} | found string not associated with any entry : {key}')
                    entry_type = 0
                # if string is in the same line process it
                if len(line) > 1 :
                    addstring(line=line, entry_type=entry_type, line_num=num, current_quote=current_quote)
            # no keywords means this should be a string entry
            # TODO why an error pops in the log for line 1
            elif len(line) > 0:
                addstring(line=line, entry_type=entry_type, line_num=num, current_quote=current_quote)

def check_missing_texts(quotes_list: list):
    # loop over all Quotes and check for missing strings
    for obj in quotes_list:
        # print(obj.quoteID, obj.quoteString, obj.authorID, obj.authorString, obj.translationID, obj.translationString)
        if obj.quoteString == '':
            log.error(f'text is missing (from quotes.txt) for entry "{obj.quoteID}" (found in descr_transition_screen.txt)')
        if obj.authorID != '' and obj.authorString == '':
            log.error(f'text is missing (from quotes.txt) for entry "{obj.authorID}" (found in descr_transition_screen.txt)')
        if obj.translationID != '' and obj.translationString == '':
            log.warn(f'text is missing (from quotes.txt) for entry "{obj.translationID}" (found in descr_transition_screen.txt)')

# MARK: main function
#####################

def main(datafolder:Path):
    """Process quotes files."""
    # Tracks if the user want reports about missing trans entries in descr_transition_screen
    check_translation = toggle_translation_check()
    # parse descr_transition_screen.txt file
    quotes_list = process_transition_screen_file(datafolder / 'descr_transition_screen.txt')
    # check collected quotes IDs and get references dictionnaries
    quote_dict, quoted_dict, trans_dict = parse_quotes_ids(quotes_list, check_translation)
    # parse text/quotes.txt file
    process_quotes_file(datafolder / 'text' / 'quotes.txt', quote_dict, quoted_dict, trans_dict)
    # perform checks on collected quotes
    check_missing_texts(quotes_list)

    # TODO : add a way to give the line where stuff is declared in the log messages? not only the line of the error?
    log.output_and_reset()
import os
import sys
import re
import argparse
import json


class Config:
    debug = False
    lang = None
    extension = None
    tab_mode = False
    tab_width = 4
    # text_encoding = 'utf-8'
    original_left_comment_str = ''
    original_right_comment_str = ''
    left_comment_str = ''
    right_comment_str = ''
    backref = False


class File:
    name = None
    lines = None
    raw_content = None


class Buffer:
    a = None
    b = None
    c = None
    d = None

debug_sep = lambda : print('---' * 5, '\n\n')

def main():
    # First we read the command line arguments 
    parser = argparse.ArgumentParser(
        prog = 'tappy',
        description = 'TAPPY - Tangling Program in Python.',
        formatter_class = argparse.RawDescriptionHelpFormatter,
        allow_abbrev = False,
        epilog = \
        '''Usage Examples:
        tappy4md document.md
        '''
    )
    parser.add_argument(
        'file',
        nargs = '?',
        help = 'Input file to tangle'
    )
    parser.add_argument(
        '-d', '--debug',
        action = 'store_true',
        help = 'Enable debug mode; print intermediate results for debugging'
    )
    parser.add_argument(
        '-v', '--version',
        action = 'version',
        version = 'TAPPY 0.1 - Tangling Program in Python'
    )
    args = parser.parse_args()
    File.name = args.file
    Config.debug = args.debug

    # Read contents of the file
    with open(File.name) as fp:
        File.lines = fp.readlines()
        File.raw_content = ''.join(File.lines)
    
    if (len(File.lines) == 0):
        print(f"{File.name} is empty!")
        exit(1)
    
    # Checking if the file has a configuration line and setting the configuration variable
    if not (re.match('<!--(lang.*)-->', File.lines[0], flags = re.MULTILINE)):
        print("Error: Configuration line not found.")
        exit(1)
    
    config_line = re.findall('<!--(.*)-->', File.raw_content, flags = re.MULTILINE)
    config_line = ';'.join(config_line)
    if Config.debug:
        print("Configuration line found.")
        print(config_line)
    config_line = config_line.split(';')
    for statement in config_line:
        if (statement == ''):
            continue
        statement = statement.split(':')
        try:
            variable, value = statement[0].strip(), statement[1].strip()
        except:
            print(f"Error in configuration line for variable '{variable}' with value '{value}'")
            exit(1)
        match variable:
            case 'lang': Config.lang = value
            case 'extension': Config.extension = value
            case 'tab-mode': Config.tab_mode = True if value.lower() == 't' else False
            case 'tab-width': Config.tab_width = int(value)
            # case 'text-encoding': Config.text_encoding = value
            case 'left-comment-str': Config.original_left_comment_str = value
            case 'right-comment-str': Config.original_right_comment_str = value
            case 'backref': Config.backref = True if value.lower() == 't' else False
            case '_': 
                print("Warning:", \
                    f"Undefined configuration variable {variable} with value {value}.")

    if Config.extension is None:
        Config.extension = Config.lang.lower()
    Config.lang = re.escape(Config.lang)
    Config.left_comment_str = re.escape(Config.original_left_comment_str)
    Config.right_comment_str = re.escape(Config.original_right_comment_str)

    if Config.debug:
        print(f"Starting tangling of {File.name} to {os.path.splitext(File.name)[0] + '.' + Config.extension}")
    # First stage: Collect all names, defined or referenced, in the file, and normalize them.
    File.all_names = list()
    File.defined_names = list()
    File.n2nn = dict()
    
    ## Collect defined names
    pattern = f'```{Config.lang}\\s*\n'
    # pattern += f'{Config.left_comment_str}\\s*<<(.*)>>=\\s*{Config.right_comment_str}'
    pattern += f'{Config.left_comment_str}\\s*<<((?:(?!>>).|\n)*?)>>=\\s*{Config.right_comment_str}'
    for match in re.finditer(pattern, File.raw_content, flags = re.MULTILINE):
        name = match.group(1)
        File.all_names.append(name)
        File.defined_names.append(name)

    if Config.debug:
        print(File.defined_names)

    ## Collect references in text; this is not required as it does not have any utility. It would 
    ## have had a utility if we were linking to codeblocks during weaving process. But tappy does 
    ## not have a weaving process.

    ## Collect references in code-blocks
    pattern = f'{Config.left_comment_str}\\s*<<((?:(?!>>).|\n)*?)>>\\s*{Config.right_comment_str}'
    for match in re.finditer(pattern, File.raw_content, flags = re.MULTILINE):
        name = match.group(1)
        File.all_names.append(name)

    ## Normalize names, and map names to their normalized variant.
    File.normalized_names = list()
    for name in File.all_names:
        normalized_name = name.strip()
        normalized_name = re.sub('\\s{2,}', ' ', normalized_name, flags = re.MULTILINE)
        File.n2nn[name] = normalized_name
        File.normalized_names.append(normalized_name)

    if Config.debug:
        print("File.n2nn")
        print(json.dumps(File.n2nn, indent = 4), '\n\n')

    # Second stage: filter full names out of normalized names, and form nn2fn
    File.full_names = list()
    File.nn2fn = dict()
    for normalized_name in File.normalized_names:
        if not (re.match(f'.*{re.escape('...')}.*', normalized_name)):
            File.full_names.append(normalized_name)
    if Config.debug:
        print(File.full_names)

    if Config.debug:
        print("Starting matching process for creation of File.nn2fn map")
    for normalized_name in File.normalized_names:
        confidence = 0
        matched_full_name = None
        known_length = len(re.sub(f'\\s*{re.escape('...')}\\s*', '', normalized_name))
        # Cleverly replace '...' with .*, while escaping regex-specific characters in the name
        pattern = normalized_name.split('...')
        Buffer.a = []
        for pt in pattern:
            Buffer.a.append(re.escape(pt.strip()))
        pattern = '.*'.join(Buffer.a)
        for full_name in File.full_names:
            current_confidence = 0
            if Config.debug:
                print(f'{normalized_name};{full_name}: {known_length} / {len(full_name)}')
            if re.match(pattern, full_name):
                current_confidence = known_length / len(full_name)
                if Config.debug:
                    print(f"{full_name} matched {normalized_name} with confidence = {current_confidence}")
            if current_confidence > confidence:
                confidence = current_confidence
                matched_full_name = full_name
        File.nn2fn[normalized_name] = matched_full_name

    if Config.debug:
        print("File.nn2fn")
        print(json.dumps(File.nn2fn, indent = 4), '\n\n')

    # Third stage: map names to full names, forming n2fn dictionary. Register names which have been
    # defined in defined_names; use a temp list
    File.n2fn = dict()
    for name in File.n2nn.keys():
        File.n2fn[name] = File.nn2fn[File.n2nn[name]]
    ## Form a list of full defined names
    _buffer_4_full_defined_names_ = list()
    for defined_name in File.defined_names:
        _buffer_4_full_defined_names_.append(File.n2fn[defined_name])
    File.defined_names = _buffer_4_full_defined_names_.copy()

    if Config.debug:
        print("File.n2fn")
        print(json.dumps(File.n2fn, indent = 4), '\n\n')
        print("File.defined_names")
        print(File.defined_names, end = '\n\n')

    # Fourth stage: Pruning. Names which are only referenced, i.e., are not in defined_names, are to
    # be deleted out of the dictionary.
    Buffer.a = list()
    for name in File.n2fn.keys():
        full_name = File.n2fn[name]
        if (full_name not in File.defined_names):
            if Config.debug:
                print(f"Warning: \'{name}\' mapped to \'{full_name}\' has not been defined.")
            Buffer.a.append(name)
            # A full_name will be mapped to itself, so no need to pop excplicitely.
    for name in Buffer.a:
        File.n2fn.pop(name)
    File.full_names = File.n2fn.values()

    if Config.debug:
        print("Pruned File.n2fn")
        print(json.dumps(File.n2fn, indent = 4), '\n\n')
        debug_sep()

    # Mark up every line in the text with the line number if back-ref = True.
    if (Config.backref is True):
        count = 0
        marked_lines = list()
        for line in File.lines:
            line = line.rstrip('\n')
            count += 1
            # Check if a reference or definition is in the line. If it is, then don't mark it.
            marked_line = line
            if not (re.match(f'^.*{Config.left_comment_str}\\s*<<', line) or \
                    re.match(f'^.*>>={0,1}\\s*{Config.right_comment_str}', line) or \
                    re.match(f'^```{Config.lang}.*?', line)):
                if (len(line.strip()) > 0):
                    marked_line += f' {Config.original_left_comment_str} ' \
                                + f'line {count} in {File.name} {Config.original_right_comment_str}'
            else:
                if Config.debug:
                    print(f'not marking {line}')
            marked_line += '\n'
            marked_lines.append(marked_line)
        File.marked_lines = marked_lines
        File.raw_content = ''.join(marked_lines)

    # Replace every occurrence of name with the corresponding full name, as per n2fn map.
    if Config.debug:
        print("Replacement of names with corresponding full names\n\n")
    for name in File.n2fn.keys():
        full_name = File.n2fn[name]
        name = re.escape(name)
        pattern_4_definition = f'(```{Config.lang}\\s*)' \
                    + f'({Config.left_comment_str}[ \t\v\f]*<<{name}>>=[ \t\v\f]*{Config.right_comment_str})'
        if Config.original_left_comment_str.strip():
            pattern_4_reference = f'(```{Config.lang}.*?)' \
                        + f'({Config.left_comment_str}[ \t\v\f]*<<{name}>>(?!=)[ \t\v\f]*{Config.right_comment_str})'
        else:
            pattern_4_reference = f'(```{Config.lang}.*?)' \
                        + f'({Config.left_comment_str}<<{name}>>(?!=)[ \t\v\f]*{Config.right_comment_str})'
        if Config.debug:
            print(f"Definition names matching with \'{pattern_4_definition}\'")
            for i in re.finditer(pattern_4_definition, File.raw_content, flags = re.MULTILINE | re.DOTALL):
                print(i.group(2))
            debug_sep()
            print(f"Reference names matching with \'{pattern_4_reference}\'")
            for i in re.finditer(pattern_4_reference, File.raw_content, flags = re.MULTILINE | re.DOTALL):
                print(i.group(2))
            debug_sep()
        # Replace definition-name with corresponding full-name of the definition
        File.raw_content = re.sub(pattern_4_definition, 
                        f'\\1{Config.original_left_comment_str} <<{full_name}>>= {Config.original_right_comment_str}',
                        File.raw_content, flags = re.MULTILINE | re.DOTALL)
        # Replace reference-name with corresponding full-name of the reference
        File.raw_content = re.sub(pattern_4_reference,
                        f'\\1{Config.original_left_comment_str} <<{full_name}>> {Config.original_right_comment_str}',
                        File.raw_content, flags = re.MULTILINE | re.DOTALL)

    if Config.debug:
        print("Contents of the file after replacement of names with full names.")
        print(File.raw_content)
        debug_sep()
    
    # Beginning of the tangling process
    ## Collect unnamed blocks of the specified language. They form the stem of the program.
    tangled_output = ''
    pattern_4_unnamed_blocks = f'(```{Config.lang}\\s*)'
    pattern_4_unnamed_blocks += f'(?!\\s*{Config.left_comment_str}\\s*<<.*?>>=\\s*{Config.right_comment_str}\\s*)'
    pattern_4_unnamed_blocks += f'(.*?)(```)'
    for i in re.finditer(pattern_4_unnamed_blocks, File.raw_content, flags = re.MULTILINE | re.DOTALL):
        tangled_output += i.group(2)
    if Config.debug:
        print("Stem of the program")
        print(tangled_output)
        debug_sep()
    
    ## Iterate over the contents of tangled output, expanding over references.
    if Config.debug:
        print('LOC: In while loop for expansion of references') 
    while True:
        # print(tangled_output)
        references_expanded = 0
        # Find all references currently in tangled_output
        references = re.findall(f'{Config.left_comment_str} <<(.*?)>> {Config.right_comment_str}', \
                        tangled_output, flags = re.MULTILINE)
        if Config.debug:
            print(f"References found: {references}")
        # Iterate over references
        for reference in references:
            ## Check if the definition for the reference exists or not.
            if (reference not in File.full_names):
                if Config.debug: print(f"False match '{reference}'")
                continue
            ## Combine definitions of a reference
            reference = re.escape(reference)
            pattern_4_definition = f'```{Config.lang}\\s*' \
                                    + f'{Config.left_comment_str} <<{reference}>>= {Config.right_comment_str}' \
                                    + f'(.*?)```'
            partial_definitions = re.findall(pattern_4_definition, File.raw_content, flags = re.MULTILINE | re.DOTALL)
            if Config.debug:
                print(f"Pattern for extracting contents of \'{reference}\':", pattern_4_definition)
                print("Partial_definitions", partial_definitions)
            Buffer.a = ''
            for pd in partial_definitions:
                Buffer.a += pd
            Buffer.a = Buffer.a.splitlines()
            ## For every occurrence of the reference, expand the reference smartly
            pattern_4_reference = f'^(.*)({Config.left_comment_str} <<{reference}>> {Config.right_comment_str})(.*?)$'
            tangled_output = re.sub(pattern_4_reference, expand_reference, tangled_output, flags = re.MULTILINE)
            ## Reference counter
            references_expanded += 1
            # print(tangled_output)
            # input()
        if (references_expanded > 0):
            if Config.debug: print(f'Expanded {references_expanded} references.')
        else:
            break
    
    # Fix indentation of the tangled out code
    Buffer.a = tangled_output.splitlines()
    Buffer.b = ''
    for line in Buffer.a:
        match_obj = re.search('^(\\s*)(.*)$', line)
        indentation = match_obj.group(1)
        content = match_obj.group(2)
        indentation = indentation.replace('\t', ' ' * Config.tab_width)
        indentation_length = len(indentation)
        indentation_char = '\t' if Config.tab_mode is True else ' ' * Config.tab_width
        indentation = indentation_char * (indentation_length // Config.tab_width) \
                        + ' ' * (indentation_length % Config.tab_width)
        indented_content = indentation + content
        Buffer.b += indented_content + '\n'
    tangled_output = Buffer.b
    
    if Config.debug: 
        debug_sep()
        print(tangled_output)

    # Write tangled output to file
    root = os.path.splitext(f'{os.path.abspath(File.name)}')[0]
    with open(f'{root}.{Config.extension}', 'w') as fp:
        fp.write(tangled_output)

def expand_reference(matched_obj):
    prefix = matched_obj.group(1)
    reference = matched_obj.group(2)
    suffix = matched_obj.group(3)
    indentation_length = len(prefix)
    indentation_char = '\t' if Config.tab_mode is True else ' ' * Config.tab_width
    indentation = indentation_char * (indentation_length // Config.tab_width) \
                    + ' ' * (indentation_length % Config.tab_width)
    expansion = ''
    lines_in_reference_definition = len(Buffer.a)
    for lno in range(lines_in_reference_definition):
        if (lno == 0):
            expansion += prefix + Buffer.a[lno]
        else:
            expansion += indentation + Buffer.a[lno]
        if (lno < lines_in_reference_definition - 1):
            expansion += '\n'
    expansion += suffix
    return expansion
import re

# Regular expressions for various token types
keywords = r"\b(Integrix|Chara|Flotrix|Dublis|TruthValue|Textual|Collection|Map|Pairing|UniqueSet|Void)\b"
identifiers = r"\b[a-zA-Z_][a-zA-Z0-9_]*\b"
numbers = r"\b\d+\.\d+\b|\b\d+\b"  
assignment_operator = r"="  
list_start = r"\["  
list_end = r"\]"    
comma = r","        
whitespace = r"\s+"  
string_literal = r'"[^"]*"'  
char_literal = r"'[^']'"  
error_pattern = r"[^a-zA-Z0-9_=\[\],.\s'\"]"  

# Combined token patterns to check in order of priority
token_patterns = [
    ('KEYWORD', keywords),
    ('IDENTIFIER', identifiers),
    ('NUMBER', numbers),
    ('STRING_LITERAL', string_literal),  
    ('CHAR_LITERAL', char_literal),  
    ('ASSIGNMENT', assignment_operator),
    ('LIST_START', list_start),
    ('LIST_END', list_end),
    ('COMMA', comma),
    ('WHITESPACE', whitespace)
]

def lexical_analyzer(code):
    line_no = 1
    position = 0
    tokens = []
    error_found = False  
    
    while position < len(code):
        match = None
        for token_name, pattern in token_patterns:
            regex = re.compile(pattern)
            match = regex.match(code, position)
            if match:
                value = match.group(0)
                if token_name != 'WHITESPACE':  
                    tokens.append((line_no, token_name, value))
                position = match.end()
                break
        
        if not match:
            error_found = True
            # If no valid match is found, mark the character as an error
            match_error = re.match(error_pattern, code[position])
            if match_error:
                tokens.append((line_no, "ERROR", code[position]))  # Record the error at current position
            position += 1
        
        # If a newline is encountered, increment the line number
        if '\n' in code[position-1:]:
            line_no += 1

    # After processing, check if an error was found and report
    if error_found:
        error_status = "ERROR found in input"
    else:
        error_status = "No errors in input"
        
    return tokens, error_status

# Prompt the user for input
print("Enter your Codexia code (type 'exit' to quit):")

while True:
    # Collect user input line by line
    user_input = input()
    
    if user_input.lower() == 'exit':
        print("Exiting the program.")
        break
    
    # Process the input code
    tokens, error_status = lexical_analyzer(user_input)
    
    # Print tokens with line numbers and the error status
    for token in tokens:
        print(f"Line: {token[0]}, Class: {token[1]}, Value: {token[2]}")
    
    print(f"Status: {error_status}\n")

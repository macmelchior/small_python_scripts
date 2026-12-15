"""
list_formatter.py
This script turns copied lines of code into a bulleted or numbered list in Wikipedia markdown format. (`* ` for bulleted list, `# ` for numbered list)

How to use:
Run list_formatted with argument -b or -n for bulleted or numbered. Defaults to bulleted if no argument is provided.
"""

import pyperclip
import sys

def main():
    output_lines: list = []
    output_text: str = ""

    # Read input and store it in a list
    input_text: str = pyperclip.paste()
    
    # Empty clipboard
    if input_text == "" or input_text.isspace():
            sys.exit("Clipboard empty.")
    input_lines: list = input_text.split("\n")

    # Get sign from command line
    signs: dict = {
        "-b": "* ",
        "-n": "# "
    }
    arg: str = sys.argv[1] if len(sys.argv) > 1 else "-b"
    if arg not in signs:
        sys.exit("Unrecognized argument. Use -b for bullet list or -n for numbered list.")

    # Add lines to output list. Skip empty lines. Skip formatting of already there.
    for line in input_lines:
        line = line.strip()
        if not line:
            continue
        if line[:2] not in signs.values():
            line = f"{signs[arg]}{line}"
        output_lines.append(line)
        

    # Join output list into a string
    output_text = "\n".join(output_lines)

    # Print info to console and copy formatted text
    print(output_text)
    pyperclip.copy(output_text)

if __name__ == "__main__":
    main()

"""
alternate_case.py

A short script which takes text from clipboard, makes it lowercase characters uppercase nad uppercase lowercase, prints it out, and puts it into clipboard
"""

import pyperclip

def main():
    text: str = pyperclip.paste()
    output_text: str = ""
    for c in text:
        if c.islower():
            output_text += c.upper()
        else:
            output_text += c.lower()
    print(output_text)
    pyperclip.copy(output_text)

if __name__ == "__main__":
    main()
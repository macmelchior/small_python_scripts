"""
sonar_hunt.py
Implementation of sonar treasure hunt game from Al Sweigart's "Invent Your Own Computer Games with Python."
I took the chapter text, deleted code from it and re-implemented it using the descriptions from the chapter.
"""

import random
import sys
import math

BOARD_WIDTH = 60
BOARD_HEIGHT = 16

def generate_board():
    board: list = []
    for x in range(BOARD_WIDTH):
        board.append([])
        for y in range(BOARD_HEIGHT):
            if random.randint(0, 1) == 1:
                board[x].append("`")
            else:
                board[x].append("~")
    return board

def print_x_coordinates(side: str) -> None:
    # Tens line
    tens_line: str = " " * 5 # Initial space on left
    for i in range(1, 6):
        tens_line += " " * 9 + str(i)
     
    # Digits line
    digits_line = (" " * 4) + ("0123456789" * 6)

    if side == "top":
        print(tens_line)
        print(digits_line)
    if side == "bottom":
        print(digits_line)
        print(tens_line)

def print_board() -> None:
    # Coordinates on top
    print_x_coordinates("top")

    # Board
    board = generate_board()
    for y in range(BOARD_HEIGHT):
        print(f" {str(y).ljust(3)}", end="")
        for x in range(BOARD_WIDTH):
            print(board[x][y], end="")
        print()

    # Coordinates at the bottom
    print_x_coordinates("bottom")

print_board()
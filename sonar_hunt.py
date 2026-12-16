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

def generate_board() -> list:
    """
    Generates initial board to be displayed.
    """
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
    """
    Helper function which prints x coordinates on top or bottom of board.
    There is a tens row (going from 1 to 5) and digits row (0-9 * 6).
    This formatting is implemented to avoid issues with unequal ocean cell sizes.
    Top row is tens first, then digits, bottom row is digits first, then thens.

    Parameters:
    side: str - Whether it is a top row or a bottom row.
    """
    # Tens line
    tens_line: str = " " * 5 # Initial space on left
    for i in range(1, 6):
        tens_line += " " * 9 + str(i)
     
    # Digits line
    digits_line: str = (" " * 4) + ("0123456789" * 6)

    if side == "top":
        print(tens_line)
        print(digits_line)
    if side == "bottom":
        print(digits_line)
        print(tens_line)

def print_board() -> None:
    """
    Prints the current board.
    """
    # Coordinates on top
    print_x_coordinates("top")

    # Board
    board: list = generate_board()
    for y in range(BOARD_HEIGHT):
        print(f" {str(y).ljust(3)}", end="")
        for x in range(BOARD_WIDTH):
            print(board[x][y], end="")
        print()

    # Coordinates at the bottom
    print_x_coordinates("bottom")

def generate_chests(num_of_chests: int) -> list:
    """
    Generates a list of tresure chest coordinate pairs.
    Each coordinate pair is a list of two int values.
    
    Parameters:
    num_of_chests: int - The number of coordinate pairs to generate.

    Returns:
    A list of chest coordinate pairs.
    """
    chests: list = []
    while len(chests) < num_of_chests:
        chest: list = [random.randint(0, 59), random.randint(0, 14)]
        if chest not in chests:
            chests.append(chest)
    return chests

def check_move(x: int, y: int) -> bool:
    """
    Check if coordinates are on board (0-59 for x axis, 0-14 for y axis).

    Returns true or false.
    """
    return 0 <= x <= 59 and 0 <= y <= 14 

print_board()
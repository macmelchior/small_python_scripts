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

def place_move(board: list, chests: list, x: int, y: int):
    # Initialize the variable for smallest distance. 
    # Give it unrealistic value so first evaluation is always True
    smallest_distance = 100

    for chest in chests:
        # Calculate distance from sonar to chest using the Pythagorean theorem
        a = x - chest[0]
        b = y - chest[1]
        c = math.sqrt(a** 2 + b ** 2)
        # Assign to smallest distance variable
        if c < smallest_distance:
            smallest_distance = c

        # Check if sonar hit the treasure
        if smallest_distance == 0:
            chests.remove(chest)
            return "You have found a sunken treasure chest!"
        else:
            if smallest_distance < 10:
                board[x][y] = str(smallest_distance)
                return f"Treasure detected at distance of {smallest_distance} from the sonar."
            else:
                board[x][y] = "X"
                return "No treasure chest within sonar range."

def enter_player_move(previous_moves: list) -> list[int]:
    print("Enter sonar coordinates separated by space (0-59 0-14): ")
    while True:
        user_input = input()
        if user_input.lower() == "quit":
            sys.exit()
        user_input = user_input.split()
        if len(user_input) == 2 and user_input[0].isdigit() and user_input[1].isdigit() and check_move(int(user_input[0]), int(user_input[1])):
            if [int(user_input[0]), int(user_input[1])] in previous_moves:
                print(f"Sonar already placed at {user_input[0]}, {user_input[1]}")
                continue
            return [int(user_input[0]), int(user_input[1])]

print_board()
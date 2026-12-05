"""
chessboard_checker.py
A simple script which checks validity of a chessboard stored in a dict data type.
Example:
board = {'h1': 'bKing', 'c6': 'wQueen', 'g2': 'bBishop', 'h5': 'bQueen', 'e3': 'wKing', 'e4': 'wKnight'}

Rules:
A valid board will have exactly one black king and exactly one white king. 
Each player can have at most 16 pieces, of which only eight can be pawns, and all pieces must be on a valid square from '1a' to '8h'. That is, a piece can’t be on square '9z'. 
The piece names should begin with either a 'w' or a 'b' to represent white or black, followed by 'pawn', 'knight', 'bishop', 'rook', 'queen', or 'king'. 
"""

def is_valid_chessboard(board: dict) -> bool:
    # get total count and by piece count
    count_valid: bool = False
    count: dict = {
        "total_pieces_w": 0,
        "total_pieces_b": 0
        }
    for piece in board.values():
        # todo: count by color
        count.setdefault(piece, 0)
        count[piece] += 1
        count["total_pieces"] += 1
    if (count["total_pieces"] <= 16 and
        count["bKing"] == 1 and 
        count["wKing"] == 1 and
        count.get("wPawn", 0) <= 8 and
        count.get("bPawn"), 0 <= 8):
        count_valid = True

    # check name validity
    names_valid: bool = True
    for piece in board.values():
        if piece[0] not in ["w", "b"] or piece[1:] not in ["Pawn", "Knight", "Bishop", "Rook", "Queen", "King"]:
            names_valid = False
            break

    # check square validity
    squares_valid: bool = True
    squares: list = list(board.keys())
    valid_squares: list = [
        'a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'a7', 'a8',
        'b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7', 'b8',
        'c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8',
        'd1', 'd2', 'd3', 'd4', 'd5', 'd6', 'd7', 'd8',
        'e1', 'e2', 'e3', 'e4', 'e5', 'e6', 'e7', 'e8',
        'f1', 'f2', 'f3', 'f4', 'f5', 'f6', 'f7', 'f8',
        'g1', 'g2', 'g3', 'g4', 'g5', 'g6', 'g7', 'g8',
        'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'h7', 'h8'
        ]
    for square in squares:
        if square not in valid_squares:
            squares_valid = False
            break

    return count_valid and names_valid and squares_valid

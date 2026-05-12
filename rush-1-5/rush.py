"""
rush-1-5/rush.py

Draws a hollow rectangle outline using character-based graphics.
'A' sits at top-left and bottom-right corners, 'C' at top-right
and bottom-left corners, and all other border cells use 'B'.

Usage:
    python3 rush.py <width> <height>

Example:
    python3 rush.py 5 3
"""

import sys


def get_char(row, col, x, y):
    """
    Determine the character to display at a given grid position.

    Args:
        row (int): Current row index (0-based)
        col (int): Current column index (0-based)
        x   (int): Total width of the rectangle
        y   (int): Total height of the rectangle

    Returns:
        str: Single character representing the cell
    """
    is_top    = row == 0
    is_bottom = row == y - 1
    is_left   = col == 0
    is_right  = col == x - 1

    # Diagonal corners — 'A' at top-left and bottom-right
    if is_top and is_left:
        return "A"
    if is_bottom and is_right:
        return "A"

    # Diagonal corners — 'C' at top-right and bottom-left
    if is_top and is_right:
        return "C"
    if is_bottom and is_left:
        return "C"

    # All remaining border cells
    if is_top or is_bottom or is_left or is_right:
        return "B"

    # Interior — empty space
    return " "


def rush(x, y):
    """
    Print a hollow rectangle of dimensions x (width) by y (height).

    Prints 'Invalid size' to stderr and returns early if either
    dimension is zero or negative.

    Args:
        x (int): Width of the rectangle
        y (int): Height of the rectangle
    """
    # Guard: reject non-positive dimensions
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    # Build and print each row using a generator for efficiency
    for row in range(y):
        print(''.join(get_char(row, col, x, y) for col in range(x)))


if __name__ == "__main__":
    # Expect exactly two arguments: width and height
    if len(sys.argv) != 3:
        print("Invalid size", file=sys.stderr)
    else:
        try:
            rush(int(sys.argv[1]), int(sys.argv[2]))
        except ValueError:
            # Non-integer arguments are treated as invalid input
            print("Invalid arguments", file=sys.stderr)

# shapes-cli-py

Terminal-based rectangle drawing assignments implemented in Python.
Each assignment renders a hollow rectangle using different character styles via character-based graphics.

## Structure

```
shapes-cli-py/
├── rush-1-1/       # Corners: 'o'  | Edges: '-' and '|'
│   └── rush.py
├── rush-1-2/       # Corners: '/' and '\' | Edges: '*'
│   └── rush.py
├── rush-1-3/       # Top corners: 'A' | Bottom corners: 'C' | Edges: 'B'
│   └── rush.py
├── rush-1-4/       # Left corners: 'A' | Right corners: 'C' | Edges: 'B'
│   └── rush.py
└── rush-1-5/       # Diagonal corners: 'A' and 'C' | Edges: 'B'
    └── rush.py
```

## Usage

Each assignment can be run directly from the terminal:

```bash
python3 rush.py <width> <height>
```

## Examples

**rush-1-1** — `python3 rush.py 5 3`
```
o---o
|   |
o---o
```

**rush-1-2** — `python3 rush.py 5 3`
```
/***\
*   *
\***/
```

**rush-1-3** — `python3 rush.py 5 3`
```
ABBBA
B   B
CBBBC
```

**rush-1-4** — `python3 rush.py 5 3`
```
ABBBC
B   B
ABBBC
```

**rush-1-5** — `python3 rush.py 5 3`
```
ABBBC
B   B
CBBBA
```

## Error Handling

Invalid input prints `Invalid size` to stderr and exits cleanly:
Invalid arguments prints `Invalid arguments` to stderr and exits cleanly:

```bash
python3 rush.py -1 5   # Invalid size
python3 rush.py 0 3    # Invalid size
python3 rush.py abc 3  # Invalid arguments
python3 rush.py 5 abc  # Invalid arguments
```

## Requirements

Python 3.x — no external dependencies

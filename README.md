# Software Sauna Code Challenge

A small Python project that walks through ASCII maps from a starting point `@` to an end `x`, collecting letters and returning the full walked path and the sequence of encountered letters.

## Prerequisites
- Python 3.10+
- Optional: virtual environment for isolation

## Getting Started

1) Clone/download this repository and change into the project directory.

2) (Optional) Create and activate a virtual environment:
- macOS/Linux:
  - `python3 -m venv .venv`
  - `source .venv/bin/activate`
- Windows (PowerShell):
  - `py -3 -m venv .venv`
  - `.venv\Scripts\Activate.ps1`

3) Install dependencies:
- `pip install -r requirements.txt`

## Running the program
The entry point is `main.py`. It expects a path to a text file containing the ASCII map.

Example maps are provided in the `maps/` directory. To run with a sample map:

- macOS/Linux:
  - `python3 main.py maps/map.txt`
- Windows:
  - `py -3 main.py maps\map.txt`

The program prints two lines to standard output:
1. The full path walked (including `-`, `|`, `+`, letters, `@`, and `x`).
2. The letters encountered in the order they are first visited.

Example:
```
@---A---+|C|+---+|+-B-x
ACB
```

## Running tests
This project uses `pytest`.

- Run all tests (verbose):
  - `pytest -v`
- Run all tests (quiet):
  - `pytest -q`

## Project structure
```
software-sauna-code-challenge/
├── direction.py        # Direction helper for movement (horizontal/vertical and perpendiculars)
├── grid.py             # Grid and Point types; bounds checking, symbol validation, scanning
├── path_walker.py      # Core walking logic; validates map and traverses paths
├── main.py             # CLI entry point: reads a map file, prints path and letters
├── maps/               # Sample and invalid map files used for manual runs and tests
├── requirements.txt    # Project and test dependencies (install with pip -r)
└── tests/              # Pytest test suite (acceptance and unit tests)
```

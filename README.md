# Advent of Code 2021, Day 4 (Giant Squid)

My solution to <https://adventofcode.com/2021/day/4>

The puzzle is a game of bingo. Part 1 finds the first board to win and prints its score. Part 2 finds the last board to win and prints its score.

## Setup

```
poetry install
```

## Run

Reads `input.txt` and prints both answers, the first winner's score followed by the last winner's score:

```
poetry run python main.py
```

## Tests and type checks

```
poetry run pytest
poetry run mypy .
```

## Layout

- `board.py`: `Board`, an immutable 5x5 grid.
- `parsing.py`: `Parser`, converts the raw text into draws and boards.
- `game.py`: `Game`, win detection and scoring.
- `main.py`: entry point that reads the input, parses it, scores, and prints the answers.

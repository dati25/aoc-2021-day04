from pathlib import Path

from game import Game
from parsing import Parser


def main() -> None:
    text = Path("input.txt").read_text()
    draws, boards = Parser().parse(text=text)
    game = Game(draws=draws, boards=boards)

    print(game.first_winner_score)
    print(game.last_winner_score)


if __name__ == "__main__":
    main()

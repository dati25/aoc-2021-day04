from pathlib import Path

from game import Game
from parsing import Parser
from scoring import Scorer


def main() -> None:
    text = Path("input.txt").read_text()
    draws, boards = Parser().parse(text=text)
    game = Game(draws=draws, boards=boards)
    scorer = Scorer()

    print(scorer.first_winner_score(game=game))
    print(scorer.last_winner_score(game=game))


if __name__ == "__main__":
    main()

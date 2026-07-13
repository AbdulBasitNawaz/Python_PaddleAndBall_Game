"""Entry point for Pong game."""

from game import PongGame


def main():
    """Initialize and run the Pong game."""
    game = PongGame()
    game.run()


if __name__ == "__main__":
    main()
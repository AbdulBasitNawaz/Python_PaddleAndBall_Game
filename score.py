"""Score module for Pong game."""

from turtle import Turtle


class Scoreboard(Turtle):
    """Manages and displays the game score."""

    FONT = ("Courier", 24, "normal")
    SCORE_POSITION = (0, 260)

    def __init__(self):
        super().__init__()
        self.speed(0)
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(self.SCORE_POSITION)
        self.score_a = 0
        self.score_b = 0
        self._update_display()

    def _update_display(self):
        """Redraw the score display."""
        self.clear()
        self.write(
            "Player 1: {} Player 2: {}".format(self.score_a, self.score_b),
            align="center",
            font=self.FONT
        )

    def increment_a(self):
        """Increment Player 1's score."""
        self.score_a += 1
        self._update_display()

    def increment_b(self):
        """Increment Player 2's score."""
        self.score_b += 1
        self._update_display()
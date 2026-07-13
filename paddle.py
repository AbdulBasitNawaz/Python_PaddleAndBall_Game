"""Paddle module for Pong game."""

from turtle import Turtle


class Paddle(Turtle):
    """Represents a paddle in the Pong game."""

    SPEED = 20
    SHAPE_DIMENSIONS = (1, 5)
    WALL_CLAMP_MIN = -238
    WALL_CLAMP_MAX = 240

    def __init__(self, x_position, color="white"):
        super().__init__()
        self.shape("square")
        self.color(color)
        self.shapesize(
            stretch_len=self.SHAPE_DIMENSIONS[0],
            stretch_wid=self.SHAPE_DIMENSIONS[1]
        )
        self.penup()
        self.goto(x_position, 0)

    def move_up(self):
        """Move the paddle up by the defined speed."""
        new_y = self.ycor() + self.SPEED
        self.sety(self._clamp_y(new_y))

    def move_down(self):
        """Move the paddle down by the defined speed."""
        new_y = self.ycor() - self.SPEED
        self.sety(self._clamp_y(new_y))

    def _clamp_y(self, y):
        """Clamp the y-coordinate within the wall bounds."""
        return max(self.WALL_CLAMP_MIN, min(self.WALL_CLAMP_MAX, y))
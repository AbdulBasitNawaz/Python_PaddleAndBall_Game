from turtle import Turtle


class Ball(Turtle):

    MOVE_SPEED = 2
    PADDLE_BOUNCE_X = 340

    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.goto(0, 0)
        self.dx = self.MOVE_SPEED
        self.dy = -self.MOVE_SPEED

    def move(self):
        """Move the ball by its velocity."""
        self.setx(self.xcor() + self.dx)
        self.sety(self.ycor() + self.dy)

    def bounce_wall(self, top_bound, bottom_bound):
        """Bounce off top or bottom walls."""
        if self.ycor() > top_bound:
            self.sety(top_bound)
            self.dy *= -1
        elif self.ycor() < bottom_bound:
            self.sety(bottom_bound)
            self.dy *= -1

    def bounce_paddle(self, paddle_x, direction):
        """Bounce off a paddle at the given x-position."""
        if abs(self.xcor() - paddle_x) < 10:
            self.setx(paddle_x)
            self.dx *= -direction

    def reset_position(self):
        """Reset ball to the center."""
        self.goto(0, 0)
        self.dx *= -1
"""Game module for Pong game."""

import pygame
from turtle import Screen

from paddle import Paddle
from ball import Ball
from score import Scoreboard


class PongGame:
    """Main game controller for Pong."""

    WINDOW_WIDTH = 800
    WINDOW_HEIGHT = 600
    WINDOW_BG_COLOR = "black"
    WINDOW_TITLE = "Pong by TokyoEDTech"
    FPS = 90
    PADDLE_COLOR = "white"
    PADDLE_A_X = -350
    PADDLE_B_X = 350

    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.screen = self._setup_screen()
        self.scoreboard = Scoreboard()
        self.paddle_a = Paddle(self.PADDLE_A_X, self.PADDLE_COLOR)
        self.paddle_b = Paddle(self.PADDLE_B_X, self.PADDLE_COLOR)
        self.ball = Ball()
        self._setup_controls()

    def _setup_screen(self):
        """Initialize the game window."""
        screen = Screen()
        screen.title(self.WINDOW_TITLE)
        screen.bgcolor(self.WINDOW_BG_COLOR)
        screen.setup(width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT)
        screen.tracer(0)
        return screen

    def _setup_controls(self):
        """Bind keyboard controls."""
        self.screen.listen()
        self.screen.onkeypress(self.paddle_a.move_up, "w")
        self.screen.onkeypress(self.paddle_a.move_down, "s")
        self.screen.onkeypress(self.paddle_b.move_up, "Up")
        self.screen.onkeypress(self.paddle_b.move_down, "Down")

    def _check_paddle_collision(self):
        """Handle ball-paddle collisions."""
        if self._ball_near_paddle(self.paddle_b, self.PADDLE_B_X):
            self.ball.dx *= -1
            self.ball.setx(self.ball.PADDLE_BOUNCE_X)
        if self._ball_near_paddle(self.paddle_a, self.PADDLE_A_X):
            self.ball.dx *= -1
            self.ball.setx(-self.ball.PADDLE_BOUNCE_X)

    def _ball_near_paddle(self, paddle, paddle_x):
        """Check if ball is colliding with a paddle."""
        return (
            abs(self.ball.xcor() - paddle_x) < 10 and
            abs(self.ball.ycor() - paddle.ycor()) < 40
        )

    def _check_scoring(self):
        """Handle scoring when ball passes a paddle."""
        if self.ball.xcor() > 390:
            self.scoreboard.increment_a()
            self.ball.reset_position()
        elif self.ball.xcor() < -390:
            self.scoreboard.increment_b()
            self.ball.reset_position()

    def update(self):
        """Update game state for one frame."""
        self.screen.update()
        self.clock.tick(self.FPS)
        self.ball.move()
        self.ball.bounce_wall(290, -290)
        self._check_paddle_collision()
        self._check_scoring()

    def run(self):
        """Start the game loop."""
        while True:
            self.update()
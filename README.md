<h1 align="center"> Classic Python Pong Game </h1>

<p align="center">
  <strong>A polished, retro-inspired two-player Pong game built using Python, Turtle Graphics, and Pygame.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Badge" />
  <img src="https://img.shields.io/badge/Pygame-38A246?style=for-the-badge&logo=pygame&logoColor=white" alt="Pygame Badge" />
  <img src="https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows Badge" />
  <img src="https://img.shields.io/badge/GIT-E44C30?style=for-the-badge&logo=git&logoColor=white" alt="Git Badge" />
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge" alt="MIT License Badge" />
</p>

---

<h2 align="center"> Features</h2>

*   **Classic Gameplay**: Seamless physics, wall bounces, paddle collision detection, and score tracking.
*   **Two-Player Support**: Fully localized inputs for head-to-head match-ups.
*   **Precision Control & Smooth FPS**: Leverages `pygame` clocks to achieve stable frame pacing (90 FPS limit) for extremely responsive controls.
*   **Clamped Paddles**: Zero clipping or escaping the screen borders.
*   **Retro Visuals**: Clean vector-styled turtle shapes mimicking the original 1970s arcade machine.

---

<h2 align="center">🛠️ Tech Stack</h2>

*   **Language**: **Python 3**
*   **Graphics Engine**: **Turtle** (built-in standard library for canvas render)
*   **Clock Controller**: **Pygame** (used to maintain steady and fair framerate across systems)

---

<h2 align="center"> Game Controls</h2>

<div align="center">

| Player | Up Key | Down Key | Control Side |
| :---: | :---: | :---: | :---: |
| **Player 1** | <kbd>W</kbd> | <kbd>S</kbd> | Left Paddle |
| **Player 2** | <kbd>▲ Up Arrow</kbd> | <kbd>▼ Down Arrow</kbd> | Right Paddle |

</div>

---

<h2 align="center"> Quick Start</h2>

### Prerequisites
Make sure you have Python 3 and `pygame` installed. You can install Pygame via pip:
```bash
pip install pygame
```

### Running the Game
To start the game, navigate to the project directory and execute the entry point script:
```bash
python main.py
```

---

<h2 align="center">📂 File Structure</h2>

```
Python Gaming/
├── main.py        # Entry point of the program
├── game.py        # Main game loop and collision handling
├── paddle.py      # Paddle class and movement constraints
├── ball.py        # Ball movement, velocity, and bounce rules
├── score.py       # Scoreboard render and tracking logic
└── README.md      # Game documentation
```

---

<h2 align="center">📜 License</h2>

This project is licensed under the MIT License. Feel free to clone, edit, and modify as you please!

# Tic Tac Toe Game

A modern **Tic Tac Toe** game developed using **Python** and **Pygame** featuring a neon-themed graphical user interface with support for both **Player vs Player** and **Player vs AI** game modes.

---

## Screenshots

### Home Screen

![Home Screen](images/home_screen.png)

### Gameplay

![Gameplay](images/gameplay_screen.png)

### Winner Screen

![Winner Screen](images/winner_screen.png)

---

## Features

- 🎮 Player vs Player mode
- 🤖 Player vs AI mode
- 👤 Custom player names
- 💡 Neon-themed graphical interface
- 🔄 Restart game option
- ❌ Exit game option
- 🏆 Automatic winner detection
- 🤝 Draw detection
- ⚡ Smooth gameplay using Pygame

---

## Technologies Used

- Python
- Pygame

---

## Project Structure

```
Tic-Tac-Toe/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── .venv/ (not uploaded)
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Tic-Tac-Toe.git
```

Move into the project directory:

```bash
cd Tic-Tac-Toe
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

### Windows

```bash
.\.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install the required package:

```bash
pip install -r requirements.txt
```

---

## Running the Game

```bash
python main.py
```

---

## How to Play

### Player vs Player

- Enter both player names.
- Players take turns placing **X** and **O**.
- First player to complete a row, column, or diagonal wins.

### Player vs AI

- Enter your name.
- Play against the computer.
- The AI selects random valid moves.

---

## Controls

- **Mouse Click** – Select game mode and place your mark.
- **Keyboard** – Enter player names.
- **Enter** – Confirm player name.
- **Restart** – Start a new game after completion.
- **Exit** – Close the application.

---

## Game Rules

- The game is played on a **3 × 3** board.
- Players alternate turns.
- Three matching symbols in a row, column, or diagonal wins the game.
- If all cells are filled without a winner, the game ends in a draw.

---

## Future Improvements

- Minimax AI with unbeatable gameplay
- Difficulty levels
- Sound effects and background music
- Scoreboard
- Animations
- Online multiplayer
- Game timer

---

## License

This project is developed for educational and learning purposes.

---

## Author

Developed by **Grishma Parulekar & Nikhil Joglekar** using **Python** and **Pygame**.
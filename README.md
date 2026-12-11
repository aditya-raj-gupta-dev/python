# 🐍 Snake Game — with Pygame

Classic Snake game built in **Python 3 + Pygame** featuring a **Modern Ocean Slate** theme, rounded visuals, persistent high score tracking, and dynamic speed scaling. The player steers the snake to eat food, grow longer, and beat the saved high score without hitting the walls or itself.

---

## 🎮 Demo / Gameplay

| Action | Key |
| :--- | :--- |
| Snake Up | `↑` Arrow Key |
| Snake Down | `↓` Arrow Key |
| Snake Left | `←` Arrow Key |
| Snake Right | `→` Arrow Key |
| Restart (After Game Over) | `R` |
| Quit (After Game Over) | `Q` |
| Close Window | `X` Button |

**Rules:**
- Eating food gives **+10 Score** and **+1 Length**
- Hitting any wall → **Game Over**
- Hitting the snake's own body → **Game Over**
- Immediate 180° reverse move is blocked (e.g., while moving Right, pressing Left is ignored)

---

## ✨ Features

- [x] **15 × 15 Grid** (`600 × 600` pixel window)
- [x] **Modern Ocean Slate Theme** — Deep Slate Navy background, Sky/Ocean Blue rounded snake segments, Coral Red rounded food, and Warm Gold record highlights
- [x] **Persistent High Score** — Automatically saves and loads the all-time high score using `highscore.txt`
- [x] **Live HUD Bar** — Displays real-time `Score`, `High Score`, and current `Speed (FPS)` at the top of the screen
- [x] **Dynamic Speed Scaling** — Starts at **5 FPS** and increases by `+1 FPS` every 30 points (up to **20 FPS** max)
- [x] **Input Buffering (`next_direction`)** — Prevents accidental self-collision when pressing two direction keys quickly within a single frame
- [x] **Translucent Game Over Overlay** — Shows `Final Score`, `NEW HIGH SCORE!` banner (when a record is broken), and instant restart (`R`) or quit (`Q`) controls

> **Note:** The original problem statement specified a `10 × 10` grid (`x` and `y` from `0` to `9`). For smoother gameplay, this implementation uses a **`15 × 15`** grid starting at `(7, 7)`. Core movement, scoring, and collision logic remain identical.

---

## 🛠️ Tech Stack

| Item | Details |
| :--- | :--- |
| **Language** | Python 3 |
| **Library** | Pygame |
| **File Storage** | Plain Text (`highscore.txt`) |
| **Concepts Used** | Game Loop, Lists & Tuples, Coordinate Grid, Event Handling, Input Buffering, Collision Detection, File I/O |

---

## 📁 Project Structure

```text
Snake-Game/
│
├── snake_game.py       # Main game file (entire game logic & UI in a single .py file)
├── highscore.txt       # Auto-generated file storing the highest score across sessions
└── README.md           # Project documentation
```

---

## 🚀 How to Run

### 1. Install Python
Python 3.8+ is required. Verify your installation:
```bash
python --version
```

### 2. Install Pygame
```bash
pip install pygame
```

### 3. Run the Game
```bash
python snake_game.py
```
The game window (**"Snake game with aditya"**) will open. Use the arrow keys to play.

---

## 🧠 How It Works (Logic)

The codebase is modularized into clean helper functions (`load_high_score()`, `save_high_score()`, `reset_game()`, and `main()`):

```python
# Snake starts at the center of the 15x15 grid
snake = [(7, 7)]

# In every frame:
# 1. Lock in buffered direction (next_direction) to prevent rapid double-key self-collision
# 2. Calculate new head coordinate:
#    RIGHT -> x + 1, LEFT -> x - 1, UP -> y - 1, DOWN -> y + 1
# 3. Check wall boundaries (0 to 14) and self-collision -> trigger Game Over if hit
# 4. Insert new head at index 0
# 5. If new head == food -> score += 10, update highscore.txt if beaten, spawn new food (keep tail)
#    Else -> pop last segment (snake moves forward without growing)
```

| Concept | Where It Is Used |
| :--- | :--- |
| **List** | Stores the snake's body segments in order from head to tail |
| **Tuple / Coordinates** | `(x, y)` grid position of each snake segment and the food |
| **File Handling (`with open`)** | Reads/writes persistent high score in `highscore.txt` with error handling |
| **Input Buffering** | Uses `next_direction` so only one valid turn executes per frame |
| **Conditionals** | Wall/self collision, food consumption, new high score check, and reverse-move prevention |
| **Random (`randint`)** | Spawns food at random coordinates outside the snake's body |

---

## 🧪 Test Cases (As Per Problem Statement)

The problem statement's reference test cases assume a `10 × 10` grid, starting at `(5, 5)` moving Right, with the first food placed at `(7, 5)`. This implementation follows the exact same state-transition rules:

### Test Case 1: Normal Input
| Input | Expected Output |
| :--- | :--- |
| Moves: `R, R` | Head moves `(6, 5)` → Food eaten at `(7, 5)`!<br>Score: `10` \| Length: `2` \| Head: `(7, 5)` |

### Test Case 2: Boundary / Wall Collision
| Input | Expected Output |
| :--- | :--- |
| Moves: `R, R, R, R, R` | Food eaten at `(7, 5)` (`Score: 10`), advances through `(8, 5)` and `(9, 5)`<br>Wall hit at `(10, 5)` → **Game Over!** Final Score: `10` |

### Test Case 3: Invalid Input
| Input | Expected Output |
| :--- | :--- |
| `(a)` Key: `X` | Ignored — only Arrow keys control direction during active play |
| `(b)` Key: `L` (while moving `RIGHT`) | Reverse move blocked (`direction != 'RIGHT'`) — snake continues moving Right |

### Test Case 4: Multi-Direction Valid Movement
| Input | Expected Output |
| :--- | :--- |
| Moves: `R, R, U, U` | Food eaten at `(7, 5)` (`Score: 10`), turns Up twice<br>Snake: `[(7, 3), (7, 4)]` \| Length: `2` \| Head: `(7, 3)` |

---

## ⚙️ Game Settings (Customizable Constants)

All core dimensions, file paths, and theme colors can be adjusted at the top of `snake_game.py`:

```python
GRID_WIDTH, GRID_HEIGHT, CELL_SIZE = 15, 15, 40   # 600x600 window
HIGHSCORE_FILE = "highscore.txt"                  # High score persistence file

# Theme Colors (RGB)
BG_COLOR   = (15, 23, 42)     # Deep Slate Navy
GRID_COLOR = (30, 41, 59)     # Soft Slate Grid
SNAKE_HEAD = (56, 189, 248)   # Crisp Sky Blue
SNAKE_BODY = (2, 132, 199)    # Ocean Blue
FOOD_COLOR = (251, 113, 133)  # Coral Red
TEXT_WHITE = (248, 250, 252)  # Clean White
GOLD_TEXT  = (250, 204, 21)   # Warm Gold

# Dynamic Speed Formula:
# current_fps = min(5 + (score // 30), 20)
```

---

## 📝 Bare Minimum Requirements — Checklist

- [x] Solution in Python 3, in one `.py` file, with a Pygame window
- [x] Snake stored as a list of coordinates, moving one cell at a time in the game loop
- [x] Random food generation outside the snake, increasing length and score when eaten
- [x] Wall collision and self-collision detection with a Game Over screen showing Final Score & High Score
- [x] Arrow key controls with immediate reverse-move protection

---

## 👨‍💻 Author

**Aditya Raj Gupta**  
B.Tech CSE

---

## 📄 License

This project is created for college assignment and learning purposes. Free to use and modify.

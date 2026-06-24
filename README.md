# Escape the Maze

**Made by Paola Trombetta**

## Project Description

**Escape the Maze** is a small arcade-style maze game inspired by classic maze videogames, especially games similar to Pac-Man.

The player controls a character inside a maze. The goal is to collect all the objects in each level, avoid the enemies, and reach the exit. The exit opens only when all the collectible objects have been collected.

The game includes **three levels**, each with increasing difficulty.

---

## Game Objective

The main objective of the game is to:

1. collect all the objects in the maze;
2. avoid the enemies;
3. reach the exit;
4. complete all three levels.

The player wins the game after completing the third level.

---

## Game Structure

The game includes:

* a start menu;
* three playable levels;
* a score system;
* a lives system;
* a pause screen;
* a Game Over screen;
* a final victory screen;
* sound effects and background music;
* an option to turn the sound on or off.

---

## Levels

The game is divided into three levels.

### Level 1 — Green Gate

This is the first level of the game.
It introduces the player to the basic mechanics: movement, collecting objects, avoiding enemies, and finding the exit.

### Level 2 — Shadow Halls

This is the intermediate level.
The maze structure is slightly simpler to make the game more playable, but the enemies become more dangerous.

### Level 3 — Red Core

This is the final level.
It is more difficult and has faster enemies, creating a stronger arcade challenge.

---

## Main Game Mechanics

### Player Movement

The player moves inside a grid-based maze.

The character can move in four directions:

* up;
* down;
* left;
* right.

The player cannot move through walls.

---

### Collectible Objects

The collectible objects are placed inside the maze.

When the player collects an object:

* the object disappears from the map;
* the score increases;
* a sound effect is played.

When all objects have been collected, the exit opens.

---

### Enemies

Enemies move automatically inside the maze.

They become faster in the next levels, making the game progressively more difficult.

If an enemy touches the player, the player loses one life.

---

### Lives System

The player has **3 lives**.

When the player is hit by an enemy:

* one life is lost;
* the player stays in the same position;
* the collected objects remain collected;
* the player becomes temporarily invulnerable.

During invulnerability, the player character blinks to show that it cannot lose another life immediately.

If the player loses all lives, the **Game Over** screen appears.

---

### Restart System

If the player loses all lives in any level, the next attempt starts again from level 1.

For example:

* if the player loses in level 1, they restart from level 1;
* if the player loses in level 2, they restart from level 1;
* if the player loses in level 3, they restart from level 1.

When the player completes a level and reaches the next one, the lives return to **3**.

---

### Score System

The score increases when the player collects objects and completes levels.

The game also keeps track of the **High Score**, which represents the highest score reached during the current game session.

---

## Controls

### Keyboard Controls

| Key             | Action         |
| --------------- | -------------- |
| Up Arrow / W    | Move up        |
| Down Arrow / S  | Move down      |
| Left Arrow / A  | Move left      |
| Right Arrow / D | Move right     |
| P               | Pause / Resume |

### Mouse Controls

In the main menu, the player can click the following buttons:

| Button       | Action                   |
| ------------ | ------------------------ |
| START GAME   | Start the game           |
| SOUND ON/OFF | Turn the sound on or off |
| EXIT         | Exit the game            |

---

## Libraries Used

The project uses only:

* **PgZero**
* **random**

PgZero automatically provides objects such as:

* `Actor`
* `screen`
* `keyboard`
* `sounds`

---

## How to Run the Game

To run the game, PgZero must be installed.

The main file of the project is:

```text
main.py
```

To start the game, use the command:

```bash
pgzrun main.py
```

---

## Project Folder Structure

The project should have a structure similar to this:

```text
escape-the-maze/
│
├── main.py
│
├── images/
│   ├── player_idle_0.png
│   ├── player_idle_1.png
│   ├── player_walk_0.png
│   ├── player_walk_1.png
│   ├── player_walk_2.png
│   ├── enemy_idle_0.png
│   ├── enemy_idle_1.png
│   ├── enemy_walk_0.png
│   ├── enemy_walk_1.png
│   ├── enemy_walk_2.png
│   ├── gem_0.png
│   ├── gem_1.png
│   ├── floor_0.png
│   ├── floor_1.png
│   ├── floor_2.png
│   ├── wall_0.png
│   ├── wall_1.png
│   ├── wall_2.png
│   ├── exit_open.png
│   ├── exit_closed.png
│   ├── button_small.png
│   ├── button_wide.png
│   ├── result_panel.png
│   └── menu_backdrop.png
│
└── sounds/
    ├── confirm.wav
    ├── hit.wav
    ├── pickup.wav
    ├── step.wav
    └── cave_loop.wav
```

---

## Image Files

All image files must be placed inside the `images/` folder.

PgZero automatically loads images from this folder.
For this reason, the `.png` extension is not written inside the code.

Example:

```python
Actor("player_idle_0")
```

refers to the file:

```text
images/player_idle_0.png
```

---

## Sound Files

All sound files must be placed inside the `sounds/` folder.

PgZero automatically loads sounds from this folder.

Example:

```python
sounds.pickup.play()
```

refers to the file:

```text
sounds/pickup.wav
```

---

## Level Design Logic

The levels are created using text strings.

Each symbol represents a different element of the map:

| Symbol | Meaning                  |
| ------ | ------------------------ |
| `#`    | Wall                     |
| `P`    | Player starting position |
| `E`    | Enemy                    |
| `G`    | Collectible object       |
| `X`    | Exit                     |
| `.`    | Free floor tile          |

This system makes it simple to edit the existing levels or create new ones.

---

## Game States

The game uses different states to manage each screen and phase of the game.

| State         | Meaning                   |
| ------------- | ------------------------- |
| `menu`        | Main menu                 |
| `level_intro` | Level introduction screen |
| `playing`     | Game is running           |
| `paused`      | Game is paused            |
| `lost`        | Game Over                 |
| `won`         | Final victory             |

---

## Conclusion

**Escape the Maze** is a simple but complete arcade maze game.

The project includes:

* player movement;
* wall collision;
* enemy collision;
* collectible objects;
* level progression;
* increasing difficulty;
* lives system;
* score system;
* audio management;
* menu and result screens.

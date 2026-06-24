import random


WIDTH = 800
HEIGHT = 600
TITLE = "Escape the Maze"

TILE = 48
GRID_LEFT = 40
GRID_TOP = 86

PLAYER_IDLE = ["player_idle_0", "player_idle_1"]
PLAYER_WALK = ["player_walk_0", "player_walk_1", "player_walk_2"]
ENEMY_IDLE = ["enemy_idle_0", "enemy_idle_1"]
ENEMY_WALK = ["enemy_walk_0", "enemy_walk_1", "enemy_walk_2"]
GEM_FRAMES = ["gem_0", "gem_1"]
FLOOR_IMAGES = ["floor_0", "floor_1", "floor_2"]
WALL_IMAGES = ["wall_0", "wall_1", "wall_2"]
LEVEL_NAMES = ["Green Gate", "Shadow Halls", "Red Core"]

BUTTONS = [
    ("start", (265, 214, 270, 56), "START GAME"),
    ("audio", (185, 292, 430, 56), "SOUND ON/OFF"),
    ("exit", (265, 370, 270, 56), "EXIT"),
]

LEVELS = [
    [
        "###############",
        "#P....G.......#",
        "#.###.....###.#",
        "#...#..#..#...#",
        "###.#..#..#.###",
        "#...#..G..#...#",
        "#.###.....###.#",
        "#.....#.......#",
        "#.E.G...E..E.X#",
        "###############",
    ],
    [
        "###############",
        "#P..#.....G...#",
        "#.#.#.......#.#",
        "#.#...###...#.#",
        "#.###.#.G.#...#",
        "#...E.#...#...#",
        "#.#...###...#.#",
        "#G..E....G#...#",
        "#.....E....E.X#",
        "###############",
    ],
    [
        "###############",
        "#P..G#.....E..#",
        "#.##.#.###.##.#",
        "#....#..G..#..#",
        "###..#.###.#.##",
        "#G...#..E..#..#",
        "#.###...##.#E.#",
        "#...E...#.....#",
        "#..G..E..G...X#",
        "###############",
    ],
]

state = "menu"
audio_enabled = True
music_started = False
level_index = 0
current_level = LEVELS[0]
score = 0
high_score = 0
lives = 3
pause_pressed = False
enemies = []
walls = set()
gems = set()
exit_cell = (13, 8)
game_time = 0
invulnerable_time = 0


def cell_center(cell_x, cell_y):
    return (
        GRID_LEFT + cell_x * TILE + TILE // 2,
        GRID_TOP + cell_y * TILE + TILE // 2,
    )


def tile_position(cell_x, cell_y):
    return GRID_LEFT + cell_x * TILE, GRID_TOP + cell_y * TILE


def point_hits_rect(point, rect):
    x, y = point
    rx, ry, width, height = rect
    return rx <= x <= rx + width and ry <= y <= ry + height


def can_enter(cell, can_use_exit=False):
    x, y = cell
    outside = y < 0 or y >= len(current_level) or x < 0 or x >= len(current_level[y])
    if outside or cell in walls:
        return False
    return cell != exit_cell or (can_use_exit and not gems)


def play_sound(name):
    if audio_enabled:
        getattr(sounds, name).play()


def sync_music():
    global music_started

    if audio_enabled and not music_started:
        sounds.cave_loop.set_volume(0.35)
        sounds.cave_loop.play(-1)
        music_started = True
    elif not audio_enabled:
        sounds.cave_loop.stop()
        music_started = False


class Character:
    def __init__(self, cell_x, cell_y, idle_frames, walk_frames, speed, can_exit=False):
        self.grid_x = cell_x
        self.grid_y = cell_y
        self.next_x = cell_x
        self.next_y = cell_y
        self.pixel_x, self.pixel_y = cell_center(cell_x, cell_y)
        self.start_x = self.pixel_x
        self.start_y = self.pixel_y
        self.target_x = self.pixel_x
        self.target_y = self.pixel_y
        self.idle_frames = idle_frames
        self.walk_frames = walk_frames
        self.speed = speed
        self.can_exit = can_exit
        self.progress = 0
        self.animation_time = 0
        self.moving = False
        self.actor = Actor(idle_frames[0], center=(self.pixel_x, self.pixel_y))

    def start_move(self, dx, dy):
        if self.moving:
            return False

        next_cell = (self.grid_x + dx, self.grid_y + dy)
        if not can_enter(next_cell, self.can_exit):
            return False

        self.next_x, self.next_y = next_cell
        self.start_x, self.start_y = self.pixel_x, self.pixel_y
        self.target_x, self.target_y = cell_center(*next_cell)
        self.progress = 0
        self.moving = True
        return True

    def stop_on_current_cell(self):
        self.moving = False
        self.next_x = self.grid_x
        self.next_y = self.grid_y
        self.pixel_x, self.pixel_y = cell_center(self.grid_x, self.grid_y)
        self.start_x, self.start_y = self.pixel_x, self.pixel_y
        self.target_x, self.target_y = self.pixel_x, self.pixel_y
        self.progress = 0
        self.actor.center = (self.pixel_x, self.pixel_y)

    def update(self, dt):
        self.animation_time += dt

        if self.moving:
            self.progress += self.speed * dt / TILE
            if self.progress >= 1:
                self.progress = 1
                self.moving = False
                self.grid_x, self.grid_y = self.next_x, self.next_y

            self.pixel_x = self.start_x + (self.target_x - self.start_x) * self.progress
            self.pixel_y = self.start_y + (self.target_y - self.start_y) * self.progress
            self.actor.center = (self.pixel_x, self.pixel_y)

        frames = self.walk_frames if self.moving else self.idle_frames
        speed = 8 if self.moving else 3
        self.actor.image = frames[int(self.animation_time * speed) % len(frames)]

    def draw(self):
        self.actor.draw()


class Enemy(Character):
    def __init__(self, cell_x, cell_y):
        super().__init__(cell_x, cell_y, ENEMY_IDLE, ENEMY_WALK, 125 + level_index * 25)
        self.pause = 0
        self.reset_pause()

    def reset_pause(self):
        self.pause = random.uniform(0.2 - level_index * 0.04, 0.8 - level_index * 0.12)

    def think(self, dt, target):
        self.update(dt)
        if self.moving:
            return

        self.pause -= dt
        if self.pause > 0:
            return

        dx = target.grid_x - self.grid_x
        dy = target.grid_y - self.grid_y
        directions = []

        if abs(dx) + abs(dy) <= 6 and random.random() < 0.7:
            if abs(dx) >= abs(dy) and dx != 0:
                directions.append((1 if dx > 0 else -1, 0))
            if dy != 0:
                directions.append((0, 1 if dy > 0 else -1))

        random_steps = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        random.shuffle(random_steps)
        directions.extend(random_steps)
        self.reset_pause()

        for dx, dy in directions:
            if self.start_move(dx, dy):
                return


hero = Character(1, 1, PLAYER_IDLE, PLAYER_WALK, 190, True)


def reset_level(new_index):
    global level_index, current_level, hero, enemies, walls, gems, exit_cell

    level_index = new_index
    current_level = LEVELS[level_index]
    enemies = []
    walls = set()
    gems = set()

    for y, row in enumerate(current_level):
        for x, tile in enumerate(row):
            if tile == "#":
                walls.add((x, y))
            elif tile == "P":
                hero = Character(x, y, PLAYER_IDLE, PLAYER_WALK, 190, True)
            elif tile == "E":
                enemies.append(Enemy(x, y))
            elif tile == "G":
                gems.add((x, y))
            elif tile == "X":
                exit_cell = (x, y)


def start_game():
    global state, score, lives, pause_pressed, invulnerable_time

    score = 0
    lives = 3
    pause_pressed = False
    invulnerable_time = 0
    reset_level(0)
    state = "playing"
    play_sound("confirm")
    sync_music()


def finish_game(result):
    global state, high_score

    if state in ["playing", "paused"]:
        high_score = max(high_score, score)
        state = result
        play_sound("hit" if result == "lost" else "pickup")


def advance_level_or_win():
    global score, lives, invulnerable_time, high_score

    score += 500 + level_index * 250
    high_score = max(high_score, score)
    invulnerable_time = 0

    if level_index == len(LEVELS) - 1:
        finish_game("won")
    else:
        lives = 3
        reset_level(level_index + 1)
        play_sound("confirm")


def handle_player_input():
    if hero.moving:
        return

    directions = [
        (keyboard.left or keyboard.a, -1, 0),
        (keyboard.right or keyboard.d, 1, 0),
        (keyboard.up or keyboard.w, 0, -1),
        (keyboard.down or keyboard.s, 0, 1),
    ]

    for pressed, dx, dy in directions:
        if pressed and hero.start_move(dx, dy):
            play_sound("step")
            return


def handle_pause_input():
    global pause_pressed, state

    if keyboard.p and not pause_pressed:
        state = "paused" if state == "playing" else "playing"
        pause_pressed = True
    elif not keyboard.p:
        pause_pressed = False


def character_cells(character):
    cells = {(character.grid_x, character.grid_y)}
    if character.moving:
        cells.add((character.next_x, character.next_y))
    return cells


def characters_touch(first, second):
    same_cell = character_cells(first) & character_cells(second)
    close_x = abs(first.pixel_x - second.pixel_x) < 30
    close_y = abs(first.pixel_y - second.pixel_y) < 30
    return same_cell or (close_x and close_y)


def check_enemy_hits():
    global lives, invulnerable_time

    if invulnerable_time > 0:
        return

    for enemy in enemies:
        if characters_touch(hero, enemy):
            hero.stop_on_current_cell()
            lives -= 1
            if lives <= 0:
                finish_game("lost")
            else:
                invulnerable_time = 1.5
                play_sound("hit")
            return


def update(dt):
    global game_time, invulnerable_time

    sync_music()
    game_time += dt
    invulnerable_time = max(0, invulnerable_time - dt)

    if state in ["playing", "paused"]:
        handle_pause_input()
    if state != "playing":
        return

    handle_player_input()
    hero.update(dt)

    for enemy in enemies:
        enemy.think(dt, hero)

    if not hero.moving:
        cell = (hero.grid_x, hero.grid_y)
        if cell in gems:
            gems.remove(cell)
            play_sound("pickup")
            add_score(100)
        if not gems and cell == exit_cell:
            advance_level_or_win()

    check_enemy_hits()


def add_score(points):
    global score, high_score

    score += points
    high_score = max(high_score, score)


def draw_button(rect, label):
    x, y, width, height = rect
    image = "button_wide" if width > 300 else "button_small"
    screen.blit(image, (x, y))
    screen.draw.text(
        label,
        center=(x + width // 2, y + height // 2),
        fontsize=28,
        color=(246, 252, 245),
    )


def draw_menu():
    screen.fill((10, 16, 28))
    screen.blit("menu_backdrop", (0, 0))
    screen.draw.text(
        "ESCAPE THE MAZE",
        center=(WIDTH // 2, 130),
        fontsize=50,
        color=(242, 245, 214),
    )
    screen.draw.text(
        "EAT, RUN, SURVIVE",
        center=(WIDTH // 2, 172),
        fontsize=28,
        color=(170, 227, 209),
    )

    for _, rect, label in BUTTONS:
        draw_button(rect, label)

    label = "SOUND: ON" if audio_enabled else "SOUND: OFF"
    screen.draw.text(label, center=(WIDTH // 2, 458), fontsize=24, color=(170, 227, 209))


def draw_world():
    screen.fill((12, 16, 25))
    floor_image = FLOOR_IMAGES[level_index]
    wall_image = WALL_IMAGES[level_index]

    for y, row in enumerate(current_level):
        for x, tile in enumerate(row):
            screen.blit(floor_image, tile_position(x, y))
            if tile == "#":
                screen.blit(wall_image, tile_position(x, y))

    exit_image = "exit_open" if not gems else "exit_closed"
    screen.blit(exit_image, tile_position(*exit_cell))

    gem_frame = GEM_FRAMES[int(game_time * 5) % len(GEM_FRAMES)]
    for gem in gems:
        screen.blit(gem_frame, tile_position(*gem))

    for enemy in enemies:
        enemy.draw()
    if invulnerable_time <= 0 or int(game_time * 10) % 2 == 0:
        hero.draw()

    screen.draw.text("SCORE: " + str(score), topleft=(44, 18), fontsize=24, color=(241, 241, 205))
    screen.draw.text("HIGH SCORE: " + str(high_score), topleft=(44, 48), fontsize=22, color=(170, 227, 209))
    screen.draw.text("LEVEL " + str(level_index + 1), center=(WIDTH // 2, 28), fontsize=26, color=(170, 227, 209))
    screen.draw.text("FOOD: " + str(len(gems)), center=(WIDTH // 2, 58), fontsize=22, color=(241, 241, 205))
    screen.draw.text("LIVES: " + str(lives), topright=(756, 18), fontsize=24, color=(241, 241, 205))
    screen.draw.text(LEVEL_NAMES[level_index], topright=(756, 48), fontsize=22, color=(241, 241, 205))


def draw_overlay(title, subtitle):
    screen.blit("result_panel", (190, 190))
    screen.draw.text(title, center=(WIDTH // 2, 240), fontsize=48, color=(242, 245, 214))
    screen.draw.text(subtitle, center=(WIDTH // 2, 305), fontsize=28, color=(185, 219, 210))


def draw():
    if state == "menu":
        draw_menu()
        return

    draw_world()
    if state == "paused":
        draw_overlay("PAUSE", "PRESS P TO PLAY")
    elif state == "lost":
        draw_overlay("GAME OVER", "TRY AGAIN")
    elif state == "won":
        draw_overlay("YOU WIN!", "ESCAPE!")


def on_mouse_down(pos):
    global audio_enabled

    if state in ["lost", "won"]:
        start_game()
        return
    if state != "menu":
        return

    for action, rect, _ in BUTTONS:
        if not point_hits_rect(pos, rect):
            continue
        if action == "start":
            start_game()
        elif action == "audio":
            audio_enabled = not audio_enabled
            sync_music()
        elif action == "exit":
            sounds.cave_loop.stop()
            raise SystemExit

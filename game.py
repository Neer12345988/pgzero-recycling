import pgzrun
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Sustainable Choices"
CENTER_X = 400
CENTER_Y = 300
CENTER = (CENTER_X, CENTER_Y)
FINAL_LEVEL = 6
SPEED = 10
ITEMS =  ["bag", "battery", "bottle", "chips"]

is_game_over = False
game_complete = False
inital_level = 1
items = []
animations = []

def draw():
    screen.clear()
    screen.blit("bg", (0,0))

def update():
    pass

def get_option(extra_items):
    items_to_create = ["paper"]
    for i in range(extra_items):
        items_to_create.append(random.choice(ITEMS))
    return items_to_create

def create_items(items_to_create):
    new_items = []
    for item in items_to_create:
        char = Actor(item + "img")
        new_items.append(char)
    return new_items

def layout_items(items_to_layout):
    num_gaps = len(items_to_layout) + 1
    gap_size = WIDTH / num_gaps
    random.shuffle(items_to_layout)
    for index, item in enumerate(items_to_layout):
        x_pos = (index + 1) * gap_size
        item.x = x_pos

def animate_items(items_to_animate):
    global animations
    for item in items_to_animate:
        duration = SPEED - inital_level
        item.anchor = ("center", "bottom")
        animation = animate(item, duration = duration, on_finished = is_game_over, y = HEIGHT)

def game_over():
    pass


pgzrun.go()
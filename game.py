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
current_level = 1
items = []
animations = []

def draw():
    global items, current_level, is_game_over, game_complete
    screen.clear()
    screen.blit("bg", (0,0))
    if is_game_over:
        display_message("GAME OVER", "Unlucky")
    elif game_complete:
        display_message("YOU WIN", "Congratulations")
    else:
        for item in items:
            item.draw()

def update():
    global items
    if len(items) == 0:
        items = make_items(current_level)

def make_items(extra_items):
    items_to_create = get_option(extra_items)
    new_items = create_items(items_to_create)
    layout_items(new_items)
    animate_items(new_items)
    return new_items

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
        duration = SPEED - current_level
        item.anchor = ("center", "bottom")
        animation = animate(item, duration = duration, on_finished = game_over, y = HEIGHT)
        animations.append(animation)

def game_over():
    global is_game_over
    is_game_over = True

def on_mouse_down(pos):
    global items, current_level
    for item in items:
        if item.collidepoint(pos):
            if "paper" in item.image:
                handle_game_complete()
            else:
                game_over()
        
def handle_game_complete():
    global current_level, FINAL_LEVEL, items, animations, game_complete
    stop_animations(animations)
    if current_level == FINAL_LEVEL:
        game_complete = True
    else:
        current_level += 1
        items = []
        animations = []

def stop_animations(animations_to_stop):
    for animation in animations_to_stop:
        if animation.running:
            animation.stop()

def display_message(heading, subheading):
    screen.draw.text(heading, fontsize = 60, center = (CENTER_X, CENTER_Y), color = "#000000")
    screen.draw.text(subheading, fontsize = 30, center = (CENTER_X, CENTER_Y + 30), color = "#010101")

pgzrun.go()
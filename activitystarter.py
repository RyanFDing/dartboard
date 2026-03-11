#Starter Code

import pygame
from ui_controls import *
import random
import math

pygame.init()
WIDTH = 800
HEIGHT = 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame UI Controls Activity X")
clock = pygame.time.Clock()
FPS = 60

font = pygame.font.SysFont("Comic Sans MS", 24)
trial = 0
running = False
instant_mode = False
mode = "Rectangular"
d = 100
dartsurface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
dartsurface.fill((0, 0, 0, 0))  # Transparent background

center_x = 280
center_y = 240
radii = [200, 160, 120, 80, 50, 25]  # largest to smallest
colors = [
    (255, 255, 255),  
    (0, 0, 0),        
    (0, 0, 200),      
    (200, 0, 0),    
    (0, 180, 0),      
    (255, 215, 0),
]
dart_results = [0, 0, 0, 0, 0, 0, 0] 
is_running = False
def on_toggle_instant(value):
    global instant_mode
    instant_mode = value

toggle = ToggleSwitch(620, 50, 60, 30, value = instant_mode, on_change = on_toggle_instant, label="Instantaneous Mode", text_color=(255, 255, 255))

def throw_rectangular():
    return (random.uniform(center_x-radii[0], center_x+radii[0]), random.uniform(center_y-radii[0], center_y+radii[0]))
def throw_polar():
    ang = random.uniform(0, 360)
    r = random.uniform(0, radii[0])
    x = center_x + r * math.cos(math.radians(ang))
    y = center_y + r * math.sin(math.radians(ang))
    return (x, y)           

def on_mode_change(rb):
    global mode
    mode = rb.label
def on_dart_change(val): 
    global d
    d = int(val) 
def start_sim():
    global is_running, trial
    is_running = True

def pause_sim():
    global is_running
    is_running = False

def reset_sim():
    global is_running, trial, dart_results, dartsurface
    is_running = False
    trial = 0
    dart_results = [0, 0, 0, 0, 0, 0, 0]
    dartsurface.fill((0, 0, 0, 0))


mode_group = RadioGroup(on_mode_change)
rb_rectangle=RadioButton(630, 110, 10, label="Rectangular", selected = True, group = mode_group)
rb_polar = RadioButton(630, 140, 10, label="Polar", group = mode_group)

start = Button(120, 400, 80, 35, color="green", text="Start", on_click=start_sim)
pause = Button(30, 400, 80, 35, color="orange", text="Pause", on_click=pause_sim)
reset = Button(120, 355, 170, 35, color="gray", text="Reset", on_click=reset_sim)


dart_slider = Slider(580, 200, 180, 20, 100, 10000, value=d, on_change=on_dart_change, color="blue", text ="Darts")

def find_distance(x, y):
    return math.sqrt((x - center_x) ** 2 + (y - center_y) ** 2)

def classify_dart(x, y):
    dist = find_distance(x, y)
    for i in range(len(radii)-1, -1, -1):
        if dist <= radii[i]:
            if (dist <= 0.1):
                return i
            dart_results[i] += 1
            return i
    dart_results[-1] += 1
    return len(radii)

display_box = DisplayBox(575, 230, 210, 240, lines=["Statistics"], bg_color=(200, 200, 200))

# ----- PLACE WIDGETS HERE (buttons, radiobuttons and sliders -----
widgets = [dart_slider,toggle, display_box, rb_rectangle, rb_polar, start, pause, reset]


running = True
while running: # Clear screen with dark background
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Pass events to all widgets
        for w in widgets:
            w.handle_event(event)
    screen.fill((30, 30, 30)) 
    pygame.draw.rect(screen, (50, 50, 50), pygame.Rect(570, 30, 220, 260), border_radius=8)

    for i in range(len(radii)):
        pygame.draw.circle(screen, colors[i], (center_x, center_y), radii[i])
    # Draw widgets after background
    
    if (is_running and trial < d):
        if (instant_mode):
            while (trial < d): #loop throws everything at once bc display flip not called yet

                if mode == "Rectangular":
                    x, y = throw_rectangular()
                else:
                    x, y = throw_polar()
                pygame.draw.circle(dartsurface, (255, 0, 0), (int(x), int(y)), 3)
                trial+=1
                hit = classify_dart(x, y)

        else:
            if mode == "Rectangular": #one loop for one throw per display flip
                x, y = throw_rectangular()
            else:
                x, y = throw_polar()
            pygame.draw.circle(dartsurface, (255, 0, 0), (int(x), int(y)), 3)
            trial+=1
            hit = classify_dart(x, y)

    if trial > 0:
        total = trial
    else:
        total = 1  
    display_box.set_lines([
    f"Darts thrown: {trial}",
    f"Misses: {dart_results[6]} ({100*dart_results[6]//total}%)",
    f"Ring 1 (outer): {dart_results[0]} ({100*dart_results[0]//total}%)",
    f"Ring 2: {dart_results[1]} ({100*dart_results[1]//total}%)",
    f"Ring 3: {dart_results[2]} ({100*dart_results[2]//total}%)",
    f"Ring 4: {dart_results[3]} ({100*dart_results[3]//total}%)",
    f"Ring 5: {dart_results[4]} ({100*dart_results[4]//total}%)",
    f"Ring 6: {dart_results[5]} ({100*dart_results[5]//total}%)"])
    if (trial >= d):
        is_running = False
    screen.blit(dartsurface, (0, 0))
    for w in widgets:
        w.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()


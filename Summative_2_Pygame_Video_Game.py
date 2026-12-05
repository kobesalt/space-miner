#Program Author: Selena Fang
#Program Date: June 9th 2025
#Program Purpose: Make a video game - Space Miner

import pygame
import time
from random import *

from pygame import MOUSEBUTTONDOWN


pygame.init()

screen_width = 800
screen_height = 800

#Setup screen
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Space Miner | Selena Fang")
bg_color = (255, 255, 255)

#game  variables
tile_size = 50


#draw grid
def draw_grid():
    for line in range(0,16):
        pygame.draw.line(screen, (255,255,255), (0, line*tile_size), (screen_width, line * tile_size))
        pygame.draw.line(screen, (255,255,255), (line*tile_size, 0), (line * tile_size, screen_height))

#Import character


#Import bg
sky = pygame.image.load("Sky.png")
dirt = pygame.image.load("dirt.png")

#Character setup
guy = pygame.image.load("little guy.png")
guy_x = screen_width//2
guy_y = screen_height//2
guy_speed = 40
guy_rect = guy.get_rect()
guy_rect.topleft = (guy_x, guy_y)


#Mainscreen
homepage = True
run = True
button = pygame.image.load("Start button.png")
button_width = 500
button_height = 75
button_x = screen_width//2 - button_width//2
button_y = screen_height//2 - button_height
quit_home = pygame.image.load("Quit button (main_page).png")
button_dif = 100

#Level counter
with open("Level counter.txt") as file:
    save1 = file.readline()
    save2 = file.readline()
    save3 = file.readline()
level_counter = int(save1[16:len(save1)-1])
print(f"On level: {level_counter}")


#Level screen
level_to_home = pygame.image.load("Home button (in-game).png")
level_to_home = pygame.transform.scale(level_to_home, (50,50))
asteroid_m = pygame.image.load("asteroid.png")
asteroid_x_m_s = 300
asteroid_x_m_f = asteroid_x_m_s+120
asteroid_y_m_s = 0-100
asteroid_y_m_f = asteroid_y_m_s+110
warning = pygame.image.load("asteroid warning.png")
warning = pygame.transform.scale(warning, (51,51))
red_ore = pygame.image.load("red ore.png") #size of (68 by 85)
red_ore = pygame.transform.scale(red_ore, (102, 128))
red_ore_x = 600
red_ore_y = 300
red_ore_rect = red_ore.get_rect()
red_ore_rect.topleft = (red_ore_x, red_ore_y)
warning_counter = 0
warning_y = 0
warning_x = 80
ore_counter = 0
top_bottom = 1
left_right = 0
asteroid_speed = 10
temp_level_counter = level_counter


def home():
    global homepage
    global run
    run = False
    homepage = True
    while homepage:
        screen.fill(bg_color)
        screen.blit(sky, (0,0))
        button_rect = button.get_rect()
        button_rect.center = (screen_width//2, screen_height//2)
        screen.blit(button, button_rect)
        screen.blit(quit_home, (button_x, screen_height//2 - button_height//2 + button_dif))

        large_guy = pygame.transform.scale(guy, (98, 200))
        screen.blit(large_guy, (600, 550))

        font = pygame.font.Font("ka1.ttf", 80)
        text = font.render("Space Miner", True, (255, 255, 255))
        text_rect = text.get_rect()
        text_rect.center = (screen_width//2, screen_height//2-200)
        screen.blit(text, text_rect)

        font = pygame.font.Font("PixelPurl.ttf", 40)
        text = font.render("Collect ores and don't die...", True, (255,255,255))
        text_rect = text.get_rect()
        text_rect.center = (screen_width//2, screen_height//2-110)
        screen.blit(text, text_rect)
        text = font.render("Press Start Game.", True, (255, 255, 255))
        text_rect = text.get_rect()
        text_rect.center = (screen_width // 2, screen_height // 2 - 70)
        screen.blit(text, text_rect)
        for events in pygame.event.get():
            mouse_pos = pygame.mouse.get_pos()
            if events.type == MOUSEBUTTONDOWN and button_x+button_width > mouse_pos[0] > button_x and button_y + button_height> mouse_pos[1]> button_y:
                run = True
                homepage = False
            if events.type == MOUSEBUTTONDOWN and button_x+button_width > mouse_pos[0] > button_x and button_y + button_height +button_dif> mouse_pos[1]> button_y+button_dif:
                run = False
                homepage = False
            if events.type == pygame.QUIT:
                run = False
                homepage = False

        pygame.display.flip()
home()

def asteroids():
    global asteroid_x_m_s
    global asteroid_y_m_s
    global warning_counter
    global top_bottom
    global warning_x
    global warning_y
    global asteroid_speed
    global left_right
    global temp_level_counter
    asteroid_m_rect = asteroid_m.get_rect()
    asteroid_m_rect.topleft = (asteroid_x_m_s, asteroid_y_m_s)
    screen.blit(asteroid_m, asteroid_m_rect)
    if asteroid_y_m_s > screen_height and top_bottom == 1: warning_counter = 0
    if asteroid_y_m_s < 0 and top_bottom == 2: warning_counter = 0
    if asteroid_x_m_s < 0 and left_right == 2: warning_counter = 0
    if asteroid_x_m_s > screen_width and left_right == 1: warning_counter = 0
    if warning_counter<10:
        if warning_counter == 0:
            if level_counter == 1:
                asteroid_x_m_s = randint(0, screen_width-110)
                asteroid_y_m_s = 0-110
                warning_x = asteroid_x_m_s + 60 - 24
                warning_y = 0
            if level_counter == 2:
                asteroid_speed = 15
                top_bottom = randint(1,2)
                print(f"Top bottom = {top_bottom}")
            if level_counter == 3:
                asteroid_speed = 20
            if level_counter >= 3:
                vert_hor = randint(1, 2)
                if vert_hor == 1:
                    #Execute vertical
                    top_bottom = randint(1,2)
                    left_right = 0
                if vert_hor == 2:
                    left_right = randint(1,2)
                    top_bottom = 0
                temp_level_counter = level_counter
            if level_counter>temp_level_counter>3:
                asteroid_speed+=2
                temp_level_counter = level_counter
            #make a sequence that chooses between vertical and horizontal
            #if vertical, execute top_bottom code
            #if horizontal, execute left_right code
            if top_bottom != 0:
                asteroid_x_m_s = randint(0, screen_width-120)
                warning_x = asteroid_x_m_s+60-24

            if left_right != 0:
                asteroid_y_m_s = randint(0, screen_height-110)
                warning_y = asteroid_y_m_s+60-24

            if top_bottom == 1:
                warning_y = 0
                asteroid_y_m_s = 0-110
            if top_bottom == 2:
                warning_y = screen_height-24
                asteroid_y_m_s = screen_height
            if left_right == 1:
                asteroid_x_m_s = 0 - 110
                warning_x = 0
            if left_right == 2:
                asteroid_x_m_s = screen_width - 110
                #Right execution
                warning_x = screen_width-24
        screen.blit(warning, (warning_x, warning_y))
        warning_counter += 1
        # print(warning_counter)
    elif level_counter==1 or top_bottom == 1: #Catches for top_bottom == 1
        asteroid_y_m_s+=asteroid_speed
    elif level_counter==2 or top_bottom == 2: #Catches for top_bottom == 2
            if top_bottom == 1:
                asteroid_y_m_s += asteroid_speed
            elif top_bottom == 2:
                asteroid_y_m_s -= asteroid_speed
    elif level_counter>=3: #Catches for left_right
        if left_right == 1:
            asteroid_x_m_s += asteroid_speed
        if left_right == 2:
            asteroid_x_m_s -= asteroid_speed
    if pygame.Rect.colliderect(asteroid_m_rect,guy_rect):
        asteroid_x_m_s = randint(0, screen_width-120)
        asteroid_y_m_s = 0-110
        print("Asteroid Collision")
        show_death_screen()

def ores():
    global red_ore_x
    global red_ore_y
    global guy_rect
    global ore_counter
    global red_ore_rect
    ore_counter_str = "Ore Counter: " + str(ore_counter)
    ore_font = pygame.font.Font("PixelPurl.ttf", 30)
    ore_text = ore_font.render(ore_counter_str, False, (255, 255, 255))
    ore_font_text_rect = ore_text.get_rect()
    ore_font_text_rect.topleft = (10,10)
    screen.blit(ore_text, ore_font_text_rect)
    if pygame.Rect.colliderect(guy_rect, red_ore_rect):
        red_ore_x = randint(50,770-120)
        red_ore_y = randint(50,700-100)
        ore_counter += 1
        print("Collided")
    red_ore_rect.topleft = (red_ore_x, red_ore_y)
    screen.blit(red_ore, red_ore_rect)

def show_death_screen():
    dead = True
    global homepage
    global run
    global asteroid_y_m_s
    run = False
    retry_button = pygame.image.load("Retry button.png")
    retry_rect = retry_button.get_rect()
    retry_rect.center = (screen_width//2, screen_height//2)
    font = pygame.font.Font("ka1.ttf", 80)
    death_text = font.render("YOU DIED.", True, (255, 255, 255))
    death_text_rect = death_text.get_rect()
    death_text_rect.center = (screen_width//2, screen_height//2 - 200)
    font = pygame.font.Font("PixelPurl.ttf", 40)
    score_str = "You collected " + str(ore_counter) + " ore"
    score_text = font.render(score_str, True, (255,255,255))
    score_text_rect = score_text.get_rect()
    score_text_rect.center = (screen_width//2, screen_height//2-100)
    quit_home_rect = quit_home.get_rect()
    quit_home_rect.topleft = (screen_width // 2 - button_width // 2, screen_height // 2 - button_height // 2 + button_dif)
    while dead:
        screen.blit(sky, (0, 0))
        screen.blit(quit_home, quit_home_rect)
        screen.blit(death_text, death_text_rect)
        screen.blit(retry_button, retry_rect)
        screen.blit(score_text, score_text_rect)
        pygame.display.update()
        for death_event in pygame.event.get():
            mouse_position = pygame.mouse.get_pos()
            if death_event.type == MOUSEBUTTONDOWN and retry_rect.collidepoint(mouse_position):
                asteroid_y_m_s = 0-110
                run = True
                dead = False
            if death_event.type == MOUSEBUTTONDOWN and quit_home_rect.collidepoint(mouse_position):
                dead = False
                run = False
                home()
            if death_event.type == pygame.QUIT:
                dead = False
                homepage = False
                run = False

def show_level_up_text(level):
    font = pygame.font.Font("PixelPurl.ttf", 40)
    text = font.render("Speeding up...", True, (255, 255, 255))
    text_Rect = text.get_rect()
    text_Rect.center = (screen_width // 2, screen_height // 2)
    screen.blit(text, text_Rect)
    if level == 4:
        font = pygame.font.Font("ka1.ttf", 80)
        level_str = "Entering Free Play Mode"
        text = font.render(level_str, True, (255, 255, 255))
        text_Rect = text.get_rect()
        text_Rect.center = (screen_width // 2, screen_height // 2 - 60)
        screen.blit(text, text_Rect)
    if level < 4:
        font = pygame.font.Font("ka1.ttf", 80)
        level_str = "Level " + str(level_counter)
        text = font.render(level_str, True, (255, 255, 255))
        text_Rect = text.get_rect()
        text_Rect.center = (screen_width // 2, screen_height // 2 - 60)
        screen.blit(text, text_Rect)
        font = pygame.font.Font("PixelPurl.ttf", 40)
        text = font.render("Adding a new direction", True, (255, 255, 255))
        text_Rect = text.get_rect()
        text_Rect.center = (screen_width // 2, screen_height // 2 + 20)
        screen.blit(text, text_Rect)


while run:
    screen.fill(bg_color)

    screen.blit(sky, (0, 0))

    draw_grid()

    level_to_home_x = 50
    level_to_home_y = 700
    screen.blit(level_to_home,(level_to_home_x, level_to_home_y))


    for event in pygame.event.get():
        keys = pygame.key.get_pressed()
        if keys[pygame.K_d] and screen_width-39>= guy_x:
            guy_x += guy_speed
        if keys[pygame.K_w] and guy_y >= 0:
            guy_y -= guy_speed
        if keys[pygame.K_a] and guy_x >= 0:
            guy_x -= guy_speed
        if keys[pygame.K_s] and guy_y <= screen_height-80:
            guy_y += guy_speed
        if event.type == pygame.QUIT:
            run = False
        mouse_position = pygame.mouse.get_pos()
        if (event.type == MOUSEBUTTONDOWN) and ( 50+level_to_home_x > mouse_position[0] > level_to_home_x) and (50+level_to_home_y > mouse_position[1] > level_to_home_y):
            home()

    if guy_x < 0:
        guy_x = 0
    elif guy_x > screen_width-39:
        guy_x = screen_width-39
    if guy_y <0:
        guy_y = 0
    elif guy_y > screen_height-80:
        guy_y = screen_height-80
    guy_rect.topleft = (guy_x, guy_y)
    screen.blit(guy, guy_rect)
    asteroids()
    if ore_counter==20:
        level_counter=2
        show_level_up_text(level_counter)
        print(f"Level up! Level {level_counter}")
        red_ore = pygame.image.load("blue ore.png")
        pygame.transform.scale(red_ore, (100, 50))
    if ore_counter==40:
        level_counter=3
        show_level_up_text(level_counter)
        print(f"Level up! Level {level_counter}")
        red_ore = pygame.image.load("green ore.png")
        pygame.transform.scale(red_ore, (100, 50))
    if ore_counter==60:
        level_counter=4
        show_level_up_text(level_counter)
        print(f"Level up! Entering Free Play {level_counter}")
    if ore_counter == level_counter*20 and ore_counter > 60:
        level_counter = temp_level_counter+1
        show_level_up_text(level_counter)
        print(f"Speeding up!")
    ores()

    time.sleep(0.01)

    pygame.display.flip()
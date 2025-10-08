# Example file showing a basic pygame "game loop"
import pygame
from random import randint
from time import sleep
# pygame setup
pygame.init()
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH,HEIGHT))
print(type(screen))
clock = pygame.time.Clock()
running = True

leroy_surface = pygame.Surface((100,50))
leroy_color = [115, 64, 14]
leroy_surface.fill(leroy_color)
leroy_x = randint(0,600)
leroy_y = randint(0,400)
leroy_y_speed = 1
leroy_x_speed = 1
sky_blue = [0, 150, 255]
x = 0
acceleration = 1.5  
while running:
    
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update YOUR PLAYERS #########################################
    
    leroy_x += leroy_x_speed
    leroy_y += leroy_y_speed
    if WIDTH-100 <= leroy_x or leroy_x <= 0:
        leroy_x_speed *= -1
        leroy_x_speed = leroy_x_speed * acceleration
        x += 1
        print(x)
    if HEIGHT -50 <= leroy_y or leroy_y <= 0:
        leroy_y_speed *= -1
        leroy_y_speed = leroy_y_speed * acceleration
        x += 1
        print(x)
    if x >= 9:
        acceleration = 1
    
    

    # RENDER YOUR GAME HERE ########################################
    # fill the screen with a color to wipe away anything from last frame
    screen.fill(sky_blue)
    
    # blit leroy on the screen
    screen.blit(leroy_surface, (leroy_x, leroy_y))


    #################################################################

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
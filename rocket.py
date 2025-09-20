import pygame
import time
from pygame.locals import *


pygame.init()

WIDTH = 800
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))

jet = pygame.image.load("images/fighter.png")

jetx = 400
jety = 400

keys = [False, False, False, False]

while jety < 800:
    screen.fill((0,0,0))
    screen.blit(jet, (jetx, jety))
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)

        if event.type == pygame.KEYDOWN:
            if event.key == K_UP:
                keys[0] = True
            if event.key == K_DOWN:
                keys[1] = True
            if event.key == K_LEFT:
                keys[2] = True
            if event.key == K_RIGHT:
                keys[3] = True
        
        if event.type == pygame.KEYUP:
            if event.key == K_UP:
                keys[0] = False
            if event.key == K_DOWN:
                keys[1] = False
            if event.key == K_LEFT:
                keys[2] = False
            if event.key == K_RIGHT:
                keys[3] = False

    if keys[0]:
        if jety > 0:
            jety -= 8
    if keys[1]:
        jety +=5
    if keys[2]:
        if jetx > 0:
            jetx -= 5
    if keys[3]:
        if jetx < WIDTH - 100:
            jetx +=5

    

    jety += 3
    time.sleep(0.05)





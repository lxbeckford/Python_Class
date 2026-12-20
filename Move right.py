
import sys
import pygame

#start pygame
pygame.init()

#create game window
screen = pygame.display.set_mode((800,600))

x = 50

running = True

while running:
    for event in pygame.event.get():
        if event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    screen.fill((0,0,0))

    #move right
    x += 2

    pygame.draw.rect(screen,(0,255,0),(x,250,100,100))

    pygame.display.update()

pygame.quit()
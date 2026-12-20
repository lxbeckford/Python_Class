# -*- coding: utf-8 -*-
"""
Created on Sun May 17 19:57:47 2026

@author: User
"""

import pygame

pygame.init()

screen = pygame.display.set_mode((800,600))

pygame.display.set_caption("my first game")

#game loop variable

running = True

#main loop

while running:
    
    #check events
    for event in pygame.event.get():
        
        #close window
        if event.type == pygame.quit:
            running = False
            
        # fill background color
        screen.fill((0,0,0))
        
        #draw rectangle
        
        pygame.draw.rect(
            screen,(0,255,0),
            (300,200,200,100)
            )
        #update display
        pygame.display.update()
        
# exit pygame
pygame.quit()
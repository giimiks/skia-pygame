import math
import time
import pygame
import numpy as np
import skia
from collections import deque

import component_mngr
from fps import FPSCounter
from parcel import ParcelComponent 
from pacman_component import PacmanComponent

WIDTH, HEIGHT = 1100, 960
CX = WIDTH//2
CY = HEIGHT//2

z_registry = component_mngr.ComponentRegistry()

# init pygame
pygame.display.init()
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE, 32)


#parcel = ParcelComponent(0, 0, WIDTH, HEIGHT, 0, z_registry)

pacman = PacmanComponent(0, 0, WIDTH, HEIGHT, 1, z_registry)

clock = pygame.time.Clock()

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        elif e.type == pygame.VIDEORESIZE:
            WIDTH, HEIGHT = e.w, e.h
            z_registry.resize_all(WIDTH, HEIGHT)

    screen.fill((0, 0, 0))


    for x in z_registry.list:
        surf = x[2].draw()
        screen.blit(x[2].pg_surface, x[2].rect)

    pygame.display.flip()

    clock.tick(60)

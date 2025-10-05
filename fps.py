
import pygame
from pygame._sdl2.video import Texture

class FPSCounter:
    def __init__(self, font_size=24, color=(255, 0, 0), pos=(10, 10)):
        self.font = pygame.font.Font(pygame.font.get_default_font(), font_size)
        self.color = color
        self.pos = pos
        self.last_fps = -1
        self.cached_surface = None

    def draw(self, screen: pygame.Surface, clock: pygame.time.Clock):
        fps_val = int(clock.get_fps())
        if fps_val != self.last_fps:
            self.last_fps = fps_val
            self.cached_surface = self.font.render(str(fps_val), True, self.color)
        if self.cached_surface:
            screen.blit(self.cached_surface, self.pos)

        


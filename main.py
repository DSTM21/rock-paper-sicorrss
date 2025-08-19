import random
import pygame
class button():
    def __init__(self ,x,y,pos,width,height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.pos = pos
    def clicked(self, pos):
        mouse_x, mouse_y = pygame.mouse.get_pos()

        if (self.x <= mouse_x <= self.x + self.width) and (self.y <= mouse_y <= self.y + self.height):
            return True
        return False
class rpsgame():
    def __init__(self):
        self.screen = pygame.display.set_mode((1060, 640))
        pygame.display.set_caption()


import pygame as pg, random
from pygame.math import Vector2

# Fruit class to represent the fruit in the game
class FRUIT:
    def __init__(self, cell_number, cell_size, screen):
        self.cell_number = cell_number
        self.cell_size = cell_size
        self.screen = screen
        self.x = random.randint(0, self.cell_number -1 ) 
        self.y = random.randint(0, self.cell_number -1 )
        self.pos = Vector2(self.x, self.y)
        self.apple = pg.image.load('Graphics/apple.png').convert_alpha()
        self.apple = pg.transform.scale(self.apple, (self.cell_size, self.cell_size))  # Scale the apple image to fit the cell size

    def draw_fruit(self):
        #create a rectangle for the fruit
        fruit_rect = pg.Rect(int(self.pos.x * self.cell_size), int(self.pos.y * self.cell_size), self.cell_size, self.cell_size)

        #draw the fruit on the screen
        self.screen.blit(self.apple, fruit_rect)

    def randomize(self):
        self.x = random.randint(0, self.cell_number - 1)
        self.y = random.randint(0, self.cell_number - 1)
        self.pos = Vector2(self.x, self.y)


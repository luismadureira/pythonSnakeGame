import pygame as pg
from pygame.math import Vector2

# Snake class to represent the snake in the game
class SNAKE:  
    def __init__(self, cell_size, cell_number, screen):
        self.cell_size = cell_size
        self.cell_number = cell_number  
        self.body = [Vector2(5, 10), Vector2(4, 10), Vector2(3, 10)]  
        self.screen = screen
        self.direction = Vector2(1, 0)  # Initial direction is to the right
        self.new_block = False
        self.crunch_sound = pg.mixer.Sound('Sound/crunch.mp3')

    def draw_snake(self):
        for block in self.body:
            #create a rectangle for each block of the snake
            x_pos = int(block.x * self.cell_size)
            y_pos = int(block.y * self.cell_size)
            snake_rect = pg.Rect(x_pos, y_pos, self.cell_size, self.cell_size)

            #draw the snake on the screen
            pg.draw.rect(self.screen, (183, 111, 122), snake_rect)

    def move_snake(self):
        if self.new_block == True:
            body_copy = self.body[:]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]
            self.new_block = False
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]

    def add_block(self):
        self.new_block = True

    def play_crunch_sound(self):
        self.crunch_sound.play()

    def reset(self):
        self.body = [Vector2(5, 10), Vector2(4, 10), Vector2(3, 10)]
        self.direction = Vector2(0, 0)
        self.new_block = False

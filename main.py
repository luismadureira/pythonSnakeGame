import pygame as pg, sys
from fruit import FRUIT
from snake import SNAKE

class MAIN:
    def __init__(self, cell_size, cell_number, screen, game_font):
        self.snake = SNAKE(cell_size, cell_number, screen)
        self.fruit = FRUIT(cell_number, cell_size, screen)
        self.cell_number = cell_number
        self.cell_size = cell_size
        self.screen = screen
        self.game_font = game_font
        
    def update(self):
        self.snake.move_snake()

    def draw_elements(self):
        self.draw_grass()
        self.snake.draw_snake()
        self.fruit.draw_fruit()
        self.draw_score()

    def check_collisions(self):
        if self.fruit.pos == self.snake.body[0]:
            self.fruit.randomize() # Randomize fruit position
            self.snake.add_block() # Add a block to the snake
            self.snake.play_crunch_sound() # Play crunch sound
       
        for block in self.snake.body[1:]:
            if block == self.fruit.pos:
                self.fruit.randomize()

    def check_fail(self):
        if not 0 <= self.snake.body[0].x < self.snake.cell_number or not 0 <= self.snake.body[0].y < self.snake.cell_number:
            self.game_over()

        for block in self.snake.body[1:]:
            if self.snake.body[0] == block: # Check if the head collides with the body
                self.game_over()

    def game_over(self):
        self.snake.reset()  # Reset the snake

    def draw_grass(self):
        grass_color = pg.Color(167, 209, 61)

        for row in range(self.cell_number):
            if row % 2 == 0:
                for col in range(self.cell_number):
                    if col % 2 == 0:
                        grass_rect = pg.Rect(col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                        pg.draw.rect(self.screen, grass_color, grass_rect)
            else:
                for col in range(self.cell_number):
                    if col % 2 != 0:
                        grass_rect = pg.Rect(col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                        pg.draw.rect(self.screen, grass_color, grass_rect)
    
    def draw_score(self):
        # Display the score in the bottom right corner
        score_text = str(len(self.snake.body)-3)
        score_surface = self.game_font.render(score_text, True, (56,74,12))
        score_x = int(self.cell_size * self.cell_number - 60)
        score_y = int(self.cell_size * self.cell_number - 40)
        score_rect = score_surface.get_rect(center=(score_x, score_y))
        apple_rect = self.fruit.apple.get_rect(midright=(score_rect.left, score_rect.centery))
        bg_rect = pg.Rect(apple_rect.left, apple_rect.top, apple_rect.width + score_rect.width + 10, apple_rect.height)

        # Draw the score and apple
        pg.draw.rect(self.screen, (167, 209, 61), bg_rect)
        self.screen.blit(score_surface, score_rect)
        self.screen.blit(self.fruit.apple, apple_rect)
        pg.draw.rect(self.screen, (56,74,12), bg_rect, 2)



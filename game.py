import pygame as pg, sys, random
from pygame.math import Vector2
from main import MAIN

# Initialize Pygame
pg.init()

#cell size and number of cells
cell_size = 40
cell_number = 20

# Set up display
screen = pg.display.set_mode((cell_number * cell_size, cell_number * cell_size))

# Set up the clock for frame rate control
clock = pg.time.Clock()

game_font = pg.font.Font(None, 25)

# Create an instance of the MAIN class
main_game = MAIN(cell_size, cell_number, screen, game_font)

# Set up a timer for screen updates
# This will trigger an event every 150 milliseconds
SCREEN_UPDATE = pg.USEREVENT
pg.time.set_timer(SCREEN_UPDATE, 150)

while True:
    # Get events
    for event in pg.event.get():
        if event.type == pg.QUIT: # Exit the game if the window is closed
            pg.quit()
            sys.exit()
        if event.type == SCREEN_UPDATE: # Update the game state
            main_game.update()
        if event.type == pg.KEYDOWN: # Handle key presses for snake direction
            if event.key == pg.K_UP and main_game.snake.direction.y != 1:
                if main_game.snake.direction.y != 1:
                    main_game.snake.direction = Vector2(0, -1)
            elif event.key == pg.K_DOWN and main_game.snake.direction.y != -1:
                if main_game.snake.direction.y != -1:
                    main_game.snake.direction = Vector2(0, 1)
            elif event.key == pg.K_LEFT and main_game.snake.direction.x != 1:
                if main_game.snake.direction.x != 1:
                    main_game.snake.direction = Vector2(-1, 0)
            elif event.key == pg.K_RIGHT and main_game.snake.direction.x != -1:
                if main_game.snake.direction.x != -1:
                    main_game.snake.direction = Vector2(1, 0)

    # Fill the screen with a color
    screen.fill(pg.Color(175, 215, 70))  # Draw the rectangle

    main_game.draw_elements()  # Draw the snake and fruit    
    
    main_game.check_collisions()  # Check for collisions

    main_game.check_fail()  # Check if the snake has failed 

    # Update the display
    pg.display.update()
 
    # Cap the frame rate
    clock.tick(60)
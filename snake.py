from picographics import PicoGraphics, DISPLAY_PICO_DISPLAY, PEN_RGB565
from pimoroni import Button
import time
import random

# Initialize display
display = PicoGraphics(display=DISPLAY_PICO_DISPLAY, pen_type=PEN_RGB565)
WIDTH, HEIGHT = display.get_bounds()

# Initialize buttons
button_a = Button(12)  # Left
button_b = Button(13)  # Right
button_x = Button(14)  # Up
button_y = Button(15)  # Down

# Colors
BLACK = display.create_pen(0, 0, 0)
WHITE = display.create_pen(255, 255, 255)
GREEN = display.create_pen(0, 255, 0)
RED = display.create_pen(255, 0, 0)
BLUE = display.create_pen(0, 0, 255)

# Game variables
CELL_SIZE = 8
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

class SnakeGame:
    def __init__(self):
        self.reset_game()
    
    def reset_game(self):
        # Start with snake in middle, moving right
        self.snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = (1, 0)  # right
        self.food = self.spawn_food()
        self.score = 0
        self.game_over = False
    
    def spawn_food(self):
        while True:
            food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
            if food not in self.snake:
                return food
    
    def update_direction(self):
        if button_x.is_pressed and self.direction != (0, 1):  # Up (not currently going down)
            self.direction = (0, -1)
        elif button_b.is_pressed and self.direction != (0, -1):  # Down (not currently going up)
            self.direction = (0, 1)
        elif button_a.is_pressed and self.direction != (1, 0):  # Left (not currently going right)
            self.direction = (-1, 0)
        elif button_y.is_pressed and self.direction != (-1, 0):  # Right (not currently going left)
            self.direction = (1, 0)
    
    def move_snake(self):
        if self.game_over:
            return
        
        # Calculate new head position
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = ((head_x + dx) % GRID_WIDTH, (head_y + dy) % GRID_HEIGHT)
        
        # Check collision with self
        if new_head in self.snake:
            self.game_over = True
            return
        
        # Move snake
        self.snake.insert(0, new_head)
        
        # Check if food eaten
        if new_head == self.food:
            self.score += 1
            self.food = self.spawn_food()
        else:
            # Remove tail if no food eaten
            self.snake.pop()
    
    def draw(self):
        # Clear screen
        display.set_pen(BLACK)
        display.clear()
        
        if self.game_over:
            # Game over screen
            display.set_pen(RED)
            display.text("GAME OVER", 20, HEIGHT // 2 - 20, WIDTH, 3)
            display.set_pen(WHITE)
            display.text(f"Score: {self.score}", 30, HEIGHT // 2 + 10, WIDTH, 2)
            display.text("Press any button", 10, HEIGHT // 2 + 40, WIDTH, 2)
            display.text("to restart", 40, HEIGHT // 2 + 60, WIDTH, 2)
        else:
            # Draw food
            display.set_pen(RED)
            food_x, food_y = self.food
            display.rectangle(food_x * CELL_SIZE, food_y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            
            # Draw snake
            for i, (x, y) in enumerate(self.snake):
                if i == 0:  # Head
                    display.set_pen(GREEN)
                else:  # Body
                    display.set_pen(BLUE)
                display.rectangle(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            
            # Draw score
            display.set_pen(WHITE)
            display.text(f"Score: {self.score}", 5, 5, WIDTH, 1)
        
        display.update()
    
    def check_restart(self):
        if self.game_over and (button_a.is_pressed or button_b.is_pressed or 
                             button_x.is_pressed or button_y.is_pressed):
            self.reset_game()
            return True
        return False

# Create game instance
game = SnakeGame()

# Main game loop
while True:
    game.update_direction()
    game.move_snake()
    game.draw()
    
    if game.check_restart():
        continue
    
    time.sleep(0.1)  # Game speed
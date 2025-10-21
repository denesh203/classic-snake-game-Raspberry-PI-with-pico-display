from picographics import PicoGraphics, DISPLAY_PICO_DISPLAY
from pimoroni import Button
import time

display = PicoGraphics(display=DISPLAY_PICO_DISPLAY)
WIDTH, HEIGHT = display.get_bounds()

button_a = Button(12)
button_b = Button(13)

class Pong:
    def __init__(self):
        self.paddle_height = 30
        self.paddle_width = 5
        self.paddle1_y = HEIGHT // 2
        self.paddle2_y = HEIGHT // 2
        self.ball_x = WIDTH // 2
        self.ball_y = HEIGHT // 2
        self.ball_speed_x = 3
        self.ball_speed_y = 2
        self.score1 = 0
        self.score2 = 0
    
    def update(self):
        # Move paddles
        if button_a.is_pressed and self.paddle1_y > 0:
            self.paddle1_y -= 5
        if button_b.is_pressed and self.paddle1_y < HEIGHT - self.paddle_height:
            self.paddle1_y += 5
        
        # AI paddle (simple follow)
        if self.ball_y > self.paddle2_y + self.paddle_height // 2:
            self.paddle2_y += 3
        elif self.ball_y < self.paddle2_y + self.paddle_height // 2:
            self.paddle2_y -= 3
        
        # Move ball
        self.ball_x += self.ball_speed_x
        self.ball_y += self.ball_speed_y
        
        # Ball collision with top/bottom
        if self.ball_y <= 0 or self.ball_y >= HEIGHT:
            self.ball_speed_y *= -1
        
        # Ball collision with paddles
        if (self.ball_x <= self.paddle_width and 
            self.paddle1_y <= self.ball_y <= self.paddle1_y + self.paddle_height):
            self.ball_speed_x *= -1
            self.ball_x = self.paddle_width
        
        if (self.ball_x >= WIDTH - self.paddle_width and 
            self.paddle2_y <= self.ball_y <= self.paddle2_y + self.paddle_height):
            self.ball_speed_x *= -1
            self.ball_x = WIDTH - self.paddle_width
        
        # Score points
        if self.ball_x < 0:
            self.score2 += 1
            self.reset_ball()
        elif self.ball_x > WIDTH:
            self.score1 += 1
            self.reset_ball()
    
    def reset_ball(self):
        self.ball_x = WIDTH // 2
        self.ball_y = HEIGHT // 2
        self.ball_speed_x *= -1
    
    def draw(self):
        display.set_pen(display.create_pen(0, 0, 0))
        display.clear()
        
        # Draw paddles
        display.set_pen(display.create_pen(255, 255, 255))
        display.rectangle(0, self.paddle1_y, self.paddle_width, self.paddle_height)
        display.rectangle(WIDTH - self.paddle_width, self.paddle2_y, self.paddle_width, self.paddle_height)
        
        # Draw ball
        display.circle(int(self.ball_x), int(self.ball_y), 3)
        
        # Draw scores
        display.text(f"{self.score1}", WIDTH // 4, 10, WIDTH, 2)
        display.text(f"{self.score2}", 3 * WIDTH // 4, 10, WIDTH, 2)
        
        display.update()

pong = Pong()
while True:
    pong.update()
    pong.draw()
    time.sleep(0.03)
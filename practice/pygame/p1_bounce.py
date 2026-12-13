"""
🟢 EASY · Exercise P1: Bouncing ball
Task: a ball moves diagonally and BOUNCES off all 4 walls.

1. TYPE the code from 03-PRACTICE.md, Exercise P1, below this box (replace the line that says so).
2. Run it (terminal in the practice/pygame folder):
       python p1_bounce.py
   Close the window to stop.
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import pygame

# Type the rest of the code from the guide here.
import pygame

pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Exercise P1: Bouncing Ball")
clock = pygame.time.Clock()

# Colors
BG_COLOR = (20, 24, 35)
BALL_COLOR = (0, 220, 150)

# Ball properties
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_radius = 20
speed_x = 5
speed_y = 4

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move the ball diagonally
    ball_x += speed_x
    ball_y += speed_y

    # Bounce off left and right walls
    if ball_x - ball_radius <= 0 or ball_x + ball_radius >= WIDTH:
        speed_x = -speed_x

    # Bounce off top and bottom walls
    if ball_y - ball_radius <= 0 or ball_y + ball_radius >= HEIGHT:
        speed_y = -speed_y

    # Draw everything
    screen.fill(BG_COLOR)
    pygame.draw.circle(screen, BALL_COLOR, (ball_x, ball_y), ball_radius)
    pygame.display.flip()

    # Cap frame rate at 60 FPS
    clock.tick(60)

pygame.quit()

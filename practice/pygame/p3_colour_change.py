import random
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Exercise P3: Colour Change")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

bg_color = (30, 30, 46)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            # Main task: SPACE for a random colour
            if event.key == pygame.K_SPACE:
                bg_color = (
                    random.randint(0, 255),
                    random.randint(0, 255),
                    random.randint(0, 255),
                )
            # "Your turn": R, G, B keys for Red, Green, Blue
            elif event.key == pygame.K_r:
                bg_color = (220, 50, 50)
            elif event.key == pygame.K_g:
                bg_color = (50, 200, 90)
            elif event.key == pygame.K_b:
                bg_color = (50, 110, 230)

    screen.fill(bg_color)

    # Display instructions on screen
    text = font.render("SPACE: Random | R: Red | G: Green | B: Blue", True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=(400, 300)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()


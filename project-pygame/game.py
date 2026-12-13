"""
My Buildathon 2 project (Pygame)
Cyber Shield: Data Defender

Run (terminal inside the project-pygame folder):
    python game.py

Game states: "start" -> SPACE -> "playing" -> (hit malware / miss 3 packets) -> "game_over" -> SPACE -> "playing"
"""
import random
import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cyber Shield: Data Defender")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

# Colours (R, G, B)
BG = (15, 23, 42)          # Dark cyber navy
WHITE = (248, 250, 252)
PLAYER_COLOR = (56, 189, 248)  # Cyan shield
GOLD = (34, 197, 94)       # Safe data packet (Green)
RED = (239, 68, 68)        # Malware threat (Red)

PLAYER_SPEED = 8


def reset_game():
    global player, packets, malwares, score, lives, state
    player = pygame.Rect(WIDTH // 2 - 40, HEIGHT - 60, 80, 20)
    packets = [pygame.Rect(random.randint(20, WIDTH - 40), random.randint(-300, -40), 25, 25) for _ in range(3)]
    malwares = [pygame.Rect(random.randint(20, WIDTH - 40), random.randint(-400, -60), 30, 30) for _ in range(3)]
    score = 0
    lives = 3
    state = "playing"


# Initial setup before starting
player = pygame.Rect(WIDTH // 2 - 40, HEIGHT - 60, 80, 20)
packets = []
malwares = []
score = 0
lives = 3
state = "start"

# ---------- Main Loop ----------
running = True
while running:
    clock.tick(60)

    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and state in ("start", "game_over"):
                reset_game()

    # 2. UPDATE
    if state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += PLAYER_SPEED

        # Speed scales slightly as score increases
        fall_speed = 4 + (score // 50)

        # Move safe data packets
        for p in packets:
            p.y += fall_speed
            if p.colliderect(player):
                score += 10
                p.x = random.randint(20, WIDTH - 40)
                p.y = random.randint(-150, -30)
            elif p.top > HEIGHT:
                lives -= 1
                p.x = random.randint(20, WIDTH - 40)
                p.y = random.randint(-150, -30)

        # Move malware threats
        for m in malwares:
            m.y += fall_speed + 1
            if m.colliderect(player):
                state = "game_over"
            elif m.top > HEIGHT:
                m.x = random.randint(20, WIDTH - 40)
                m.y = random.randint(-200, -40)

        if lives <= 0:
            state = "game_over"

    # 3. DRAW
    screen.fill(BG)

    if state == "start":
        title = big_font.render("CYBER SHIELD", True, PLAYER_COLOR)
        sub = font.render("Catch Green Data | Dodge Red Malware", True, WHITE)
        prompt = font.render("Press SPACE to Start", True, GOLD)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, HEIGHT // 2 - 90))
        screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, HEIGHT // 2 - 10))
        screen.blit(prompt, (WIDTH // 2 - prompt.get_width() // 2, HEIGHT // 2 + 50))

    elif state == "playing":
        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=6)
        for p in packets:
            pygame.draw.rect(screen, GOLD, p, border_radius=4)
        for m in malwares:
            pygame.draw.rect(screen, RED, m, border_radius=4)

        score_text = font.render(f"Score: {score}", True, WHITE)
        lives_text = font.render(f"Firewall Integrity: {lives}", True, GOLD)
        screen.blit(score_text, (20, 20))
        screen.blit(lives_text, (WIDTH - lives_text.get_width() - 20, 20))

    elif state == "game_over":
        over = big_font.render("SYSTEM BREACHED!", True, RED)
        final_score = font.render(f"Final Score: {score}", True, WHITE)
        restart = font.render("Press SPACE to Reboot", True, PLAYER_COLOR)
        screen.blit(over, (WIDTH // 2 - over.get_width() // 2, HEIGHT // 2 - 80))
        screen.blit(final_score, (WIDTH // 2 - final_score.get_width() // 2, HEIGHT // 2))
        screen.blit(restart, (WIDTH // 2 - restart.get_width() // 2, HEIGHT // 2 + 60))

    pygame.display.flip()

pygame.quit()


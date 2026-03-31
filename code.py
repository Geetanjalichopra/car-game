import pygame
import random
import sys
import os

pygame.init()
pygame.mixer.init()

# ---------------- PATH FIX (IMPORTANT FOR EXE) ----------------
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# ---------------- SCREEN ----------------
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

clock = pygame.time.Clock()

# ---------------- COLORS ----------------
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
YELLOW = (255, 255, 0)
RED = (200, 0, 0)

# ---------------- FONTS ----------------
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

# ---------------- LOAD ASSETS ----------------
player_car = pygame.image.load(resource_path("assets/player_car.png"))
enemy_car = pygame.image.load(resource_path("assets/enemy_car.png"))

player_car = pygame.transform.scale(player_car, (50, 90))
enemy_car = pygame.transform.scale(enemy_car, (50, 90))

crash_sound = pygame.mixer.Sound(resource_path("assets/crash.wav"))
pygame.mixer.music.load(resource_path("assets/bg_music.mp3"))
pygame.mixer.music.play(-1)

# ---------------- ROAD ----------------
ROAD_WIDTH = 400
ROAD_X = (WIDTH - ROAD_WIDTH) // 2
LANE_WIDTH = ROAD_WIDTH // 2

# ---------------- PLAYER ----------------
player_x = ROAD_X + LANE_WIDTH // 2 - 25
player_y = HEIGHT - 120
player_speed = 7

# ---------------- ENEMIES ----------------
enemy_speed = 5
enemies = []

def create_enemy():
    lane = random.choice([0, 1])
    x = ROAD_X + lane * LANE_WIDTH + LANE_WIDTH // 2 - 25
    y = random.randint(-600, -100)
    return pygame.Rect(x, y, 50, 90)

def reset_game():
    global enemies, score, enemy_speed
    enemies = [create_enemy() for _ in range(3)]
    score = 0
    enemy_speed = 5

reset_game()

# ---------------- FUNCTIONS ----------------
def draw_road():
    screen.fill(WHITE)
    pygame.draw.rect(screen, GRAY, (ROAD_X, 0, ROAD_WIDTH, HEIGHT))
    pygame.draw.line(screen, YELLOW, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 5)

def show_info():
    score_text = font.render(f"Score: {score}", True, WHITE)
    speed_text = font.render(f"Speed: {int(enemy_speed)}", True, WHITE)
    screen.blit(score_text, (20, 20))
    screen.blit(speed_text, (20, 60))

def game_over_screen():
    screen.fill(GRAY)
    text = big_font.render("GAME OVER", True, RED)
    restart = font.render("Press R to Restart | Q to Quit", True, WHITE)
    screen.blit(text, (220, 250))
    screen.blit(restart, (180, 320))
    pygame.display.update()

# ---------------- MAIN GAME LOOP ----------------
def game_loop():
    global player_x, enemy_speed, score

    running = True
    while running:
        draw_road()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # SPEED CONTROL
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and enemy_speed < 15:
                    enemy_speed += 1
                if event.key == pygame.K_DOWN and enemy_speed > 3:
                    enemy_speed -= 1

        # MOVEMENT
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > ROAD_X:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < ROAD_X + ROAD_WIDTH - 50:
            player_x += player_speed

        player_rect = pygame.Rect(player_x, player_y, 50, 90)
        screen.blit(player_car, (player_x, player_y))

        # ENEMIES
        for enemy in enemies:
            enemy.y += enemy_speed
            screen.blit(enemy_car, (enemy.x, enemy.y))

            if enemy.y > HEIGHT:
                enemy.y = random.randint(-600, -100)
                score += 1

            # COLLISION
            if player_rect.colliderect(enemy):
                crash_sound.play()
                pygame.mixer.music.stop()

                game_over = True
                while game_over:
                    game_over_screen()

                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            sys.exit()

                    keys = pygame.key.get_pressed()
                    if keys[pygame.K_r]:
                        reset_game()
                        pygame.mixer.music.play(-1)
                        game_loop()
                    if keys[pygame.K_q]:
                        pygame.quit()
                        sys.exit()

        show_info()
        pygame.display.update()
        clock.tick(60)

# ---------------- RUN ----------------
game_loop()
import pygame
import random
import sys

# ---------------- INIT ----------------
pygame.init()

try:
    pygame.mixer.init()
    SOUND = True
except:
    SOUND = False

# ---------------- SCREEN ----------------
WIDTH = 600
HEIGHT = 600
CELL_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# ---------------- FONT ----------------
font = pygame.font.SysFont("Arial", 30)

# ---------------- IMAGES ----------------
snake_head = pygame.image.load("assets/images/snake_head.png")
snake_body = pygame.image.load("assets/images/snake_body.png")
apple = pygame.image.load("assets/images/apple.png")
grass = pygame.image.load("assets/images/grass.png")

snake_head = pygame.transform.scale(snake_head, (CELL_SIZE, CELL_SIZE))
snake_body = pygame.transform.scale(snake_body, (CELL_SIZE, CELL_SIZE))
apple = pygame.transform.scale(apple, (CELL_SIZE, CELL_SIZE))
grass = pygame.transform.scale(grass, (WIDTH, HEIGHT))

# ---------------- SOUNDS ----------------
eat_sound = None
gameover_sound = None

if SOUND:
    try:
        eat_sound = pygame.mixer.Sound("assets/sounds/eat.wav")
    except:
        eat_sound = None

    try:
        gameover_sound = pygame.mixer.Sound("assets/sounds/game_over.wav")
    except:
        gameover_sound = None

    # 🎵 BACKGROUND MUSIC (MP3)
    try:
        pygame.mixer.music.load("assets/sounds/background.mp3")
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)
    except Exception as e:
        print("⚠ Background music not working:", e)

# ---------------- SNAKE ----------------
snake = [(300, 300)]
dx = CELL_SIZE
dy = 0

# ---------------- FOOD ----------------
food = (
    random.randrange(0, WIDTH, CELL_SIZE),
    random.randrange(0, HEIGHT, CELL_SIZE)
)

score = 0
running = True

# ---------------- GAME LOOP ----------------
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT and dx == 0:
                dx = -CELL_SIZE
                dy = 0

            elif event.key == pygame.K_RIGHT and dx == 0:
                dx = CELL_SIZE
                dy = 0

            elif event.key == pygame.K_UP and dy == 0:
                dx = 0
                dy = -CELL_SIZE

            elif event.key == pygame.K_DOWN and dy == 0:
                dx = 0
                dy = CELL_SIZE

    # Move snake
    head = (snake[0][0] + dx, snake[0][1] + dy)

    # Wall collision
    if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
        running = False

    # Self collision
    if head in snake:
        running = False

    snake.insert(0, head)

    # Eat food
    if head == food:
        score += 1
        if eat_sound:
            eat_sound.play()

        food = (
            random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE)
        )
    else:
        snake.pop()

    # ---------------- DRAW ----------------
    screen.blit(grass, (0, 0))

    for i, segment in enumerate(snake):
        if i == 0:
            screen.blit(snake_head, segment)
        else:
            screen.blit(snake_body, segment)

    screen.blit(apple, food)

    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(10)

# ---------------- GAME OVER ----------------
if SOUND:
    pygame.mixer.music.stop()
    if gameover_sound:
        gameover_sound.play()

screen.blit(grass, (0, 0))

game_over = font.render("GAME OVER", True, (255, 0, 0))
final_score = font.render(f"Final Score: {score}", True, (0, 0, 0))

screen.blit(game_over, (200, 250))
screen.blit(final_score, (180, 300))

pygame.display.update()
pygame.time.wait(3000)

pygame.quit()
sys.exit()
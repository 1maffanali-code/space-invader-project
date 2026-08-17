import math
import random
import pygame

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 380
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 40
BULLET_SPEED_Y = 10
COLLISION_DISTANCE = 27
NUM_OF_ENEMIES = 7

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invader")

background = pygame.image.load('background.png').convert()
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_icon(pygame.image.load('ufo.png'))
playerImg = pygame.image.load('player.png').convert_alpha()
playerImg = pygame.transform.scale(playerImg, (75, 75))
bulletImg = pygame.image.load('bullet.png').convert_alpha()
bulletImg = pygame.transform.scale(bulletImg, (32, 32))
enemy_icon = pygame.image.load('enemy.png').convert_alpha()
enemy_icon = pygame.transform.scale(enemy_icon, (64, 64))

font = pygame.font.Font('freesansbold.ttf', 32)
over_font = pygame.font.Font('freesansbold.ttf', 64)

playerX, playerY = PLAYER_START_X, PLAYER_START_Y
playerX_change = 0
enemyImg = [enemy_icon for _ in range(NUM_OF_ENEMIES)]
enemyX = [random.randint(0, SCREEN_WIDTH - 64) for _ in range(NUM_OF_ENEMIES)]
enemyY = [random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX) for _ in range(NUM_OF_ENEMIES)]
enemyX_change = [ENEMY_SPEED_X] * NUM_OF_ENEMIES
enemyY_change = [ENEMY_SPEED_Y] * NUM_OF_ENEMIES

bulletX, bulletY = 0, PLAYER_START_Y
bullet_state = "ready" 

score_value = 0

def show_score(x=10, y=10):
    score = font.render(f"Score : {score_value}", True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))

def is_collision(eX, eY, bX, bY):
    # Calculates distance between bullet and enemy
    return math.hypot(eX - bX, eY - bY) < COLLISION_DISTANCE

running = True
while running:
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            elif event.key == pygame.K_RIGHT:
                playerX_change = 5
            elif event.key == pygame.K_SPACE and bullet_state == "ready":
                bulletX = playerX
                fire_bullet(bulletX, bulletY)
                
        if event.type == pygame.KEYUP and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
            playerX_change = 0

    playerX = max(0, min(playerX + playerX_change, SCREEN_WIDTH - 64))

    for i in range(NUM_OF_ENEMIES):
        # Game Over Check
        if enemyY[i] > 340:
            for j in range(NUM_OF_ENEMIES):
                enemyY[j] = 2000
            game_over_text()
            break

        enemyX[i] += enemyX_change[i]
        if enemyX[i] <= 0 or enemyX[i] >= SCREEN_WIDTH - 64:
            enemyX_change[i] *= -1
            enemyY[i] += enemyY_change[i]

        if is_collision(enemyX[i], enemyY[i], bulletX, bulletY):
            bulletY = PLAYER_START_Y
            bullet_state = "ready"
            score_value += 1
            enemyX[i] = random.randint(0, SCREEN_WIDTH - 64)
            enemyY[i] = random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX)

        screen.blit(enemyImg[i], (enemyX[i], enemyY[i]))

    if bulletY <= 0:
        bulletY = PLAYER_START_Y
        bullet_state = "ready"
    elif bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= BULLET_SPEED_Y

    screen.blit(playerImg, (playerX, playerY))
    show_score()
    pygame.display.update()

pygame.quit()
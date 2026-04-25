import pygame
import random
import os

# 1. Sound & Game Initialization
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
pygame.mixer.init()

# Force Python to look in the folder where this script is saved
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Screen Settings
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter: Sky Edition")

# Colors
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
DARK_BLUE = (0, 20, 100)

clock = pygame.time.Clock()

# 2. Load Assets (Matching your screenshot names)
try:
    # Images (Assuming .png)
    background_img = pygame.image.load("background.png")
    player_img = pygame.image.load("spaceship.png")
    enemy_img = pygame.image.load("alien.png")
    
    background_img = pygame.transform.scale(background_img, (WIDTH, HEIGHT))
    player_img = pygame.transform.scale(player_img, (50, 50))
    enemy_img = pygame.transform.scale(enemy_img, (50, 50))

    # Sounds
    shoot_sound = pygame.mixer.Sound("laser.mp3") 
    pygame.mixer.music.load("music.mp3")
    pygame.mixer.music.play(-1) 
    pygame.mixer.music.set_volume(0.3)

except Exception as e:
    print(f"Wait! A file might be named wrong: {e}")

# 3. Game Variables
player_x, player_y = 275, 500
player_speed = 7

bullet_x, bullet_y = 0, 0
bullet_speed = 14
bullet_state = "ready" 

enemy_x = random.randint(0, 550)
enemy_y = -50
enemy_speed = 4

score = 0
font = pygame.font.Font(None, 36)
game_over_font = pygame.font.Font(None, 80)

def show_score(x, y):
    score_render = font.render(f"Score: {score}", True, DARK_BLUE)
    screen.blit(score_render, (x, y))

# 4. Main Game Loop
running = True
game_active = True

while running:
    screen.blit(background_img, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # MOUSE SHOOTING
        if event.type == pygame.MOUSEBUTTONDOWN and game_active:
            if event.button == 1 and bullet_state == "ready":
                try:
                    shoot_sound.play()
                except:
                    pass
                
                bullet_x = player_x + 22 
                bullet_y = player_y
                bullet_state = "fire"

    if game_active:
        # WASD MOVEMENT
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and player_x > 0:            
            player_x -= player_speed
        if keys[pygame.K_d] and player_x < WIDTH - 50:   
            player_x += player_speed
        if keys[pygame.K_w] and player_y > 0:            
            player_y -= player_speed
        if keys[pygame.K_s] and player_y < HEIGHT - 50:  
            player_y += player_speed

        # Bullet Movement
        if bullet_state == "fire":
            pygame.draw.rect(screen, YELLOW, (bullet_x, bullet_y, 5, 15))
            bullet_y -= bullet_speed
            if bullet_y <= 0:
                bullet_state = "ready"

        # Enemy Movement
        enemy_y += enemy_speed
        if enemy_y > HEIGHT:
            enemy_y = -50
            enemy_x = random.randint(0, 550)

        # Collision Handling
        player_rect = pygame.Rect(player_x, player_y, 50, 50)
        enemy_rect = pygame.Rect(enemy_x, enemy_y, 50, 50)
        bullet_rect = pygame.Rect(bullet_x, bullet_y, 5, 15)

        if bullet_state == "fire" and bullet_rect.colliderect(enemy_rect):
            score += 1
            bullet_state = "ready"
            enemy_y = -50
            enemy_x = random.randint(0, 550)
            enemy_speed += 0.1 

        if player_rect.colliderect(enemy_rect):
            game_active = False
            pygame.mixer.music.stop() 

        # Drawing
        screen.blit(player_img, (player_x, player_y))
        screen.blit(enemy_img, (enemy_x, enemy_y))
        show_score(10, 10)
    
    else:
        # Game Over Screen
        over_text = game_over_font.render("GAME OVER", True, RED)
        screen.blit(over_text, (130, 250))
        final_score = font.render(f"Final Score: {score}", True, DARK_BLUE)
        screen.blit(final_score, (230, 330))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
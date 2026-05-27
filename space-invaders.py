# importing all the required libraries
import pygame
from pygame.locals import *
from sys import exit
import random

pygame.init()

clock = pygame.time.Clock()

# declaring windows/surface width and height
size = width, height = 740, 480
screen = pygame.display.set_mode(size)

# loads a new image from a file and convert()
# will create a copy of image on surface
img = pygame.image.load("Goat.png")
img = pygame.transform.scale(img, (50, 50))

enemy_img = pygame.image.load("enemy.png")
enemy_img = pygame.transform.scale(enemy_img, (50, 50))

bullet_img = pygame.image.load("bullet.png")
bullet_img = pygame.transform.scale(bullet_img, (40, 40))

x, y = 0, 400

bullets = []
bullet_speed = 3

enemies = []
enemy_speed = 2

spawn_timer = 0
spawn_delay = 120
hardness = 0

game_over = False

# Score-System
score = 0
highscore = 0

font = pygame.font.SysFont(None, 36)

# Schuss-Delay
shoot_delay = 400  # Millisekunden
last_shot_time = 0


def check_collision(px, py, enemy_list):
    player_rect = pygame.Rect(px, py, 50, 50)

    for enemy in enemy_list:
        enemy_rect = pygame.Rect(enemy[0], enemy[1], 50, 50)

        if player_rect.colliderect(enemy_rect):
            return True

    return False


def kill_Nappa(bullet_list, enemy_list):
    global score

    for enemy in enemy_list[:]:
        enemy_rect = pygame.Rect(enemy[0], enemy[1], 50, 50)

        for bullet in bullet_list[:]:
            bullet_rect = pygame.Rect(bullet[0], bullet[1], 40, 40)

            if bullet_rect.colliderect(enemy_rect):

                enemy_list.remove(enemy)
                #bullet_list.remove(bullet)

                # Punkte fürs Treffen
                score += 10

                return


while True:

    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            exit()

        if event.type == KEYDOWN:

            if event.key == K_SPACE:

                if game_over:

                    # Spiel zurücksetzen
                    x, y = 0, 400

                    bullets = []
                    enemies = []

                    spawn_timer = 0
                    hardness = 0

                    score = 0

                    game_over = False

                else:

                    # Schuss-Delay prüfen
                    if current_time - last_shot_time >= shoot_delay:

                        bullets.append([x + 5, y, 0])

                        last_shot_time = current_time

    screen.fill((255, 255, 255))

    if game_over:

        # Highscore speichern
        if score > highscore:
            highscore = score

        # Game Over Text
        font_big = pygame.font.SysFont(None, 80)

        text = font_big.render("GAME OVER", True, (255, 0, 0))

        screen.blit(
            text,
            (width // 2 - text.get_width() // 2, height // 2 - 80)
        )

        # Neustart Hinweis
        font_small = pygame.font.SysFont(None, 40)

        restart_text = font_small.render(
            "Leertaste zum Neustarten",
            True,
            (0, 0, 0)
        )

        screen.blit(
            restart_text,
            (width // 2 - restart_text.get_width() // 2, height // 2)
        )

        # Finaler Score
        score_text = font_small.render(
            f"Score: {score}",
            True,
            (0, 0, 0)
        )

        highscore_text = font_small.render(
            f"Highscore: {highscore}",
            True,
            (0, 0, 0)
        )

        screen.blit(
            score_text,
            (width // 2 - score_text.get_width() // 2, height // 2 + 50)
        )

        screen.blit(
            highscore_text,
            (width // 2 - highscore_text.get_width() // 2, height // 2 + 90)
        )

    else:

        # Bewegung
        keys = pygame.key.get_pressed()

        if keys[K_LEFT] and x > 0:
            x -= 5

        if keys[K_RIGHT] and x < width - 50:
            x += 5

        # Kollision Spieler
        if check_collision(x, y, enemies):
            game_over = True

        # Gegner töten
        kill_Nappa(bullets, enemies)

        # Zeitbasierter Score
        #score += 1

        # Highscore aktualisieren
        if score > highscore:
            highscore = score

        # Gegner spawnen
        spawn_timer += 1

        if spawn_timer >= spawn_delay - hardness:

            spawn_x = random.randint(0, width - 50)

            enemies.append([spawn_x, 0])

            spawn_timer = 0

        # Schwierigkeit erhöhen
        if hardness < 40:
            hardness += 1

        # Spieler zeichnen
        screen.blit(img, (x, y))

        # Kugeln bewegen
        for bullet in bullets[:]:

            bullet[1] -= bullet_speed
            bullet[2] -= 25

            rotated_bullet = pygame.transform.rotate(
                bullet_img,
                bullet[2]
            )

            screen.blit(rotated_bullet, (bullet[0], bullet[1]))

            if bullet[1] < 0:
                bullets.remove(bullet)

        # Gegner bewegen
        for enemy in enemies[:]:

            enemy[1] += enemy_speed

            screen.blit(enemy_img, (enemy[0], enemy[1]))

            # Gegner verpasst
            if enemy[1] > height:

                enemies.remove(enemy)

                # Punkteabzug
                score -= 100

                # Keine negativen Scores
                if score < 0:
                    score = 0

        # Score anzeigen
        score_text = font.render(
            f"Score: {score}",
            True,
            (0, 0, 0)
        )

        highscore_text = font.render(
            f"Highscore: {highscore}",
            True,
            (0, 0, 0)
        )

        screen.blit(score_text, (10, 10))
        screen.blit(highscore_text, (10, 40))

        clock.tick(120)

    pygame.display.update()
from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, width, height):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 85:
            self.rect.y += self.speed
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - 85:
            self.rect.y += self.speed

back = (200, 255, 255)
win_width = 600
win_height = 500
window = display.set_mode((win_width, win_height))
window.fill(back)

game = True
finish = False
clock = time.Clock()
FPS = 60

racket1 = Player('ball.png', 10, 200, 4, 20, 80)
racket2 = Player('ball.png', 560, 200, 4, 20, 80)
ball = GameSprite('ball.png', 200, 200, 4, 30, 30)

font.init()
font = font.Font(None, 30)
lose1 = font.render('Правый игрок проиграл!', True, (180, 0, 0))
lose2 = font.render('Левый игрок проиграл!', True, (180, 0, 0))

import pygame
import sys

# Инициализация Pygame
pygame.init()

# Настройки экрана
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong — Счётчик побед")

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Счётчики побед
player1_wins = 0
player2_wins = 0
winning_wins = 3  # Количество побед для выигрыша игры

# Шрифт для отображения счёта
font = pygame.font.Font(None, 74)

# Позиции и размеры ракеток
paddle_width = 15
paddle_height = 100
paddle1_y = HEIGHT // 2 - paddle_height // 2
paddle2_y = HEIGHT // 2 - paddle_height // 2

# Мяч
ball_size = 20
ball_x = WIDTH // 2 - ball_size // 2
ball_y = HEIGHT // 2 - ball_size // 2
ball_speed_x = 5
ball_speed_y = 5

# Игровой цикл
clock = pygame.time.Clock()
running = True

while running:
    # Обработка событий
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Движение ракеток (Player 1 — W/S, Player 2 — стрелки вверх/вниз)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and paddle1_y > 0:
        paddle1_y -= 5
    if keys[pygame.K_s] and paddle1_y < HEIGHT - paddle_height:
        paddle1_y += 5
    if keys[pygame.K_UP] and paddle2_y > 0:
        paddle2_y -= 5
    if keys[pygame.K_DOWN] and paddle2_y < HEIGHT - paddle_height:
        paddle2_y += 5

    # Движение мяча
    ball_x += ball_speed_x
    ball_y += ball_speed_y

    # Отскок от верхней и нижней границ
    if ball_y <= 0 or ball_y >= HEIGHT - ball_size:
        ball_speed_y *= -1

    # Проверка столкновений с ракетками
    paddle1_rect = pygame.Rect(0, paddle1_y, paddle_width, paddle_height)
    paddle2_rect = pygame.Rect(WIDTH - paddle_width, paddle2_y, paddle_width, paddle_height)
    ball_rect = pygame.Rect(ball_x, ball_y, ball_size, ball_size)

    if ball_rect.colliderect(paddle1_rect) or ball_rect.colliderect(paddle2_rect):
        ball_speed_x *= -1

    # Проверка выхода мяча за границы (зачёт победы)
    if ball_x <= 0:  # Мяч ушёл за левую границу — победа Player 2
        player2_wins += 1
        # Респавн мяча
        ball_x = WIDTH // 2 - ball_size // 2
        ball_y = HEIGHT // 2 - ball_size // 2
        ball_speed_x *= -1  # Меняем направление
    elif ball_x >= WIDTH - ball_size:  # Мяч ушёл за правую границу — победа Player 1
        player1_wins += 1
        # Респавн мяча
        ball_x = WIDTH // 2 - ball_size // 2
        ball_y = HEIGHT // 2 - ball_size // 2
        ball_speed_x *= -1  # Меняем направление

    # Проверка окончания игры (кто набрал нужное количество побед)
    if player1_wins >= winning_wins or player2_wins >= winning_wins:
        winner = "Игрок 1" if player1_wins > player2_wins else "Игрок 2"
        print(f"Игра окончена! Победил {winner}!")
        running = False

    # Отрисовка
    screen.fill(BLACK)

    # Рисуем ракетки и мяч
    pygame.draw.rect(screen, WHITE, (0, paddle1_y, paddle_width, paddle_height))  # Ракетка Player 1
    pygame.draw.rect(screen, WHITE, (WIDTH - paddle_width, paddle2_y, paddle_width, paddle_height))  # Ракетка Player 2
    pygame.draw.ellipse(screen, WHITE, (ball_x, ball_y, ball_size, ball_size))  # Мяч

    # Отображаем счёт побед
    score_text = font.render(f"{player1_wins} : {player2_wins}", True, WHITE)
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 10))

    # Обновляем экран
    pygame.display.flip()
    clock.tick(60)  # 60 FPS

pygame.quit()
sys.exit()

speed_x = 3
speed_y = 3

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if not finish:
        window.fill(back)
        racket1.update_l()
        racket2.update_r()
        ball.rect.x += speed_x
        ball.rect.y += speed_y

        if sprite.collide_rect(racket1, ball) or sprite.collide_rect(racket2, ball):
            speed_x *= -1

        if ball.rect.y > win_height - 30 or ball.rect.y < 0:
            speed_y *= -1

        if ball.rect.x < 0:
            finish = True
            window.blit(lose2, (180, 200))
            game_over = True

        if ball.rect.x > win_width - 30:
            finish = True
            window.blit(lose1, (180, 200))
            game_over = True

        racket1.reset()
        racket2.reset()
        ball.reset()
    display.update()
    clock.tick(FPS)
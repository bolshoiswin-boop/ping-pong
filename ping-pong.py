import pygame

WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FPS = 60

class Paddle:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 15, 90)
        self.speed = 7

    def move(self, up_key, down_key):
        keys = pygame.key.get_pressed()
        if keys[up_key] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[down_key] and self.rect.bottom < HEIGHT:
            self.rect.y += self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, WHITE, self.rect)

class Ball:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2, HEIGHT // 2, 15, 15)
        self.speed_x = 5
        self.speed_y = 5

    def move(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
            self.speed_y *= -1

    def reset(self):

        self.rect.center = (WIDTH // 2, HEIGHT // 2)
        self.speed_x *= -1

    def draw(self, screen):
        pygame.draw.ellipse(screen, WHITE, self.rect)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong: 2 Players Mode")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 60)

player_left = Paddle(15, HEIGHT // 2 - 45)

player_right = Paddle(WIDTH - 30, HEIGHT // 2 - 45)
ball = Ball()

score_l = 0
score_r = 0


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    player_left.move(pygame.K_w, pygame.K_s)      
    player_right.move(pygame.K_UP, pygame.K_DOWN)
    

    ball.move()

    if ball.rect.colliderect(player_left.rect) or ball.rect.colliderect(player_right.rect):
        ball.speed_x *= -1
        ball.rect.x += ball.speed_x 


    if ball.rect.left <= 0:
        score_r += 1
        ball.reset()
    if ball.rect.right >= WIDTH:
        score_l += 1
        ball.reset()


    screen.fill(BLACK)
    

    pygame.draw.aaline(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))
    score_text = font.render(f"{score_l}   {score_r}", True, WHITE)
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 30))

    player_left.draw(screen)
    player_right.draw(screen)
    ball.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
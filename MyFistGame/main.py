import pygame
import random

pygame.init()

WIDTH = 800
HEIGHT = 600
FPS = 60


class Player:
    def __init__(self):
        self.size = 50
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.speed = 5
        self.color = (0, 200, 255)

    def handle_input(self):
        keys = pygame.key.get_pressed()

        speed = self.speed
        if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
            speed *= 2

        if keys[pygame.K_LEFT]:
            self.x -= speed
        if keys[pygame.K_RIGHT]:
            self.x += speed
        if keys[pygame.K_UP]:
            self.y -= speed
        if keys[pygame.K_DOWN]:
            self.y += speed

    def stay_in_bounds(self):
        self.x = max(0, min(self.x, WIDTH - self.size))
        self.y = max(0, min(self.y, HEIGHT - self.size))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.get_rect())


class Food:
    def __init__(self):
        self.size = 30
        self.respawn()

    def respawn(self):
        self.x = random.randint(0, WIDTH - self.size)
        self.y = random.randint(0, HEIGHT - self.size)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 255, 100), self.get_rect())


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Food Collector OOP")

        self.clock = pygame.time.Clock()
        self.running = True

        self.player = Player()
        self.food = Food()
        self.score = 0

        self.font = pygame.font.SysFont(None, 36)

    def check_collision(self):
        if self.player.get_rect().colliderect(self.food.get_rect()):
            self.score += 1
            self.food.respawn()

    def draw(self):
        self.screen.fill((30, 30, 30))

        self.player.draw(self.screen)
        self.food.draw(self.screen)

        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (20, 20))

        pygame.display.flip()

    def run(self):
        while self.running:
            self.clock.tick(FPS)

            # Події
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            # Логіка
            self.player.handle_input()
            self.player.stay_in_bounds()
            self.check_collision()

            # Малювання
            self.draw()

        pygame.quit()


# Запуск гри
if __name__ == "__main__":
    game = Game()
    game.run()
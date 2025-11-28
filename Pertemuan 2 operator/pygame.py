import pygame
import random
import sys

# Inisialisasi Pygame
pygame.init()

# Konstanta
WIDTH, HEIGHT = 600, 600
GRID_SIZE = 20
GRID_WIDTH = WIDTH // GRID_SIZE
GRID_HEIGHT = HEIGHT // GRID_SIZE
FPS = 10

# Warna
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
DARK_GREEN = (0, 180, 0)
YELLOW = (255, 255, 0)

# Setup layar
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Game Snake - Tekan SPACE untuk Mulai')
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 24)

class Snake:
    def __init__(self):
        self.length = 1
        self.positions = [((WIDTH // 2), (HEIGHT // 2))]
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])
        self.color = GREEN
        self.score = 0

    def get_head_position(self):
        return self.positions[0]

    def update(self):
        cur = self.get_head_position()
        x, y = self.direction
        new = (((cur[0] + (x * GRID_SIZE)) % WIDTH), (cur[1] + (y * GRID_SIZE)) % HEIGHT)
        
        if len(self.positions) > 2 and new in self.positions[2:]:
            return False
        else:
            self.positions.insert(0, new)
            if len(self.positions) > self.length:
                self.positions.pop()
        return True

    def reset(self):
        self.length = 1
        self.positions = [((WIDTH // 2), (HEIGHT // 2))]
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])
        self.score = 0

    def render(self, surface):
        for i, p in enumerate(self.positions):
            if i == 0:
                # Kepala ular (lebih terang)
                pygame.draw.rect(surface, YELLOW, (p[0], p[1], GRID_SIZE, GRID_SIZE))
                pygame.draw.rect(surface, DARK_GREEN, (p[0], p[1], GRID_SIZE, GRID_SIZE), 1)
            else:
                # Badan ular
                pygame.draw.rect(surface, self.color, (p[0], p[1], GRID_SIZE, GRID_SIZE))
                pygame.draw.rect(surface, DARK_GREEN, (p[0], p[1], GRID_SIZE, GRID_SIZE), 1)

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.color = RED
        self.randomize_position()

    def randomize_position(self):
        self.position = (random.randint(0, GRID_WIDTH-1) * GRID_SIZE,
                        random.randint(0, GRID_HEIGHT-1) * GRID_SIZE)

    def render(self, surface):
        pygame.draw.rect(surface, self.color, (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(surface, WHITE, (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE), 1)

# Arah
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

def draw_grid(surface):
    for y in range(0, HEIGHT, GRID_SIZE):
        for x in range(0, WIDTH, GRID_SIZE):
            rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(surface, (40, 40, 40), rect, 1)

def main():
    snake = Snake()
    food = Food()
    game_over = False
    game_started = False

    while True:
        clock.tick(FPS)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if not game_started:
                    if event.key == pygame.K_SPACE:
                        game_started = True
                        snake.reset()
                        food.randomize_position()
                        game_over = False
                elif game_over:
                    if event.key == pygame.K_SPACE:
                        snake.reset()
                        food.randomize_position()
                        game_over = False
                else:
                    if event.key == pygame.K_UP and snake.direction != DOWN:
                        snake.direction = UP
                    elif event.key == pygame.K_DOWN and snake.direction != UP:
                        snake.direction = DOWN
                    elif event.key == pygame.K_LEFT and snake.direction != RIGHT:
                        snake.direction = LEFT
                    elif event.key == pygame.K_RIGHT and snake.direction != LEFT:
                        snake.direction = RIGHT

        if game_started and not game_over:
            if not snake.update():
                game_over = True

            if snake.get_head_position() == food.position:
                snake.length += 1
                snake.score += 10
                food.randomize_position()

        # Render
        screen.fill(BLACK)
        draw_grid(screen)

        if game_started:
            snake.render(screen)
            food.render(screen)

            # Tampilkan skor
            score_text = small_font.render(f'Skor: {snake.score}', True, WHITE)
            screen.blit(score_text, (10, 10))

            if game_over:
                game_over_text = font.render('GAME OVER!', True, RED)
                restart_text = small_font.render('Tekan SPACE untuk main lagi', True, WHITE)
                final_score = small_font.render(f'Skor Akhir: {snake.score}', True, YELLOW)
                
                screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 60))
                screen.blit(final_score, (WIDTH//2 - final_score.get_width()//2, HEIGHT//2 - 20))
                screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 20))
        else:
            # Layar awal
            title = font.render('GAME SNAKE', True, GREEN)
            start_text = small_font.render('Tekan SPACE untuk memulai', True, WHITE)
            controls_text1 = small_font.render('Gunakan Arrow Keys untuk bergerak', True, WHITE)
            controls_text2 = small_font.render('Makan makanan merah untuk tumbuh!', True, YELLOW)
            
            screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//2 - 80))
            screen.blit(start_text, (WIDTH//2 - start_text.get_width()//2, HEIGHT//2 - 20))
            screen.blit(controls_text1, (WIDTH//2 - controls_text1.get_width()//2, HEIGHT//2 + 20))
            screen.blit(controls_text2, (WIDTH//2 - controls_text2.get_width()//2, HEIGHT//2 + 50))

        pygame.display.update()

if __name__ == '__main__':
    main()
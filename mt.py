import pygame
import random
import sys

# Initialize Pygame and mixer
pygame.init()
pygame.mixer.init()

# Window setup
WIDTH, HEIGHT = 400, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Magic Tiles Hindi")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
TILE_COLOR = (0, 0, 0)
TILE_HIT_COLOR = (50, 205, 50)  # Green when tapped

# Fonts
FONT = pygame.font.SysFont("Arial", 28)
BIG_FONT = pygame.font.SysFont("Arial", 48)

# Game settings
FPS = 60
TILE_WIDTH = WIDTH // 4
TILE_HEIGHT = 150
TILE_SPEED = 4
TILE_SPAWN_RATE = 60  # 60 frames = 1 tile per second (manual BPM-based beat sync)

# Load Hindi song (replace with your own .mp3)
pygame.mixer.music.load("PYTHON/MagicTilesGame/songs/Humma Humma.mp3")
pygame.mixer.music.play()

clock = pygame.time.Clock()

class Tile:
    def __init__(self, x):
        self.rect = pygame.Rect(x, -TILE_HEIGHT, TILE_WIDTH, TILE_HEIGHT)
        self.clicked = False
        self.color = TILE_COLOR

    def move(self):
        self.rect.y += TILE_SPEED

    def draw(self, win):
        pygame.draw.rect(win, self.color, self.rect)

def draw_window(tiles, score):
    WIN.fill(WHITE)
    for tile in tiles:
        tile.draw(WIN)
    score_text = FONT.render(f"Score: {score}", True, BLACK)
    WIN.blit(score_text, (10, 10))
    pygame.display.update()

def game_over_screen(score):
    WIN.fill(WHITE)
    text = BIG_FONT.render("Game Over", True, BLACK)
    WIN.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - 60))
    score_text = FONT.render(f"Your Score: {score}", True, BLACK)
    WIN.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2))
    pygame.display.update()
    pygame.mixer.music.stop()
    pygame.time.delay(2500)
    pygame.quit()
    sys.exit()

def main():
    tiles = []
    score = 0
    spawn_timer = 0

    running = True
    while running:
        clock.tick(FPS)
        spawn_timer += 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                for tile in tiles:
                    if tile.rect.collidepoint(pos) and not tile.clicked:
                        tile.clicked = True
                        tile.color = TILE_HIT_COLOR
                        score += 1
                        break

        if spawn_timer >= TILE_SPAWN_RATE:
            col = random.randint(0, 3)
            x = col * TILE_WIDTH
            tiles.append(Tile(x))
            spawn_timer = 0

        for tile in tiles[:]:
            tile.move()
            if tile.rect.top > HEIGHT:
                if not tile.clicked:
                    game_over_screen(score)
                else:
                    if tile in tiles:
                        tiles.remove(tile)

        draw_window(tiles, score)

if __name__ == "__main__":
    main()

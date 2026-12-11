import pygame
import random
import sys

pygame.init()

# Constants
GRID_WIDTH, GRID_HEIGHT, CELL_SIZE = 15, 15, 40
WINDOW_WIDTH = GRID_WIDTH * CELL_SIZE
WINDOW_HEIGHT = GRID_HEIGHT * CELL_SIZE
HIGHSCORE_FILE = "highscore.txt"

# Modern Ocean Slate Theme (Clean & Professional)
BG_COLOR = (15, 23, 42)         # Deep Slate Navy
GRID_COLOR = (30, 41, 59)       # Soft Slate Grid
SNAKE_HEAD = (56, 189, 248)     # Crisp Sky Blue
SNAKE_BODY = (2, 132, 199)      # Ocean Blue
FOOD_COLOR = (251, 113, 133)    # Coral Red
TEXT_WHITE = (248, 250, 252)    # Clean White
GOLD_TEXT = (250, 204, 21)      # Warm Gold

def load_high_score():
    try:
        with open(HIGHSCORE_FILE, "r") as file:
            return int(file.read().strip())
    except (FileNotFoundError, ValueError):
        return 0

def save_high_score(new_high_score):
    with open(HIGHSCORE_FILE, "w") as file:
        file.write(str(new_high_score))

def reset_game():
    snake = [(7, 7)]
    direction = 'RIGHT'
    score = 0
    food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
    while food in snake:
        food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
    return snake, direction, score, food

def main():
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Snake game with aditya")
    clock = pygame.time.Clock()

    font_large = pygame.font.SysFont(None, 44)
    font_medium = pygame.font.SysFont(None, 25)

    snake, direction, score, food = reset_game()
    high_score = load_high_score()
    new_record = False
    running = True
    game_over = False
    next_direction = direction

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if game_over:
                    if event.key == pygame.K_r:
                        snake, direction, score, food = reset_game()
                        next_direction = direction
                        new_record = False
                        game_over = False
                    elif event.key == pygame.K_q:
                        running = False
                else:
                    if event.key == pygame.K_UP and direction != 'DOWN':
                        next_direction = 'UP'
                    elif event.key == pygame.K_DOWN and direction != 'UP':
                        next_direction = 'DOWN'
                    elif event.key == pygame.K_LEFT and direction != 'RIGHT':
                        next_direction = 'LEFT'
                    elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                        next_direction = 'RIGHT'

        if not game_over:
            direction = next_direction
            head_x, head_y = snake[0]

            if direction == 'RIGHT':
                head_x += 1
            elif direction == 'LEFT':
                head_x -= 1
            elif direction == 'UP':
                head_y -= 1
            elif direction == 'DOWN':
                head_y += 1

            new_head = (head_x, head_y)

            if (head_x < 0 or head_x >= GRID_WIDTH or
                head_y < 0 or head_y >= GRID_HEIGHT or
                new_head in snake):
                game_over = True
            else:
                snake.insert(0, new_head)
                if new_head == food:
                    score += 10
                    if score > high_score:
                        high_score = score
                        new_record = True
                        save_high_score(high_score)

                    while True:
                        food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
                        if food not in snake:
                            break
                else:
                    snake.pop()

        # Drawing
        screen.fill(BG_COLOR)

        for x in range(GRID_WIDTH):
            for y in range(GRID_HEIGHT):
                rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, GRID_COLOR, rect, 1)

        food_rect = pygame.Rect(food[0] * CELL_SIZE, food[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, FOOD_COLOR, food_rect, border_radius=10)

        for i, segment in enumerate(snake):
            seg_rect = pygame.Rect(segment[0] * CELL_SIZE, segment[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            color = SNAKE_HEAD if i == 0 else SNAKE_BODY
            pygame.draw.rect(screen, color, seg_rect, border_radius=7 if i == 0 else 4)

        current_fps = min(2 + (score // 30), 20)
        score_surface = font_medium.render(
            f"Score: {score}  |  High Score: {high_score}  |  Speed: {current_fps} FPS",
            True, TEXT_WHITE
        )
        screen.blit(score_surface, (15, 12))

        if game_over:
            overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            overlay.fill((10, 15, 28, 200))
            screen.blit(overlay, (0, 0))

            over_text = font_large.render("GAME OVER", True, FOOD_COLOR)
            score_text = font_medium.render(f"Final Score: {score}", True, TEXT_WHITE)
            msg = f"NEW HIGH SCORE: {high_score}!" if new_record else f"Highest Score: {high_score}"
            high_text = font_medium.render(msg, True, GOLD_TEXT)
            restart_text = font_medium.render("Press 'R' to Restart or 'Q' to Quit", True, TEXT_WHITE)

            screen.blit(over_text, over_text.get_rect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 - 55)))
            screen.blit(score_text, score_text.get_rect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 - 10)))
            screen.blit(high_text, high_text.get_rect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 + 25)))
            screen.blit(restart_text, restart_text.get_rect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 + 70)))

        pygame.display.flip()
        clock.tick(current_fps)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

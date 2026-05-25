import pygame
from collections import deque
import random

pygame.init()

# Window settings
WIDTH, HEIGHT = 850, 780
ROWS, COLS = 15, 15
CELL_SIZE = 40
GRID_OFFSET_X = 125
GRID_OFFSET_Y = 90

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Algorithm Visualization Simulator - PyGame")

clock = pygame.time.Clock()

# Colors
WHITE = (245, 245, 245)
BLACK = (25, 25, 25)
GRAY = (200, 200, 200)
DARK_GRAY = (80, 80, 80)
BLUE = (40, 120, 255)
GREEN = (50, 200, 90)
RED = (230, 70, 70)
YELLOW = (255, 210, 60)
PURPLE = (150, 90, 255)

font = pygame.font.SysFont("arial", 24)
small_font = pygame.font.SysFont("arial", 18)

def generate_random_maze():
    maze = []

    for row in range(15):
        current_row = []

        for col in range(15):

            # Keep start and goal open
            if (row == 0 and col == 0) or (row == 14 and col == 14):
                current_row.append(0)

            else:
                # Random wall generation
                if random.random() < 0.32:
                    current_row.append(1)
                else:
                    current_row.append(0)

        maze.append(current_row)

    return maze


MAZE = generate_random_maze()

START = (0, 0)
GOAL = (14, 14)

player_pos = list(START)
ai_path = []
visited_cells = set()
message = "Arrow Keys = Move | A = Run BFS AI Solver | R = Generate New Maze"

path_length = 0
nodes_explored = 0

def draw_text(text, x, y, color=BLACK, font_obj=font):
    img = font_obj.render(text, True, color)
    screen.blit(img, (x, y))


def draw_grid():
    for row in range(ROWS):
        for col in range(COLS):
            x = GRID_OFFSET_X + col * CELL_SIZE
            y = GRID_OFFSET_Y + row * CELL_SIZE

            rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

            if MAZE[row][col] == 1:
                pygame.draw.rect(screen, DARK_GRAY, rect)
            else:
                pygame.draw.rect(screen, WHITE, rect)

            if (row, col) in visited_cells:
                pygame.draw.rect(screen, PURPLE, rect)

            if (row, col) in ai_path:
                pygame.draw.rect(screen, YELLOW, rect)

            if (row, col) == START:
                pygame.draw.rect(screen, GREEN, rect)

            if (row, col) == GOAL:
                pygame.draw.rect(screen, RED, rect)

            pygame.draw.rect(screen, GRAY, rect, 1)

    # Draw player
    px = GRID_OFFSET_X + player_pos[1] * CELL_SIZE + CELL_SIZE // 2
    py = GRID_OFFSET_Y + player_pos[0] * CELL_SIZE + CELL_SIZE // 2
    pygame.draw.circle(screen, BLUE, (px, py), CELL_SIZE // 3)


def is_valid(row, col):
    return 0 <= row < ROWS and 0 <= col < COLS and MAZE[row][col] == 0


def bfs_path(start, goal):
    queue = deque([start])
    visited = {start}
    parent = {}

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        current = queue.popleft()
        visited_cells.add(current)

        if current == goal:
            path = []
            while current != start:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()
            return path

        for dr, dc in directions:
            next_row = current[0] + dr
            next_col = current[1] + dc
            neighbor = (next_row, next_col)

            if is_valid(next_row, next_col) and neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return []


def reset_game():
    global player_pos, ai_path, visited_cells, message, MAZE

    MAZE = generate_random_maze()
    player_pos = list(START)
    ai_path = []
    visited_cells = set()
    message = "Arrow Keys = Move | A = Run BFS AI Solver | R = Reset Maze"


def move_player(dr, dc):
    global message
    new_row = player_pos[0] + dr
    new_col = player_pos[1] + dc

    if is_valid(new_row, new_col):
        player_pos[0] = new_row
        player_pos[1] = new_col

    if tuple(player_pos) == GOAL:
        message = "You reached the goal! Press R to restart."


running = True

while running:
    screen.fill((235, 240, 250))

    draw_text("AI Algorithm Visualization Simulator", 210, 20, BLACK)
    draw_text("Status: " + message, 80, 705, BLACK, small_font)
    draw_text("Controls: Arrow Keys = Move | A = Run BFS AI Solver | R = Generate New Maze", 80, 730, BLACK, small_font)
    draw_text("Legend: Green = Start | Red = Goal | Yellow = AI Path | Purple = Explored | Blue = Player", 80, 755, BLACK, small_font)

    draw_grid()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                move_player(-1, 0)

            elif event.key == pygame.K_DOWN:
                move_player(1, 0)

            elif event.key == pygame.K_LEFT:
                move_player(0, -1)

            elif event.key == pygame.K_RIGHT:
                move_player(0, 1)

            elif event.key == pygame.K_a:
                visited_cells = set()
                ai_path = bfs_path(tuple(player_pos), GOAL)
                path_length = len(ai_path)
                nodes_explored = len(visited_cells)
                if ai_path:
                    message = f"AI found path using BFS | Path Length: {path_length} | Nodes Explored: {nodes_explored}"
                else:
                    message = f"No path found | Nodes Explored: {nodes_explored} | Press R to generate a new maze."

            elif event.key == pygame.K_r:
                reset_game()

    pygame.display.update()
    clock.tick(60)

pygame.quit()
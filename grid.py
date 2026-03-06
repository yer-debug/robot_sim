import pygame
import robot

GRID_SIZE = 5
CELL_SIZE = 100

WIDTH = GRID_SIZE * CELL_SIZE
HEIGHT = GRID_SIZE * CELL_SIZE

# ======== ADD YOUR GRID OBJECTS HERE ========
OBSTACLES = [(1, 2), (3, 3)]  # red squares
TARGETS = [(4, 4)]            # yellow squares
# ============================================

def draw_grid(screen):
    screen.fill((30, 30, 30))  # background color

    rx, ry = robot.get_position()  # robot position

    for y in range(GRID_SIZE):
        for x in range(GRID_SIZE):
            rect = pygame.Rect(
                x * CELL_SIZE,
                y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            # Draw cell border
            pygame.draw.rect(screen, (200, 200, 200), rect, 1)

            # Draw obstacles
            if (x, y) in OBSTACLES:
                pygame.draw.rect(screen, (255, 0, 0), rect)

            # Draw targets
            elif (x, y) in TARGETS:
                pygame.draw.rect(screen, (255, 255, 0), rect)

            # Draw robot
            if x == rx and y == ry:
                pygame.draw.rect(screen, (0, 255, 0), rect)

    pygame.display.update()
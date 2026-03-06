import pygame
import robot
import grid

def main():
    pygame.init()

    screen = pygame.display.set_mode((grid.WIDTH, grid.HEIGHT))
    pygame.display.set_caption("Robot Simulation")

    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                # Move robot
                if event.key == pygame.K_w:
                    robot.move_up()
                if event.key == pygame.K_s:
                    robot.move_down()
                if event.key == pygame.K_a:
                    robot.move_left()
                if event.key == pygame.K_d:
                    robot.move_right()

                # ======= CHECK ROBOT POSITION AFTER MOVE =======
                rx, ry = robot.get_position()

                if (rx, ry) in grid.OBSTACLES:
                    print("💥 Hit obstacle!")
                elif (rx, ry) in grid.TARGETS:
                    print("🏆 Goal reached!")
                # ===============================================

        # Draw grid and robot
        grid.draw_grid(screen)

    pygame.quit()

if __name__ == "__main__":
    main()
import pygame
import sys

# Constants
WIDTH = 400
HEIGHT = 500
SHAPE_DIM = 50

# Global Variables
shape_x = WIDTH // 2
shape_y = HEIGHT // 2


# Initialization
def init():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))

    pygame.display.set_caption("Shape Moving")
    return screen


# Update Logic
def update():
    global shape_x, shape_y

    keys = pygame.key.get_pressed()

    # Move right
    if keys[pygame.K_RIGHT]:
        shape_x += 3

    # Move left
    if keys[pygame.K_LEFT]:
        shape_x -= 3

    # Move up
    if keys[pygame.K_UP]:
        shape_y -= 3

    # Move down
    if keys[pygame.K_DOWN]:
        shape_y += 3

    # Prevent movement outside the left boundary
    if shape_x < 0:
        shape_x = 0

    # Prevent movement outside the right boundary
    if shape_x > WIDTH - SHAPE_DIM:
        shape_x = WIDTH - SHAPE_DIM

    # Prevent movement outside the top boundary
    if shape_y < 0:
        shape_y = 0

    # Prevent movement outside the bottom boundary
    if shape_y > HEIGHT - SHAPE_DIM:
        shape_y = HEIGHT - SHAPE_DIM


# Draw
def draw(screen):
    screen.fill((255, 255, 255))

    pygame.draw.rect(
        screen,
        (255, 0, 0),
        (shape_x, shape_y, SHAPE_DIM, SHAPE_DIM)
    )

    pygame.display.flip()


# Main Loop
def main():
    screen = init()
    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Press Escape to exit
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        update()
        draw(screen)
        clock.tick(60)


if __name__ == "__main__":
    main()

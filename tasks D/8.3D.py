import pygame
import sys

# Global constants
WIN_WIDTH = 640
WIN_HEIGHT = 400


class DemoWindow:

    # Set up variables and attributes
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))

        pygame.display.set_caption("Hover Button Test")

        self.clock = pygame.time.Clock()

        self.background = (255, 255, 255)  # WHITE
        self.button_font = pygame.font.SysFont(None, 20)
        self.info_font = pygame.font.SysFont(None, 16)

        self.locs = [60, 60]

    # 1. Handle events
    def handle_events(self):
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Press Escape to exit
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:

                    mouse_x, mouse_y = event.pos

                    if self.mouse_over_button(mouse_x, mouse_y):
                        self.background = (255, 255, 0)
                    else:
                        self.background = (255, 255, 255)

    # 2. Update game state
    def update(self):
        pass

    # 3. Draw/Render
    def draw(self):

        # Draw background color
        self.screen.fill(self.background)

        # Get current mouse coordinates
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Draw the button
        pygame.draw.rect(
            self.screen,
            (0, 255, 0),
            (50, 50, 100, 50)
        )

        # Draw a black border when hovering
        if self.mouse_over_button(mouse_x, mouse_y):
            pygame.draw.rect(
                self.screen,
                (0, 0, 0),
                (50, 50, 100, 50),
                2
            )

        # Draw the button text
        text_surface = self.button_font.render(
            "Click me", True, (0, 0, 0)
        )

        self.screen.blit(text_surface, (60, 60))

        # Draw the mouse_x position
        info_x = self.info_font.render(
            f"mouse_x: {mouse_x}", True, (0, 0, 0)
        )

        self.screen.blit(info_x, (0, 350))

        # Draw the mouse_y position
        info_y = self.info_font.render(
            f"mouse_y: {mouse_y}", True, (0, 0, 0)
        )

        self.screen.blit(info_y, (100, 350))

        # 4. Update the display
        pygame.display.flip()

    # Check whether the mouse is inside the button
    def mouse_over_button(self, mouse_x, mouse_y):
        if (
            mouse_x >= 50 and mouse_x < 150
            and mouse_y >= 50 and mouse_y < 100
        ):
            return True
        else:
            return False

    # Pygame Game Loop
    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()

            # 5. Control frame rate
            self.clock.tick(60)


if __name__ == "__main__":
    DemoWindow().run()

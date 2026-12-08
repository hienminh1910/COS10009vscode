import pygame
import sys

DEBUG = len(sys.argv) > 1

if DEBUG:
    print("Debug mode ON")


class Cell:
    def __init__(self):
        # Set pointers to None
        self.north = None
        self.south = None
        self.east = None
        self.west = None

        # Record whether this cell is vacant
        # Default is not vacant i.e. is a wall
        self.vacant = False

        # This stops cycles
        self.visited = False
        self.on_path = False

    def copy_from(self, other: "Cell"):
        """Copy attributes from another Cell instance."""
        self.north = other.north
        self.south = other.south
        self.east = other.east
        self.west = other.west
        self.vacant = other.vacant
        self.visited = other.visited
        self.on_path = other.on_path


# Initialize Pygame
pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 600, 600

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

pygame.display.set_caption("Maze Creation")
clock = pygame.time.Clock()

# Setup Colours
GREEN = (0, 255, 0)
YELLOW = (255, 255, 100)
RED = (255, 0, 0)

# Maze Parameters
MAP_WIDTH = SCREEN_WIDTH
MAP_HEIGHT = SCREEN_HEIGHT
CELL_DIM = 60

x_cell_count = MAP_WIDTH // CELL_DIM
y_cell_count = MAP_HEIGHT // CELL_DIM

# Create Maze Grid and populate Cells
maze: list[list[Cell]] = []

for i in range(x_cell_count):
    maze.append([])

    for j in range(y_cell_count):
        maze[i].append(Cell())


# Task: Neighbour Links
x = 0

while x < x_cell_count:
    y = 0

    while y < y_cell_count:
        cell = maze[x][y]

        # Connect north neighbour
        if y > 0:
            cell.north = maze[x][y - 1]

        # Connect south neighbour
        if y < y_cell_count - 1:
            cell.south = maze[x][y + 1]

        # Connect east neighbour
        if x < x_cell_count - 1:
            cell.east = maze[x + 1][y]

        # Connect west neighbour
        if x > 0:
            cell.west = maze[x - 1][y]

        y += 1

    x += 1


# Task: Print Maze
def print_maze(maze):
    x = 0

    while x < x_cell_count:
        y = 0

        while y < y_cell_count:
            cell = maze[x][y]

            north = int(cell.north is not None)
            south = int(cell.south is not None)
            east = int(cell.east is not None)
            west = int(cell.west is not None)

            print(
                f"Cell x: {x}, y: {y} "
                f"north: {north} south: {south} "
                f"east: {east} west: {west}"
            )

            y += 1

        print("----- End of Column -----")

        x += 1


# Print all cells and their neighbour links
print_maze(maze)


# Recursive search
# To be completed later for the Maze Search task
def search(cell_x, cell_y):

    dead_end = False
    path_found = False

    # Base case: reached the east wall
    if cell_x == (MAP_WIDTH // CELL_DIM) - 1:
        if DEBUG:
            print("End of one path x:", cell_x, "y:", cell_y)

        return [[cell_x, cell_y]]

    else:
        north_path = None
        west_path = None
        east_path = None
        south_path = None

        if DEBUG:
            print("Searching. In cell x:", cell_x, "y:", cell_y)

        # INSERT MISSING CODE HERE!!
        # To be completed in the Maze Search task

        path = None

        if north_path is not None:
            path = north_path
        elif south_path is not None:
            path = south_path
        elif east_path is not None:
            path = east_path
        elif west_path is not None:
            path = west_path

        if path is not None:
            if DEBUG:
                print("Added x:", cell_x, "y:", cell_y)

            return [[cell_x, cell_y]] + path

        else:
            if DEBUG:
                print("Dead end x:", cell_x, "y:", cell_y)

            return None


def walk(path):
    """Mark the cells on the given path."""

    if path is None:
        return

    for position in path:
        cell_x, cell_y = position
        cell = maze[cell_x][cell_y]
        cell.on_path = True


# Pygame main loop
while True:

    # Process player inputs
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        # Press Escape to exit full-screen mode
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                raise SystemExit

        # Check for mouse click event
        elif event.type == pygame.MOUSEBUTTONDOWN:

            # Left click toggles cell vacancy
            if event.button == 1:

                mouse_pos = event.pos

                col = mouse_pos[0] // CELL_DIM
                row = mouse_pos[1] // CELL_DIM

                if (
                    0 <= col < x_cell_count
                    and 0 <= row < y_cell_count
                ):
                    cell = maze[col][row]
                    cell.vacant = not cell.vacant

            # Right-click search will be enabled
            # in the later Maze Search task

    # Draw the cells onto the screen
    screen.fill((0, 0, 0))

    for col in range(x_cell_count):
        for row in range(y_cell_count):

            cell = maze[col][row]

            color = YELLOW if cell.vacant else GREEN

            if cell.on_path:
                color = RED

            pygame.draw.rect(
                screen,
                color,
                (
                    col * CELL_DIM,
                    row * CELL_DIM,
                    CELL_DIM - 1,
                    CELL_DIM - 1
                )
            )

    pygame.display.flip()
    clock.tick(60)

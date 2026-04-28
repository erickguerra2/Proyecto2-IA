import pygame
import time

# Colors
BLACK  = (0, 0, 0)
WHITE  = (255, 255, 255)
GRAY   = (180, 180, 180)
BLUE   = (30, 144, 255)
GREEN  = (0, 200, 80)
RED    = (220, 50, 50)
YELLOW = (255, 220, 0)
ORANGE = (255, 140, 0)
PURPLE = (160, 32, 240)


def _cell_rect(r, c, cell_size):
    return pygame.Rect(c * cell_size, r * cell_size, cell_size, cell_size)


class MazeVisualizer:
    def __init__(self, maze, cell_size=12, title="Maze"):
        self.maze = maze
        self.cell_size = cell_size
        pygame.init()
        w = maze.cols * cell_size
        h = maze.rows * cell_size
        self.screen = pygame.display.set_mode((w, h))
        pygame.display.set_caption(title)
        self.font = pygame.font.SysFont("monospace", 14)
        self.clock = pygame.time.Clock()

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

    def _draw_cell(self, r, c, color):
        cs = self.cell_size
        rect = pygame.Rect(c * cs + 1, r * cs + 1, cs - 1, cs - 1)
        pygame.draw.rect(self.screen, color, rect)

    def _draw_maze(self):
        cs = self.cell_size
        self.screen.fill(BLACK)
        for r in range(self.maze.rows):
            for c in range(self.maze.cols):
                # Cell background
                pygame.draw.rect(
                    self.screen, WHITE,
                    pygame.Rect(c * cs + 1, r * cs + 1, cs - 1, cs - 1)
                )
                # Draw open passages (erase walls)
                passages = self.maze.passages[r][c]
                if 'S' in passages and r + 1 < self.maze.rows:
                    pygame.draw.rect(
                        self.screen, WHITE,
                        pygame.Rect(c * cs + 1, (r + 1) * cs, cs - 1, 1)
                    )
                if 'E' in passages and c + 1 < self.maze.cols:
                    pygame.draw.rect(
                        self.screen, WHITE,
                        pygame.Rect((c + 1) * cs, r * cs + 1, 1, cs - 1)
                    )

    def _open_wall(self, r1, c1, r2, c2, color=WHITE):
        """Visually erase the wall between two adjacent cells."""
        cs = self.cell_size
        # Cell interiors
        pygame.draw.rect(self.screen, color,
            pygame.Rect(c1 * cs + 1, r1 * cs + 1, cs - 1, cs - 1))
        pygame.draw.rect(self.screen, color,
            pygame.Rect(c2 * cs + 1, r2 * cs + 1, cs - 1, cs - 1))
        # The shared wall pixel
        if r2 == r1 + 1:   # r2 is south
            pygame.draw.rect(self.screen, color,
                pygame.Rect(c1 * cs + 1, (r1 + 1) * cs, cs - 1, 1))
        elif r2 == r1 - 1: # r2 is north
            pygame.draw.rect(self.screen, color,
                pygame.Rect(c2 * cs + 1, (r2 + 1) * cs, cs - 1, 1))
        elif c2 == c1 + 1: # r2 is east
            pygame.draw.rect(self.screen, color,
                pygame.Rect((c1 + 1) * cs, r1 * cs + 1, 1, cs - 1))
        else:               # r2 is west
            pygame.draw.rect(self.screen, color,
                pygame.Rect((c2 + 1) * cs, r2 * cs + 1, 1, cs - 1))

    def animate_generation(self, steps, delay=0.002, title="Generating maze"):
        """
        Animate maze construction incrementally:
        - Starts fully black (all walls closed).
        - Each step carves a passage, highlighting current edge in orange
          then leaving it white.
        """
        pygame.display.set_caption(title)
        cs = self.cell_size

        # Initial state: black background + dark-gray cell interiors (all walls)
        self.screen.fill(BLACK)
        DARK = (35, 35, 35)
        for r in range(self.maze.rows):
            for c in range(self.maze.cols):
                pygame.draw.rect(self.screen, DARK,
                    pygame.Rect(c * cs + 1, r * cs + 1, cs - 1, cs - 1))
        pygame.display.flip()

        prev = None  # last carved edge (to un-highlight)

        for r1, c1, r2, c2 in steps:
            self._handle_events()

            # Restore previous highlight to white
            if prev:
                self._open_wall(*prev, color=WHITE)

            # Highlight current edge in orange
            self._open_wall(r1, c1, r2, c2, color=ORANGE)
            # Also mark current cell brighter
            self._draw_cell(r1, c1, YELLOW)

            prev = (r1, c1, r2, c2)
            pygame.display.flip()
            time.sleep(delay)

        # Finalize: restore last highlight
        if prev:
            self._open_wall(*prev, color=WHITE)

        # Mark entry (top-left) and exit (bottom-right)
        self._draw_cell(0, 0, GREEN)
        self._draw_cell(self.maze.rows - 1, self.maze.cols - 1, RED)
        pygame.display.flip()
        self._wait_for_key("Generation done — press any key")

    def animate_search(self, explored, path, start, goal, delay=0.005, title="Searching"):
        """Animate search exploration and then final path."""
        pygame.display.set_caption(title)
        self._draw_maze()
        self._draw_cell(*start, GREEN)
        self._draw_cell(*goal, RED)
        pygame.display.flip()

        for node in explored:
            self._handle_events()
            if node != start and node != goal:
                self._draw_cell(*node, BLUE)
            pygame.display.flip()
            time.sleep(delay)

        if path:
            for node in path:
                self._handle_events()
                if node != start and node != goal:
                    self._draw_cell(*node, YELLOW)
                pygame.display.flip()
                time.sleep(delay * 2)

        stats = f"Path: {len(path) if path else 'N/A'}  Explored: {len(explored)}"
        pygame.display.set_caption(f"{title} | {stats}")
        self._wait_for_key(f"{stats} — press any key")

    def _draw_maze_at(self, offset_x, offset_y, cs=None):
        """Draw the full maze at a pixel offset (for grid layouts)."""
        if cs is None:
            cs = self.cell_size
        for r in range(self.maze.rows):
            for c in range(self.maze.cols):
                pygame.draw.rect(self.screen, WHITE,
                    pygame.Rect(offset_x + c * cs + 1, offset_y + r * cs + 1, cs - 1, cs - 1))
                passages = self.maze.passages[r][c]
                if 'S' in passages and r + 1 < self.maze.rows:
                    pygame.draw.rect(self.screen, WHITE,
                        pygame.Rect(offset_x + c * cs + 1, offset_y + (r + 1) * cs, cs - 1, 1))
                if 'E' in passages and c + 1 < self.maze.cols:
                    pygame.draw.rect(self.screen, WHITE,
                        pygame.Rect(offset_x + (c + 1) * cs, offset_y + r * cs + 1, 1, cs - 1))

    def show_comparison(self, results, start, goal):
        """
        Show 4 mazes in a 2x2 grid (BFS, DFS, UCS, A*).
        results: list of (label, explored, path)
        """
        LABEL_H = 18
        GAP = 4
        TITLE_BAR = 40   # reserve pixels for OS window chrome

        # Auto-fit cell_size: use 82% of screen to leave room for taskbar/chrome
        info = pygame.display.Info()
        usable_w = int(info.current_w * 0.82)
        usable_h = int(info.current_h * 0.82)
        max_w = (usable_w - GAP * 3) // 2
        max_h = (usable_h - GAP * 3 - TITLE_BAR - LABEL_H * 2) // 2
        cs = min(max_w // self.maze.cols, max_h // self.maze.rows)
        cs = max(cs, 4)  # never smaller than 4px

        mw = self.maze.cols * cs
        mh = self.maze.rows * cs

        # 2 columns, 2 rows
        win_w = mw * 2 + GAP * 3
        win_h = (mh + LABEL_H) * 2 + GAP * 3
        self.screen = pygame.display.set_mode((win_w, win_h))
        pygame.display.set_caption("Algorithm Comparison")
        self.screen.fill((20, 20, 20))

        positions = [
            (GAP,           GAP),
            (GAP * 2 + mw,  GAP),
            (GAP,           GAP * 2 + mh + LABEL_H),
            (GAP * 2 + mw,  GAP * 2 + mh + LABEL_H),
        ]

        sr, sc = start
        gr, gc = goal

        for i, (label, explored, path) in enumerate(results):
            ox, oy = positions[i]

            # Maze background
            self._draw_maze_at(ox, oy, cs=cs)

            # Explored cells
            for r, c in explored:
                if (r, c) != start and (r, c) != goal:
                    pygame.draw.rect(self.screen, BLUE,
                        pygame.Rect(ox + c * cs + 1, oy + r * cs + 1, cs - 1, cs - 1))

            # Path
            if path:
                for r, c in path:
                    if (r, c) != start and (r, c) != goal:
                        pygame.draw.rect(self.screen, YELLOW,
                            pygame.Rect(ox + c * cs + 1, oy + r * cs + 1, cs - 1, cs - 1))

            # Start (green) / goal (red)
            pygame.draw.rect(self.screen, GREEN,
                pygame.Rect(ox + sc * cs + 1, oy + sr * cs + 1, cs - 1, cs - 1))
            pygame.draw.rect(self.screen, RED,
                pygame.Rect(ox + gc * cs + 1, oy + gr * cs + 1, cs - 1, cs - 1))

            # Label below the maze
            path_len = len(path) if path else 0
            text = f"{label}  path:{path_len}  exp:{len(explored)}"
            surf = self.font.render(text, True, WHITE)
            self.screen.blit(surf, (ox + 2, oy + mh + 3))

        pygame.display.flip()
        self._wait_for_key("Press any key to continue")

    def _wait_for_key(self, caption="Press any key"):
        pygame.display.set_caption(caption)
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                if event.type == pygame.KEYDOWN:
                    return
            self.clock.tick(30)

    def close(self):
        pygame.quit()

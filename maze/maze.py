import numpy as np

class Maze:
    """
    Grid maze represented as a 2D array of cells.
    Each cell stores which walls are open: N, S, E, W.
    walls[row][col] is a set of directions that are OPEN (passages).
    """
    N, S, E, W = 'N', 'S', 'E', 'W'
    OPPOSITE = {'N': 'S', 'S': 'N', 'E': 'W', 'W': 'E'}
    DR = {'N': -1, 'S': 1, 'E': 0, 'W': 0}
    DC = {'N': 0, 'S': 0, 'E': 1, 'W': -1}

    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        # Each cell has a set of open directions
        self.passages = [[set() for _ in range(cols)] for _ in range(rows)]

    def in_bounds(self, r, c):
        return 0 <= r < self.rows and 0 <= c < self.cols

    def open_passage(self, r1, c1, direction):
        """Open a wall between (r1,c1) and its neighbor in `direction`."""
        r2 = r1 + self.DR[direction]
        c2 = c1 + self.DC[direction]
        if self.in_bounds(r2, c2):
            self.passages[r1][c1].add(direction)
            self.passages[r2][c2].add(self.OPPOSITE[direction])

    def neighbors(self, r, c):
        """Return list of (nr, nc, direction) for all valid neighbors."""
        result = []
        for d in [self.N, self.S, self.E, self.W]:
            nr = r + self.DR[d]
            nc = c + self.DC[d]
            if self.in_bounds(nr, nc):
                result.append((nr, nc, d))
        return result

    def connected_neighbors(self, r, c):
        """Return neighbors reachable through open passages."""
        result = []
        for d in self.passages[r][c]:
            nr = r + self.DR[d]
            nc = c + self.DC[d]
            result.append((nr, nc))
        return result

    def to_pixel_grid(self, cell_size=10):
        """Convert maze to a boolean pixel grid (True=wall, False=passage)."""
        h = self.rows * cell_size + 1
        w = self.cols * cell_size + 1
        grid = np.ones((h, w), dtype=bool)

        for r in range(self.rows):
            for c in range(self.cols):
                # Cell interior
                y0 = r * cell_size + 1
                x0 = c * cell_size + 1
                grid[y0:y0+cell_size-1, x0:x0+cell_size-1] = False

                # Open south wall
                if self.S in self.passages[r][c]:
                    grid[y0+cell_size-1, x0:x0+cell_size-1] = False
                # Open east wall
                if self.E in self.passages[r][c]:
                    grid[y0:y0+cell_size-1, x0+cell_size-1] = False
        return grid

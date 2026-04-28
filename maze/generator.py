import random
from maze.maze import Maze


# ── Union-Find for Kruskal ──────────────────────────────────────────────────
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


# ── Kruskal ─────────────────────────────────────────────────────────────────
def kruskal(rows, cols, seed=None):
    """
    Generate a perfect maze using Kruskal's algorithm.
    Returns (maze, steps) where steps is a list of (r1,c1,r2,c2) edges added.
    """
    rng = random.Random(seed)
    maze = Maze(rows, cols)
    uf = UnionFind(rows * cols)

    # Build list of all interior edges
    edges = []
    for r in range(rows):
        for c in range(cols):
            if c + 1 < cols:
                edges.append((r, c, r, c + 1, Maze.E))
            if r + 1 < rows:
                edges.append((r, c, r + 1, c, Maze.S))

    rng.shuffle(edges)
    steps = []

    for r1, c1, r2, c2, direction in edges:
        id1 = r1 * cols + c1
        id2 = r2 * cols + c2
        if uf.union(id1, id2):
            maze.open_passage(r1, c1, direction)
            steps.append((r1, c1, r2, c2))

    return maze, steps


# ── Prim ────────────────────────────────────────────────────────────────────
def prim(rows, cols, seed=None):
    """
    Generate a perfect maze using Prim's algorithm (randomized).
    Returns (maze, steps) where steps is a list of (r1,c1,r2,c2) edges added.
    """
    rng = random.Random(seed)
    maze = Maze(rows, cols)

    start_r = rng.randint(0, rows - 1)
    start_c = rng.randint(0, cols - 1)
    visited = set()
    visited.add((start_r, start_c))

    # frontier: list of (r_from, c_from, r_to, c_to, direction)
    frontier = []
    for nr, nc, d in maze.neighbors(start_r, start_c):
        frontier.append((start_r, start_c, nr, nc, d))

    steps = []

    while frontier:
        idx = rng.randint(0, len(frontier) - 1)
        r1, c1, r2, c2, d = frontier.pop(idx)

        if (r2, c2) in visited:
            continue

        maze.open_passage(r1, c1, d)
        steps.append((r1, c1, r2, c2))
        visited.add((r2, c2))

        for nr, nc, nd in maze.neighbors(r2, c2):
            if (nr, nc) not in visited:
                frontier.append((r2, c2, nr, nc, nd))

    return maze, steps

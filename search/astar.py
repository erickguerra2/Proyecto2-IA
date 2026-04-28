import heapq

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(maze, start, goal):
    """A* with Manhattan heuristic. Returns (path, explored)."""
    heap = [(heuristic(start, goal), 0, start)]
    came_from = {start: None}
    g_score = {start: 0}
    explored = []

    while heap:
        _, g, current = heapq.heappop(heap)
        explored.append(current)

        if current == goal:
            return _reconstruct(came_from, goal), explored

        if g > g_score.get(current, float('inf')):
            continue

        for nr, nc in maze.connected_neighbors(*current):
            neighbor = (nr, nc)
            new_g = g + 1
            if new_g < g_score.get(neighbor, float('inf')):
                g_score[neighbor] = new_g
                came_from[neighbor] = current
                f = new_g + heuristic(neighbor, goal)
                heapq.heappush(heap, (f, new_g, neighbor))

    return None, explored


def _reconstruct(came_from, goal):
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = came_from[node]
    path.reverse()
    return path

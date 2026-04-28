from collections import deque

def bfs(maze, start, goal):
    """BFS. Returns (path, explored) where path is list of (r,c) or None."""
    queue = deque([start])
    came_from = {start: None}
    explored = []

    while queue:
        current = queue.popleft()
        explored.append(current)

        if current == goal:
            return _reconstruct(came_from, goal), explored

        for nr, nc in maze.connected_neighbors(*current):
            neighbor = (nr, nc)
            if neighbor not in came_from:
                came_from[neighbor] = current
                queue.append(neighbor)

    return None, explored


def _reconstruct(came_from, goal):
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = came_from[node]
    path.reverse()
    return path

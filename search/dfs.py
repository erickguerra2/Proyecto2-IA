def dfs(maze, start, goal):
    """DFS iterative. Returns (path, explored)."""
    stack = [start]
    came_from = {start: None}
    explored = []

    while stack:
        current = stack.pop()
        explored.append(current)

        if current == goal:
            return _reconstruct(came_from, goal), explored

        for nr, nc in maze.connected_neighbors(*current):
            neighbor = (nr, nc)
            if neighbor not in came_from:
                came_from[neighbor] = current
                stack.append(neighbor)

    return None, explored


def _reconstruct(came_from, goal):
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = came_from[node]
    path.reverse()
    return path

import heapq

def ucs(maze, start, goal):
    """Uniform Cost Search (Dijkstra, unit costs). Returns (path, explored)."""
    heap = [(0, start)]
    came_from = {start: None}
    cost_so_far = {start: 0}
    explored = []

    while heap:
        cost, current = heapq.heappop(heap)
        explored.append(current)

        if current == goal:
            return _reconstruct(came_from, goal), explored

        if cost > cost_so_far.get(current, float('inf')):
            continue

        for nr, nc in maze.connected_neighbors(*current):
            neighbor = (nr, nc)
            new_cost = cost + 1
            if new_cost < cost_so_far.get(neighbor, float('inf')):
                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current
                heapq.heappush(heap, (new_cost, neighbor))

    return None, explored


def _reconstruct(came_from, goal):
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = came_from[node]
    path.reverse()
    return path

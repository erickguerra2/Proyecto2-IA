"""
Problema 2: Resolver laberinto 60x80 con BFS y A*.
Ejecutar: python problem2.py
"""
import sys
sys.path.insert(0, '.')

from maze.generator import kruskal
from search.bfs import bfs
from search.astar import astar
from visualizer.visualizer import MazeVisualizer

ROWS, COLS = 60, 80
CELL_SIZE = 10
START = (0, 0)
GOAL  = (ROWS - 1, COLS - 1)


def run():
    print("=== Problema 2: Solución de laberinto 60x80 ===")
    maze, _ = kruskal(ROWS, COLS, seed=7)

    algorithms = [
        ("BFS",  bfs),
        ("A*",   astar),
    ]

    for name, algo in algorithms:
        print(f"\nEjecutando {name}...")
        path, explored = algo(maze, START, GOAL)
        path_len = len(path) if path else 0
        print(f"  Nodos explorados : {len(explored)}")
        print(f"  Longitud camino  : {path_len}")

        vis = MazeVisualizer(maze, cell_size=CELL_SIZE, title=name)
        vis.animate_search(explored, path, START, GOAL,
                           delay=0.001, title=f"{name} | exp:{len(explored)} path:{path_len}")
        vis.close()

    print("\nProblema 2 completo.")


if __name__ == "__main__":
    run()

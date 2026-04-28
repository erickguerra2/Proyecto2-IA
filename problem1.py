"""
Problema 1: Generación animada de laberintos con Kruskal y Prim.
Ejecutar: python problem1.py
"""
import sys
sys.path.insert(0, '.')

from maze.generator import kruskal, prim
from visualizer.visualizer import MazeVisualizer

ROWS, COLS = 30, 40
CELL_SIZE = 18


def run():
    print("=== Problema 1: Generación de laberintos ===")
    print("Generando con Kruskal...")
    maze_k, steps_k = kruskal(ROWS, COLS, seed=42)
    vis = MazeVisualizer(maze_k, cell_size=CELL_SIZE, title="Kruskal")
    vis.animate_generation(steps_k, delay=0.003, title="Kruskal — generando laberinto")
    vis.close()

    print("Generando con Prim...")
    maze_p, steps_p = prim(ROWS, COLS, seed=42)
    vis2 = MazeVisualizer(maze_p, cell_size=CELL_SIZE, title="Prim")
    vis2.animate_generation(steps_p, delay=0.003, title="Prim — generando laberinto")
    vis2.close()

    print("Problema 1 completo.")


if __name__ == "__main__":
    run()

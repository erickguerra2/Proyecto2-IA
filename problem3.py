"""
Problema 3: Comparación de BFS, DFS, UCS, A* en 25 laberintos 45x55.
Ejecutar: python problem3.py
"""
import sys, time, random
sys.path.insert(0, '.')

from maze.generator import kruskal, prim
from search.bfs   import bfs
from search.dfs   import dfs
from search.ucs   import ucs
from search.astar import astar
from visualizer.visualizer import MazeVisualizer

ROWS, COLS = 45, 55
CELL_SIZE  = 8
K          = 25
MIN_MANHATTAN = 10

ALGORITHMS = [
    ("BFS",      bfs),
    ("DFS",      dfs),
    ("Dijkstra", ucs),
    ("A*",       astar),
]


def random_pair(rows, cols, rng):
    while True:
        sr, sc = rng.randint(0, rows-1), rng.randint(0, cols-1)
        gr, gc = rng.randint(0, rows-1), rng.randint(0, cols-1)
        if abs(sr-gr) + abs(sc-gc) >= MIN_MANHATTAN:
            return (sr, sc), (gr, gc)


def run():
    print("=== Problema 3: Comparación de algoritmos — 25 laberintos ===\n")
    rng = random.Random(2026)

    # Totals for final ranking
    total_explored = {name: 0 for name, _ in ALGORITHMS}
    total_path_len = {name: 0 for name, _ in ALGORITHMS}
    total_time     = {name: 0.0 for name, _ in ALGORITHMS}
    rank_sum       = {name: 0 for name, _ in ALGORITHMS}

    header = f"{'#':>3} | {'Algo':<10} | {'Explored':>9} | {'Path':>6} | {'Time(ms)':>9} | {'Rank':>4}"
    sep    = "-" * len(header)

    for k in range(K):
        gen = kruskal if k % 2 == 0 else prim
        maze, _ = gen(ROWS, COLS, seed=k * 13)
        start, goal = random_pair(ROWS, COLS, rng)

        print(f"\nLaberinto {k+1:>2}/{K}  start={start} goal={goal}  generator={'Kruskal' if k%2==0 else 'Prim'}")
        print(sep)
        print(header)
        print(sep)

        sim_results = []
        for name, algo in ALGORITHMS:
            t0 = time.perf_counter()
            path, explored = algo(maze, start, goal)
            elapsed_ms = (time.perf_counter() - t0) * 1000
            path_len = len(path) if path else 0

            total_explored[name] += len(explored)
            total_path_len[name] += path_len
            total_time[name]     += elapsed_ms
            sim_results.append((name, explored, path, path_len, elapsed_ms))

        # Rank by explored nodes (ascending)
        ranked = sorted(sim_results, key=lambda x: x[1].__len__())
        for rank, (name, explored, path, path_len, elapsed_ms) in enumerate(ranked, 1):
            rank_sum[name] += rank
            print(f"{'':>3} | {name:<10} | {len(explored):>9} | {path_len:>6} | {elapsed_ms:>9.2f} | {rank:>4}")

        # Show visual comparison (show=True first 3 only to avoid too many windows)
        if k < 3:
            vis = MazeVisualizer(maze, cell_size=CELL_SIZE)
            vis.show_comparison(
                [(name, explored, path) for name, explored, path, _, _ in sim_results],
                start, goal
            )
            vis.close()

    # ── Summary table ────────────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print("TABLA RESUMEN — desempeño promedio en 25 laberintos")
    print(f"{'='*60}")
    print(f"{'Algo':<10} | {'Avg Explored':>12} | {'Avg Path':>9} | {'Avg Time(ms)':>12} | {'Avg Rank':>9}")
    print("-" * 60)
    for name, _ in ALGORITHMS:
        avg_exp  = total_explored[name] / K
        avg_path = total_path_len[name] / K
        avg_time = total_time[name] / K
        avg_rank = rank_sum[name] / K
        print(f"{name:<10} | {avg_exp:>12.1f} | {avg_path:>9.1f} | {avg_time:>12.3f} | {avg_rank:>9.2f}")
    print(f"{'='*60}")
    print("\nProblema 3 completo.")


if __name__ == "__main__":
    run()

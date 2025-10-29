from graphics import Window
from maze import Maze
import sys
import time
        

def main():
    num_rows = 12
    num_cols = 16
    margin = 50
    screen_x = 800
    screen_y = 600
    cell_size_x = (screen_x - 2 * margin) / num_cols
    cell_size_y = (screen_y - 2 * margin) / num_rows
    win = Window(screen_x, screen_y)

    sys.setrecursionlimit(10000)
    maze = Maze(margin, margin, num_rows, num_cols, cell_size_x, cell_size_y, win, 0)

    start_time = time.perf_counter()
    print("maze created")
    is_solvable = maze.solve_bfs()
    if not is_solvable:
        print("maze can not be solved!")
    else:
        print("maze solved!")
    
    solve_time = time.perf_counter() - start_time
    print(f"solve time: {solve_time} seconds")

    win.wait_for_close()


if __name__ == "__main__":
    main()

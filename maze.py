import random
import time
from collections import deque
import heapq
from graphics import Window
from cell import Cell


class Maze:
    def __init__(
            self,
            x1: int,
            y1: int,
            num_rows: int,
            num_cols: int,
            cell_size_x: int,
            cell_size_y: int,
            win: Window|None = None,
            seed: int|None = None,
        ):
        self.__cells: list[list[Cell]] = []
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win

        if seed is not None:
            random.seed(seed)

        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()

    def __create_cells(self):
        for col in range(self.__num_cols):
            col_cells: list[Cell] = []
            for row in range(self.__num_rows):
                col_cells.append(Cell(self.__win))
            self.__cells.append(col_cells)

        self.__draw_maze()

    def __draw_maze(self):
        for col in range(self.__num_cols):
            for row in range(self.__num_rows):
                self.__draw_cell(col, row)

    def __draw_cell(self, col: int, row: int):
        x1 = self.__x1 + col * self.__cell_size_x
        y1 = self.__y1 + row * self.__cell_size_y
        x2 = x1 + self.__cell_size_x
        y2 = y1 + self.__cell_size_y

        self.__cells[col][row].draw(x1, y1, x2, y2)
        self.__animate()

    def __animate(self):
        if not self.__win:
            return

        self.__win.redraw()

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        self.__cells[self.__num_cols - 1][self.__num_rows - 1].has_bottom_wall = False
        self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)

    def __break_walls_r(self, col: int, row: int):
        self.__cells[col][row].visited = True
        while True:
            next_index_list = []

            # determine which cell(s) to visit next
            # left
            if col > 0 and not self.__cells[col - 1][row].visited:
                next_index_list.append((col - 1, row))
            # right
            if col < self.__num_cols - 1 and not self.__cells[col + 1][row].visited:
                next_index_list.append((col + 1, row))
            # up
            if row > 0 and not self.__cells[col][row - 1].visited:
                next_index_list.append((col, row - 1))
            # down
            if row < self.__num_rows - 1 and not self.__cells[col][row + 1].visited:
                next_index_list.append((col, row + 1))

            # if there is nowhere to go from here
            # just break out
            if len(next_index_list) == 0:
                self.__draw_cell(col, row)
                return

            # randomly choose the next direction to go
            direction_index = random.randrange(len(next_index_list))    
            next_index = next_index_list[direction_index]

            # knock out walls between this cell and the next cell(s)
            # right
            if next_index[0] == col + 1:
                self.__cells[col][row].has_right_wall = False
                self.__cells[col + 1][row].has_left_wall = False
            # left
            if next_index[0] == col - 1:
                self.__cells[col][row].has_left_wall = False
                self.__cells[col - 1][row].has_right_wall = False
            # down
            if next_index[1] == row + 1:
                self.__cells[col][row].has_bottom_wall = False
                self.__cells[col][row + 1].has_top_wall = False
            # up
            if next_index[1] == row - 1:
                self.__cells[col][row].has_top_wall = False
                self.__cells[col][row - 1].has_bottom_wall = False

            # recursively visit the next cell
            self.__break_walls_r(next_index[0], next_index[1])

    def __reset_cells_visited(self):
        for col in self.__cells:
            for cell in col:
                cell.visited = False

    # returns True if this is the end cell, OR if it leads to the end cell.
    # returns False if this is a loser cell.
    def _solve_r(self, i, j):
        self.__animate()

        # visit the current cell
        self.__cells[i][j].visited = True

        # if we are at the end cell, we are done!
        if i == self.__num_cols - 1 and j == self.__num_rows - 1:
            return True

        # move left if there is no wall and it hasn't been visited
        if (
            i > 0
            and not self.__cells[i][j].has_left_wall
            and not self.__cells[i - 1][j].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i - 1][j])
            if self._solve_r(i - 1, j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i - 1][j], True)

        # move right if there is no wall and it hasn't been visited
        if (
            i < self.__num_cols - 1
            and not self.__cells[i][j].has_right_wall
            and not self.__cells[i + 1][j].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i + 1][j])
            if self._solve_r(i + 1, j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i + 1][j], True)

        # move up if there is no wall and it hasn't been visited
        if (
            j > 0
            and not self.__cells[i][j].has_top_wall
            and not self.__cells[i][j - 1].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i][j - 1])
            if self._solve_r(i, j - 1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j - 1], True)

        # move down if there is no wall and it hasn't been visited
        if (
            j < self.__num_rows - 1
            and not self.__cells[i][j].has_bottom_wall
            and not self.__cells[i][j + 1].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i][j + 1])
            if self._solve_r(i, j + 1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j + 1], True)

        # we went the wrong way let the previous cell know by returning False
        return False

    # create the moves for the solution using a depth first search
    def solve(self):
        return self._solve_r(0, 0)

    # create the moves for the solution using a breadth first search
    def solve_bfs(self):
        # reset all cells to unvisited
        self.__reset_cells_visited()
        
        # queue stores tuples of (col, row, path)
        # path is a list of (col, row) tuples leading to this cell
        queue = deque([(0, 0, [(0, 0)])])
        self.__cells[0][0].visited = True
        
        while queue:
            i, j, path = queue.popleft()
            
            # if we reached the end cell, draw the solution path and return True
            if i == self.__num_cols - 1 and j == self.__num_rows - 1:
                self.__draw_solution_path(path)
                return True
            
            # explore all four directions: left, right, up, down
            directions = []
            
            # left
            if (
                i > 0
                and not self.__cells[i][j].has_left_wall
                and not self.__cells[i - 1][j].visited
            ):
                directions.append((i - 1, j))
            
            # right
            if (
                i < self.__num_cols - 1
                and not self.__cells[i][j].has_right_wall
                and not self.__cells[i + 1][j].visited
            ):
                directions.append((i + 1, j))
            
            # up
            if (
                j > 0
                and not self.__cells[i][j].has_top_wall
                and not self.__cells[i][j - 1].visited
            ):
                directions.append((i, j - 1))
            
            # down
            if (
                j < self.__num_rows - 1
                and not self.__cells[i][j].has_bottom_wall
                and not self.__cells[i][j + 1].visited
            ):
                directions.append((i, j + 1))
            
            # add all valid neighbors to the queue
            for next_i, next_j in directions:
                self.__cells[next_i][next_j].visited = True
                new_path = path + [(next_i, next_j)]
                queue.append((next_i, next_j, new_path))
        
        # no solution found
        return False
    
    def __draw_solution_path(self, path):
        # draw the solution path from start to end
        for idx in range(len(path) - 1):
            i, j = path[idx]
            next_i, next_j = path[idx + 1]
            self.__cells[i][j].draw_move(self.__cells[next_i][next_j])
            self.__animate()
    
    def __manhattan_distance(self, i, j):
        # heuristic function for A* - Manhattan distance to goal
        goal_i = self.__num_cols - 1
        goal_j = self.__num_rows - 1
        return abs(goal_i - i) + abs(goal_j - j)
    
    # create the moves for the solution using A* algorithm
    def solve_astar(self):
        # reset all cells to unvisited
        self.__reset_cells_visited()
        
        # priority queue stores tuples of (f_score, counter, col, row, g_score, path)
        # f_score = g_score + h_score (total estimated cost)
        # g_score = actual cost from start (number of steps)
        # h_score = heuristic (Manhattan distance to goal)
        # counter is used to break ties in priority queue
        counter = 0
        start_h = self.__manhattan_distance(0, 0)
        heap = [(start_h, counter, 0, 0, 0, [(0, 0)])]
        self.__cells[0][0].visited = True
        
        # track the best g_score for each cell
        g_scores = {(0, 0): 0}
        
        while heap:
            f_score, _, i, j, g_score, path = heapq.heappop(heap)
            
            # if we reached the end cell, draw the solution path and return True
            if i == self.__num_cols - 1 and j == self.__num_rows - 1:
                self.__draw_solution_path(path)
                return True
            
            # explore all four directions: left, right, up, down
            directions = []
            
            # left
            if (
                i > 0
                and not self.__cells[i][j].has_left_wall
            ):
                directions.append((i - 1, j))
            
            # right
            if (
                i < self.__num_cols - 1
                and not self.__cells[i][j].has_right_wall
            ):
                directions.append((i + 1, j))
            
            # up
            if (
                j > 0
                and not self.__cells[i][j].has_top_wall
            ):
                directions.append((i, j - 1))
            
            # down
            if (
                j < self.__num_rows - 1
                and not self.__cells[i][j].has_bottom_wall
            ):
                directions.append((i, j + 1))
            
            # add all valid neighbors to the priority queue
            for next_i, next_j in directions:
                tentative_g_score = g_score + 1
                
                # only process if we found a better path to this cell
                if (next_i, next_j) not in g_scores or tentative_g_score < g_scores[(next_i, next_j)]:
                    g_scores[(next_i, next_j)] = tentative_g_score
                    h_score = self.__manhattan_distance(next_i, next_j)
                    f_score = tentative_g_score + h_score
                    new_path = path + [(next_i, next_j)]
                    counter += 1
                    heapq.heappush(heap, (f_score, counter, next_i, next_j, tentative_g_score, new_path))
                    self.__cells[next_i][next_j].visited = True
        
        # no solution found
        return False

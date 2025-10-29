import unittest
from maze import Maze


class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )

    def test_maze_cell_sizes(self):
        num_cols = 8
        num_rows = 6
        cell_size_x = 20
        cell_size_y = 30
        maze = Maze(0, 0, num_rows, num_cols, cell_size_x, cell_size_y)
        self.assertEqual(
            maze._Maze__cell_size_x,
            cell_size_x,
        )
        self.assertEqual(
            maze._Maze__cell_size_y,
            cell_size_y,
        )

    def test_maze_create_cells_large(self):
        num_cols = 16
        num_rows = 12
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )

    def test_maze_entrance_and_exit(self):
        num_cols = 5
        num_rows = 5
        maze = Maze(0, 0, num_rows, num_cols, 10, 10)
        maze._Maze__break_entrance_and_exit()
        self.assertFalse(maze._Maze__cells[0][0].has_top_wall)
        self.assertFalse(maze._Maze__cells[num_cols - 1][num_rows - 1].has_bottom_wall)

    def test_maze_reset_cells_visited(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        for col in m1._Maze__cells:
            for cell in col:
                self.assertEqual(
                    cell.visited,
                    False,
                )

if __name__ == "__main__":
    unittest.main()
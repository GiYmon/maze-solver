from graphics import Window
from line import Line
from point import Point


class Cell:
    def __init__(self, window: Window|None = None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.visited = False
        self.__win = window
        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1
        

    def midpoint(self) -> Point:
        mid_x = abs(self.__x1 + self.__x2) // 2
        mid_y = abs(self.__y1 + self.__y2) // 2
        return Point(mid_x, mid_y)

    def draw(self, x1: int, y1: int, x2: int, y2: int):
        if not self.__win:
            return
        
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2

        self.__win.draw_line(Line(Point(x1, y1), Point(x1, y2)), fill_color="black" if self.has_left_wall else "white")
        self.__win.draw_line(Line(Point(x2, y1), Point(x2, y2)), fill_color="black" if self.has_right_wall else "white")
        self.__win.draw_line(Line(Point(x1, y1), Point(x2, y1)), fill_color="black" if self.has_top_wall else "white")
        self.__win.draw_line(Line(Point(x1, y2), Point(x2, y2)), fill_color="black" if self.has_bottom_wall else "white")

    def draw_move(self, to_cell: 'Cell', undo: bool = False):
        color = "red" if not undo else "gray"

        start = self.midpoint()
        end = to_cell.midpoint()
        self.__win.draw_line(Line(start, end), fill_color=color)

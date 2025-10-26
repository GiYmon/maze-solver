from graphics import Window
from point import Point
from line import Line
        

def main():
    win = Window(800, 600)
    line = Line(Point(150, 200), Point(600, 500))
    line2 = Line(Point(150, 500), Point(600, 200))
    win.draw_line(line, fill_color="blue")
    win.draw_line(line2, fill_color="red")
    win.wait_for_close()


if __name__ == "__main__":
    main()

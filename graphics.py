from tkinter import Tk, BOTH, Canvas


class Window():
    def __init__(self, width: int, height: int):
        self.__root = Tk()
        self.__root.title("Maze Solver")
        
        self.widget = Canvas(self.__root, width=width, height=height, bg="white")
        self.widget.pack(fill=BOTH, expand=1)

        self.running = False
        self.__root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self):
        self.widget.update_idletasks()
        self.widget.update()

    def wait_for_close(self):
        self.running = True

        while self.running:
            self.redraw()
            
        print("window closed...")

    def close(self):
        self.running = False
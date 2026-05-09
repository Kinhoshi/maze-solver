from tkinter import Tk, BOTH, Canvas

class Window:
    def __init__(self, width, height):
        self.__root = Tk()
        self.__root.title("Maze Solver")
        self.canvas = Canvas(self.__root, width=width, height=height)
        self.canvas.pack()
        self.__running = False
        self.__root.protocol("WM_DELETE_WINDOW", self.close)
        self.__root.bind_all('<KP_Enter>', self.handle_kp_enter)
        
    def handle_kp_enter(self, event):
        event.widget.event_generate('<Return>')

    def draw_line(self, line, fill_color):
        line.draw(self.canvas, fill_color)

    def redraw(self):
        self.__root.update_idletasks()
        self.__root.update()

    def wait_for_close(self):
        self.__running = True
        while self.__running:
            self.redraw()
        print("Window closed")

    def close(self):
        self.__running = False
        try:
            self.__root.destroy()
        except Exception:
            pass
    
    def resize(self, width, height):
        max_width = self.__root.winfo_screenwidth()
        max_height = self.__root.winfo_screenheight()
        if width > max_width or height > max_height:
            raise ValueError(f"Requested size {width}x{height} exceeds screen size {max_width}x{max_height}")
        self.canvas.config(width=width, height=height)
        self.__root.geometry(f"{width}x{height}")

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Line:
    def __init__(self, p1, p2):
        self.__p1 = p1
        self.__p2 = p2

    def draw(self, canvas, fill_color="black"):
        x1 = self.__p1.x
        y1 = self.__p1.y
        x2 = self.__p2.x
        y2 = self.__p2.y
        canvas.create_line(
            x1, y1, x2, y2, fill=fill_color, width=2
        )
        
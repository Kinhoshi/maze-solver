from graphics import Line, Point
import time
import random

class Cell:
    def __init__(self, window=None, col=0, row=0):
        self.visited = False
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__y1 = -1
        self.__x2 = -1
        self.__y2 = -1
        self.__win = window
        self.col = col
        self.row = row
        self.is_start = False
        self.is_end = False

    def get_center(self):
        if self.__x1 == -1 or self.__y1 == -1 or self.__x2 == -1 or self.__y2 == -1:
            raise ValueError("Cell has not been drawn yet")
        center_x = (self.__x1 + self.__x2) / 2
        center_y = (self.__y1 + self.__y2) / 2
        return center_x, center_y

    def draw(self, x1, y1, x2, y2):
        if self.__win is not None:
            left = min(x1, x2)
            right = max(x1, x2)
            top = min(y1, y2)
            bottom =  max(y1, y2)
            self.__x1 = left
            self.__y1 = top
            self.__x2 = right
            self.__y2 = bottom
            if self.has_left_wall:
                self.__win.draw_line(Line(Point(left, top), Point(left, bottom)), "black")
            else: self.__win.draw_line(Line(Point(left, top), Point(left, bottom)), "#d9d9d9")

            if self.has_top_wall:
                self.__win.draw_line(Line(Point(left, top), Point(right, top)), "black")
            else: self.__win.draw_line(Line(Point(left, top), Point(right, top)), "#d9d9d9")

            if self.has_right_wall:
                self.__win.draw_line(Line(Point(right, top), Point(right, bottom)), "black")
            else: self.__win.draw_line(Line(Point(right, top), Point(right, bottom)), "#d9d9d9")

            if self.has_bottom_wall:
                self.__win.draw_line(Line(Point(left, bottom), Point(right, bottom)), "black")
            else: self.__win.draw_line(Line(Point(left, bottom), Point(right, bottom)), "#d9d9d9")

    def draw_move(self, to_cell, undo=False):
        center = self.get_center()
        to_cell_center = to_cell.get_center()

        if not undo:
            fill_color = "red"
        else:
            fill_color = "#d9d9d9"

        if self.__win is not None:
            if self.is_start:
                start_point = Point(center[0], self.__y1)
            else:
                start_point = Point(center[0], center[1])

            if to_cell.is_end:
                end_point = Point(to_cell_center[0], to_cell.__y2)
            else:
                end_point = Point(to_cell_center[0], to_cell_center[1])

            self.__win.draw_line(Line(start_point, end_point), fill_color)

class Maze:
    def __init__(self, x1, y1, num_rows, num_cols, cell_size_x, cell_size_y, win=None, seed=None):
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__cells = []
        self.solved = False

        if self.__win is not None:
            width = int(self.__win.canvas.cget("width"))
            height = int(self.__win.canvas.cget("height"))

            if width < self.__x1 + (self.__num_cols * self.__cell_size_x):
                width = self.__x1 + (self.__num_cols * self.__cell_size_x) + 10
            if height < self.__y1 + (self.__num_rows * self.__cell_size_y):
                height = self.__y1 + (self.__num_rows * self.__cell_size_y) + 10
        
            if width != int(self.__win.canvas.cget("width")) or height != int(self.__win.canvas.cget("height")):
                self.__win.resize(width, height)

        if seed is not None:
            random.seed(seed)


        self.__create_cells()
        self.__start_cell = self.__cells[0][0]
        self.__end_cell = self.__cells[self.__num_cols - 1][self.__num_rows - 1]
        self.__break_entrance_and_exit()
        self.__break_walls(random.randint(0, self.__num_cols - 1), random.randint(0, self.__num_rows - 1))
        self.__reset_cells_visited()
        self.solved =self.__solve(0, 0)

    def __create_cells(self):
        for i in range(self.__num_cols):
            col = []
            self.__cells.append(col)
            for j in range(self.__num_rows):
                cell = Cell(self.__win, col=i, row=j)
                cell.is_start = (i == 0 and j == 0)
                cell.is_end = (i == self.__num_cols - 1 and j == self.__num_rows - 1)
                col.append(cell)
                self.__draw_cells(i, j)

    def __draw_cells(self, col, row):
        if self.__win is not None:
            try:
                self.__win.canvas.update()
                if not self.__win.canvas.winfo_exists():
                    return
            except Exception:
                return
            

        current_x1 = self.__x1 + (col * self.__cell_size_x)
        current_x2 = current_x1 + self.__cell_size_x
        current_y1 = self.__y1 + (row * self.__cell_size_y)
        current_y2 = current_y1 + self.__cell_size_y
        self.__cells[col][row].draw(current_x1, current_y1, current_x2, current_y2)
        if self.__num_cols > 25:
            if self.__num_rows > 25:
                self.__animate(delay=0.01)
            elif self.__num_rows <= 10:
                self.__animate(delay=0.05)
        elif self.__num_cols <= 15:
            if self.__num_rows <= 15:
                self.__animate(delay=0.1)
        else:
            self.__animate()

    def __animate(self, delay=0.05):
        if self.__win is not None:
            self.__win.redraw()
            time.sleep(delay)

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__cells[self.__num_cols - 1][self.__num_rows - 1].has_bottom_wall = False

    def __break_walls(self, start_col, start_row):
        stack = [(start_col, start_row)]
        self.__cells[start_col][start_row].visited = True

        while stack:
            col, row = stack[-1]

            cells_to_visit = []
            if col > 0 and not self.__cells[col - 1][row].visited:
                cells_to_visit.append((col - 1, row))
            if col < self.__num_cols - 1 and not self.__cells[col + 1][row].visited:
                cells_to_visit.append((col + 1, row))
            if row > 0 and not self.__cells[col][row - 1].visited:
                cells_to_visit.append((col, row - 1))
            if row < self.__num_rows - 1 and not self.__cells[col][row + 1].visited:
                cells_to_visit.append((col, row + 1))

            if not cells_to_visit:
                self.__draw_cells(col, row)
                stack.pop()
                continue

            next_col, next_row = random.choice(cells_to_visit)
            if next_col == col - 1:
                self.__cells[col][row].has_left_wall = False
                self.__cells[next_col][next_row].has_right_wall = False
            elif next_col == col + 1:
                self.__cells[col][row].has_right_wall = False
                self.__cells[next_col][next_row].has_left_wall = False
            elif next_row == row - 1:
                self.__cells[col][row].has_top_wall = False
                self.__cells[next_col][next_row].has_bottom_wall = False
            elif next_row == row + 1:
                self.__cells[col][row].has_bottom_wall = False
                self.__cells[next_col][next_row].has_top_wall = False
            
            self.__cells[next_col][next_row].visited = True
            stack.append((next_col, next_row))
    
    def __reset_cells_visited(self):
        for col in self.__cells:
            for cell in col:
                cell.visited = False

    def __solve(self, start_col, start_row):
        stack = [(start_col, start_row)]
        self.__cells[start_col][start_row].visited = True

        while stack:
            col, row = stack[-1]

            if self.__cells[col][row].is_end:
                return True

            self.__animate()

            neighbors = []
            if col > 0 and not self.__cells[col][row].has_left_wall and not self.__cells[col - 1][row].visited:
                neighbors.append((col - 1, row))
            if col < self.__num_cols - 1 and not self.__cells[col][row].has_right_wall and not self.__cells[col + 1][row].visited:
                neighbors.append((col + 1, row))
            if row > 0 and not self.__cells[col][row].has_top_wall and not self.__cells[col][row - 1].visited:
                neighbors.append((col, row - 1))
            if row < self.__num_rows - 1 and not self.__cells[col][row].has_bottom_wall and not self.__cells[col][row + 1].visited:
                neighbors.append((col, row + 1))

            if neighbors:
                next_col, next_row = neighbors[0]
                self.__cells[col][row].draw_move(self.__cells[next_col][next_row])
                self.__cells[next_col][next_row].visited = True
                stack.append((next_col, next_row))
                self.__animate()
            else:
                popped_col, popped_row = stack.pop()
                if stack:
                    prev_col, prev_row = stack[-1]
                    self.__cells[prev_col][prev_row].draw_move(self.__cells[popped_col][popped_row], undo=True)
                    self.__animate(0.1)

        return False
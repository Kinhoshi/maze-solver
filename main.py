from graphics import Window
from maze import Maze
from tkinter import messagebox, simpledialog
import time
import sys

def estimate_time(cols, rows,
                   gen_delay=0.05,   # small if generation is mostly CPU/drawing; tweak if you animate generation
                   solve_forward_delay=0.05,   # matches Maze.__animate() default
                   solve_undo_delay=0.1,       # matches your undo animate(0.1)
                   overhead_per_move=0.0005):
    N = cols * rows
    gen_steps = N                   # approx number of wall removals / cell touches
    forward_moves = N               # worst-case DFS visits ~N forward moves
    undo_moves = N                  # worst-case DFS undoes ~N moves
    total_secs = (gen_steps * gen_delay
                  + forward_moves * solve_forward_delay
                  + undo_moves * solve_undo_delay
                  + (gen_steps + forward_moves + undo_moves) * overhead_per_move)
    return total_secs

def human_time(seconds):
    if seconds < 1.0:
        return f"{seconds*1000:.0f} ms"
    if seconds < 60.0:
        return f"{seconds:.1f} s"
    mins = int(seconds // 60)
    secs = seconds - mins*60
    return f"{mins}m {secs:.0f}s" if mins < 60 else f"{mins//60}h {mins%60}m {secs:.0f}s"

def main():
    timer = time.perf_counter()
    window = Window(800, 600)
    start_x = 10
    start_y = 10
    cell_size_x = simpledialog.askinteger("Input", "Enter cell width:", parent=window._Window__root, minvalue=1)
    cell_size_y = simpledialog.askinteger("Input", "Enter cell height:", parent=window._Window__root, minvalue=1)
    num_cols = simpledialog.askinteger("Input", "Enter number of columns:", parent=window._Window__root, minvalue=1)
    num_rows = simpledialog.askinteger("Input", "Enter number of rows:", parent=window._Window__root, minvalue=1)
    seed = simpledialog.askstring("Input", "Enter seed (optional):", parent=window._Window__root)
    estimate_secs = estimate_time(num_cols, num_rows)
    estimate_str = human_time(estimate_secs)
    ten_minutes = 10 * 60
    msg = (f"Are you sure? Estimated worst-case time to generate + solve: {estimate_str}.\n\n"
       "This is a conservative worst-case estimate (depends on animation delays). Continue?")
    
    if estimate_secs > ten_minutes:
        warning = messagebox.askyesno("Warning", "Large mazes may take a long time to generate and solve. Do you want to continue?", parent=window._Window__root)
        if warning:
            second_warning = messagebox.askyesno("Warning", msg, parent=window._Window__root)
            if not second_warning:
                window.close()
                return
        else:
            window.close()
            return

    maze_info = messagebox.showinfo("Maze Info", f"Generating and solving a {num_cols}x{num_rows} maze with cell size {cell_size_x}x{cell_size_y}. Estimated worst-case time: {estimate_str}.", parent=window._Window__root)
    
    if num_cols is not None and num_rows is not None and cell_size_x is not None and cell_size_y is not None:
        maze = Maze(start_x, start_y, num_rows, num_cols, cell_size_x, cell_size_y, win=window, seed=seed)
    else:
        messagebox.showerror("Error", "Invalid input. Please enter valid integers for all fields.")
        window.close()
        return

    if maze.solved:
        solved_msg =messagebox.showinfo("Maze Solved", f"Maze solved in {human_time(time.perf_counter() - timer)}!")
        if solved_msg:
            window.close()
            sys.exit(0)
    window.wait_for_close()

main()
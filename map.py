CELL_SIZE = 30

MAP_LAYOUT = [
    "11111111111111111111",
    "10000000000000000001",
    "10111101111101111101",
    "10000000000000000001",
    "10111111111111111001",
    "10000000000000000001",
    "11111111111111111111"
]

class GameMap:
    def __init__(self, canvas):
        self.canvas = canvas
        self.grid = [list(row) for row in MAP_LAYOUT]

    def draw(self):
        for y, row in enumerate(self.grid):
            for x, col in enumerate(row):
                x1 = x * CELL_SIZE
                y1 = y * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                if col == "1":
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="blue", outline="")
                elif col == "0":
                    self.canvas.create_oval(
                        x1 + 10, y1 + 10,
                        x2 - 10, y2 - 10,
                        fill="white", outline=""
                    )

    def is_wall(self, x, y):
        return self.grid[y][x] == "1"

    def eat_point(self, x, y):
        if self.grid[y][x] == "0":
            self.grid[y][x] = " "
            return True
        return False

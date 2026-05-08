CELL_SIZE = 30

class Player:
    def __init__(self, canvas, x, y):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.dx = 0
        self.dy = 0

    def set_direction(self, dx, dy):
        self.dx = dx
        self.dy = dy

    def move(self, game_map):
        nx = self.x + self.dx
        ny = self.y + self.dy

        if not game_map.is_wall(nx, ny):
            self.x = nx
            self.y = ny

    def draw(self):
        x1 = self.x * CELL_SIZE
        y1 = self.y * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE

        self.canvas.create_oval(x1, y1, x2, y2, fill="yellow", outline="")

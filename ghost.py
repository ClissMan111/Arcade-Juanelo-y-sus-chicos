import random

CELL_SIZE = 30

class Ghost:
    def __init__(self, canvas, x, y):
        self.canvas = canvas
        self.x = x
        self.y = y

    def move(self, game_map):
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        random.shuffle(directions)

        for dx, dy in directions:
            nx = self.x + dx
            ny = self.y + dy

            if not game_map.is_wall(nx, ny):
                self.x = nx
                self.y = ny
                break

    def draw(self):
        x1 = self.x * CELL_SIZE
        y1 = self.y * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE

        self.canvas.create_rectangle(x1, y1, x2, y2, fill="red", outline="")

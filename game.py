import tkinter as tk
from player import Player
from ghost import Ghost
from map import GameMap

WIDTH = 600
HEIGHT = 600

class Game:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Pac-Man")

        self.canvas = tk.Canvas(self.root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()

        self.map = GameMap(self.canvas)

        self.player = Player(self.canvas, 1, 1)
        self.ghost = Ghost(self.canvas, 10, 3)

        self.score = 0
        self.running = True

        self.root.bind("<KeyPress>", self.key_press)

    def key_press(self, event):
        if event.keysym == "Up":
            self.player.set_direction(0, -1)
        elif event.keysym == "Down":
            self.player.set_direction(0, 1)
        elif event.keysym == "Left":
            self.player.set_direction(-1, 0)
        elif event.keysym == "Right":
            self.player.set_direction(1, 0)

    def update(self):
        if not self.running:
            return

        self.canvas.delete("all")

        # mover jugador
        self.player.move(self.map)

        # comer puntos
        if self.map.eat_point(self.player.x, self.player.y):
            self.score += 1

        # mover fantasma
        self.ghost.move(self.map)

        # colisión
        if self.player.x == self.ghost.x and self.player.y == self.ghost.y:
            self.running = False
            self.game_over()
            return

        # dibujar todo
        self.map.draw()
        self.player.draw()
        self.ghost.draw()

        self.canvas.create_text(80, 10, text=f"Score: {self.score}", fill="white")

        self.root.after(120, self.update)

    def game_over(self):
        self.canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2,
            text="GAME OVER",
            fill="red",
            font=("Arial", 30)
        )

    def run(self):
        self.update()
        self.root.mainloop()

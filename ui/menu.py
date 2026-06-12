import tkinter as tk

from ui.styles import *
from ui.widgets import ArcadeButton

from games.snake import SnakeGame
from games.racing import RacingGame


class ArcadeMenu:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("🎮 Retro Arcade")
        self.root.geometry("900x600")
        self.root.config(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.build_ui()

    def build_ui(self):

        title = tk.Label(
            self.root,
            text="RETRO ARCADE",
            bg=BG_COLOR,
            fg="cyan",
            font=TITLE_FONT
        )

        title.pack(pady=40)

        subtitle = tk.Label(
            self.root,
            text="Selecciona un juego",
            bg=BG_COLOR,
            fg="white",
            font=("Arial", 14)
        )

        subtitle.pack(pady=10)

        btn_snake = ArcadeButton(
            self.root,
            text="🐍 Viborita",
            width=20,
            command=self.open_snake
        )

        btn_snake.pack(pady=15)

        btn_racing = ArcadeButton(
            self.root,
            text="🏎 Juego de Carritos",
            width=20,
            command=self.open_racing
        )

        btn_racing.pack(pady=15)

        exit_btn = ArcadeButton(
            self.root,
            text="❌ Salir",
            width=20,
            command=self.root.destroy
        )

        exit_btn.pack(pady=40)

    def open_snake(self):
        SnakeGame()

    def open_racing(self):
        RacingGame()

    def run(self):
        self.root.mainloop()
        //holas manuel la verdad eres gay
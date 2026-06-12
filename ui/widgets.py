import tkinter as tk
from ui.styles import *

class ArcadeButton(tk.Button):

    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            bg=BTN_COLOR,
            fg=TEXT_COLOR,
            activebackground=BTN_HOVER,
            activeforeground="white",
            font=BTN_FONT,
            bd=0,
            padx=20,
            pady=10,
            cursor="hand2",
            **kwargs
        )

        self.bind("<Enter>", self.on_hover)
        self.bind("<Leave>", self.on_leave)

    def on_hover(self, e):
        self.config(bg=BTN_HOVER)

    def on_leave(self, e):
        self.config(bg=BTN_COLOR)
        //casmbio en widgets
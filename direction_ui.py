import tkinter as tk

MOVES = {
    "north": (0, 1),
    "south": (0, -1),
    "east": (1, 0),
    "west": (-1, 0),
}

# Arrow keys set the direction the user is facing
KEY_TO_DIRECTION = {
    "Up": "north",
    "Down": "south",
    "Right": "east",
    "Left": "west",
}

class DirectionUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Direction Viewer")
        self.root.geometry("300x300")

        self.position = [0, 0]
        self.facing = "north"

        self.arrow_label = tk.Label(root, text="", font=("Arial", 80))
        self.arrow_label.pack(pady=10)

        self.info_label = tk.Label(root, text="", font=("Arial", 14))
        self.info_label.pack()

        self.hint = tk.Label(root, text="Use arrow keys to turn and move\nSpace = move forward", fg="gray")
        self.hint.pack(pady=10)

        root.bind("<Key>", self.on_key)
        self.update_display()

    def on_key(self, event):
        if event.keysym in KEY_TO_DIRECTION:
            self.facing = KEY_TO_DIRECTION[event.keysym]
        elif event.keysym == "space":
            dx, dy = MOVES[self.facing]
            self.position[0] += dx
            self.position[1] += dy
        self.update_display()

    def update_display(self):
        arrows = {"north": "↑", "south": "↓", "east": "→", "west": "←"}
        self.arrow_label.config(text=arrows[self.facing])
        self.info_label.config(
            text=f"Facing: {self.facing.title()}\nPosition: {tuple(self.position)}"
        )

if __name__ == "__main__":
    root = tk.Tk()
    DirectionUI(root)
    root.mainloop()
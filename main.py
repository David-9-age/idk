# random_toggle_app.py

import tkinter as tk
import random

class RandomNumberApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎲 Random Number Toggle App")

        self.label = tk.Label(root, text="Click to Start", font=("Arial", 24))
        self.label.pack(pady=20)

        self.button = tk.Button(root, text="Toggle", font=("Arial", 16), command=self.toggle)
        self.button.pack(pady=10)

        self.click_count = 0
        self.running = False

    def toggle(self):
        self.click_count += 1
        if self.click_count % 2 == 0:
            self.running = True
            self.update_number()
        else:
            self.running = False

    def update_number(self):
        if self.running:
            number = random.randint(1, 100)
            self.label.config(text=str(number))
            self.root.after(1000, self.update_number)

if __name__ == "__main__":
    root = tk.Tk()
    app = RandomNumberApp(root)
    root.mainloop()
# To run this code, save it as random_toggle_app.py and execute it with Python 3.
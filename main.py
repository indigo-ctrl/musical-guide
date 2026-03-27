import tkinter as tk

class ClickerApp:
    def __init__(self, root):
        self.root = root
        self.counter = 0

        self.root.resizable(width=False, height=False)

        self.center_window(300, 250)

        self.root.title("Обычный кликер")

        self.label = tk.Label(
            self.root,
            text=f"Значение: {self.counter}",
            font=("Arial", 16),
            pady=20
        )
        self.label.pack()

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        self.button_up = tk.Button(
            button_frame,
            text="Увеличить (+)",
            command=self.increment,
            width=12,
            bg="#90EE90"
        )
        self.button_up.pack(side=tk.LEFT, padx=5)

        self.button_down = tk.Button(
            button_frame,
            text="Уменьшить (-)",
            command=self.decrement,
            width=12,
            bg="#FFB6C1"
        )
        self.button_down.pack(side=tk.LEFT, padx=5)

        info_frame = tk.Frame(self.root)
        info_frame.pack(pady=15, fill=tk.X, padx=20)

        tk.Label(info_frame, text="Entry (однострочный):", font=("Arial", 9)).pack(anchor=tk.W)
        self.entry = tk.Entry(info_frame, width=25)
        self.entry.pack(fill=tk.X, pady=2)
        self.entry.insert(0, "Можно ввести одну строку")

        tk.Label(info_frame, text="Text (многострочный):", font=("Arial", 9)).pack(anchor=tk.W, pady=(10,0))
        self.text_widget = tk.Text(info_frame, height=3, width=25)
        self.text_widget.pack(fill=tk.X, pady=2)
        self.text_widget.insert("1.0", "Можно ввести\nнесколько строк текста")

    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def increment(self):
        self.counter += 1
        self.label.config(text=f"Значение: {self.counter}")

    def decrement(self):
        self.counter -= 1
        self.label.config(text=f"Значение: {self.counter}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ClickerApp(root)
    root.mainloop()

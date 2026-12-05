import tkinter as tk
from tkinter import ttk
from tkinter.colorchooser import askcolor


class DrawingBoard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("그림판")
        self.geometry("700x520")

        self.pen_color = "black"
        self.mode_var = tk.StringVar(value="pen")
        self.last_x = None
        self.last_y = None

        # 왼쪽 컨트롤 패널
        control_panel = ttk.Frame(self, width=160)
        control_panel.pack(side=tk.LEFT, fill=tk.Y, padx=5, pady=5)
        control_panel.pack_propagate(False)

        # 모드 선택 (Pen / Eraser) 및 색상 선택 버튼
        mode_frame = ttk.Frame(control_panel)
        mode_frame.pack(fill=tk.X, pady=(5, 10))

        ttk.Radiobutton(
            mode_frame, text="Pen", variable=self.mode_var, value="pen"
        ).pack(anchor="w", padx=15, pady=2)
        ttk.Radiobutton(
            mode_frame, text="Eraser", variable=self.mode_var, value="eraser"
        ).pack(anchor="w", padx=15, pady=2)

        self.color_btn = tk.Button(
            mode_frame, text="Colors", command=self.choose_color
        )
        self.color_btn.pack(fill=tk.X, padx=10, pady=(8, 0))

        ttk.Separator(control_panel, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=8)

        # 펜 두께 조절 (Scale 위젯)
        size_frame = ttk.Frame(control_panel)
        size_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        ttk.Label(size_frame, text="Pen Size").pack(pady=(0, 5))

        self.size_scale = tk.Scale(
            size_frame,
            from_=1,
            to=30,
            orient=tk.VERTICAL,
            length=180
        )
        self.size_scale.set(10)
        self.size_scale.pack(expand=True)

        ttk.Separator(control_panel, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=8)

        # 캔버스 초기화 버튼
        self.clear_btn = tk.Button(
            control_panel, text="Clear Canvas", command=self.clear_canvas
        )
        self.clear_btn.pack(fill=tk.X, padx=10, pady=(0, 10))

        # 오른쪽 드로잉 캔버스
        self.canvas = tk.Canvas(self, bg="white", highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5), pady=5)

        self.canvas.bind("<ButtonPress-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw_line)
        self.canvas.bind("<ButtonRelease-1>", self.reset_pos)

    def choose_color(self):
        color = askcolor(color=self.pen_color, title="Choose Pen Color")[1]
        if color:
            self.pen_color = color
            self.mode_var.set("pen")

    def start_draw(self, event):
        self.last_x = event.x
        self.last_y = event.y

    def draw_line(self, event):
        if self.last_x is None or self.last_y is None:
            self.last_x = event.x
            self.last_y = event.y
            return

        width = self.size_scale.get()
        color = self.pen_color if self.mode_var.get() == "pen" else "white"

        self.canvas.create_line(
            self.last_x,
            self.last_y,
            event.x,
            event.y,
            fill=color,
            width=width,
            capstyle=tk.ROUND,
            smooth=True
        )
        self.last_x = event.x
        self.last_y = event.y

    def reset_pos(self, event):
        self.last_x = None
        self.last_y = None

    def clear_canvas(self):
        self.canvas.delete("all")


if __name__ == "__main__":
    app = DrawingBoard()
    app.mainloop()
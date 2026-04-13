import tkinter as tk
from tkinter import ttk


class SimpleTodo:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Todo")
        self.root.geometry("500x600")
        self.root.minsize(350, 400)
        self.root.resizable(True, True)

        self.todos = []
        self._setup_ui()

    def _setup_ui(self):
        # ── Title ──────────────────────────────────────────────────────────────
        title_frame = tk.Frame(self.root, pady=10)
        title_frame.pack(fill=tk.X)
        tk.Label(
            title_frame, text="Simple Todo", font=("Arial", 22, "bold")
        ).pack()

        # ── Input row ──────────────────────────────────────────────────────────
        input_frame = tk.Frame(self.root, padx=10, pady=5)
        input_frame.pack(fill=tk.X)

        self.entry = tk.Entry(input_frame, font=("Arial", 14))
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        # Pressing Enter adds the current todo and focuses the (cleared) input
        self.entry.bind("<Return>", self._on_enter)
        self.entry.focus_set()

        tk.Button(
            input_frame,
            text="Add",
            command=self._add_todo,
            font=("Arial", 13),
            padx=8,
        ).pack(side=tk.LEFT, padx=(6, 0))

        # ── Remove-all button ──────────────────────────────────────────────────
        tk.Button(
            self.root,
            text="Remove All",
            command=self._remove_all,
            font=("Arial", 12),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            padx=8,
        ).pack(pady=(2, 8))

        ttk.Separator(self.root, orient="horizontal").pack(fill=tk.X, padx=10)

        # ── Scrollable todo list ───────────────────────────────────────────────
        list_container = tk.Frame(self.root)
        list_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.canvas = tk.Canvas(list_container, highlightthickness=0)
        scrollbar = tk.Scrollbar(
            list_container, orient="vertical", command=self.canvas.yview
        )
        self.todo_frame = tk.Frame(self.canvas)

        self.todo_frame.bind(
            "<Configure>",
            lambda _e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            ),
        )

        self._canvas_window = self.canvas.create_window(
            (0, 0), window=self.todo_frame, anchor="nw"
        )
        self.canvas.configure(yscrollcommand=scrollbar.set)

        # Stretch the inner frame to the canvas width
        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfig(
                self._canvas_window, width=e.width
            ),
        )

        # Mouse-wheel scrolling (bind only when the pointer is over the canvas)
        self.canvas.bind("<Enter>", lambda _e: self.canvas.bind_all("<MouseWheel>", self._on_mousewheel))
        self.canvas.bind("<Leave>", lambda _e: self.canvas.unbind_all("<MouseWheel>"))

        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # ── Event handlers ──────────────────────────────────────────────────────────

    def _on_enter(self, _event=None):
        """Add the current todo and keep the input ready for the next one."""
        self._add_todo()

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    # ── Todo operations ────────────────────────────────────────────────────────

    def _add_todo(self):
        text = self.entry.get().strip()
        if not text:
            return
        self.todos.append(text)
        self.entry.delete(0, tk.END)
        self._refresh()
        self.entry.focus_set()

    def _remove_todo(self, index):
        self.todos.pop(index)
        self._refresh()

    def _remove_all(self):
        self.todos.clear()
        self._refresh()

    # ── UI refresh ─────────────────────────────────────────────────────────────

    def _refresh(self):
        """Rebuild the todo list widgets."""
        for widget in self.todo_frame.winfo_children():
            widget.destroy()

        for i, todo in enumerate(self.todos):
            row = tk.Frame(self.todo_frame, pady=4)
            row.pack(fill=tk.X, padx=4)

            tk.Label(
                row,
                text=f"• {todo}",
                font=("Arial", 13),
                anchor="w",
                justify="left",
                wraplength=max(200, self.root.winfo_width() - 80),
            ).pack(side=tk.LEFT, fill=tk.X, expand=True)

            tk.Button(
                row,
                text="✕",
                command=lambda idx=i: self._remove_todo(idx),
                font=("Arial", 11, "bold"),
                bg="#e74c3c",
                fg="white",
                activebackground="#c0392b",
                activeforeground="white",
                relief=tk.FLAT,
                width=3,
            ).pack(side=tk.RIGHT)

            ttk.Separator(self.todo_frame, orient="horizontal").pack(
                fill=tk.X, padx=4
            )


def main():
    root = tk.Tk()
    SimpleTodo(root)
    root.mainloop()


if __name__ == "__main__":
    main()


import tkinter as tk
from tkinter import ttk, messagebox


class BookCoverSizeTool:

    def __init__(self, root):
        self.root = root
        self.root.title("Small Library Book-Cover Size Tool")
        self.root.geometry("950x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#f4f6fb")

        # Available cover sheet sizes (width, height) in cm
        self.cover_sizes = {
            "Small Cover": (30, 22),
            "Medium Cover": (42, 30),
            "Large Cover": (60, 42)
        }

        self.create_header()
        self.create_main_content()
        self.create_footer()
        self.draw_preview()

    def create_header(self):
        header = tk.Frame(self.root, bg="#192a56", height=105)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="SMALL LIBRARY BOOK-COVER SIZE TOOL",
            font=("Arial", 20, "bold"),
            bg="#192a56",
            fg="white"
        ).pack(pady=(20, 5))

        tk.Label(
            header,
            text="Check book dimensions and find the perfect cover sheet",
            font=("Arial", 11),
            bg="#192a56",
            fg="#dfe6e9"
        ).pack()

    def create_main_content(self):
        main = tk.Frame(self.root, bg="#f4f6fb")
        main.pack(fill="both", expand=True, padx=20, pady=15)

        # Left panel
        left = tk.LabelFrame(
            main,
            text=" BOOK DIMENSIONS & COVER SETTINGS ",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#192a56",
            padx=15,
            pady=15
        )
        left.place(x=0, y=0, width=370, height=430)

        tk.Label(
            left,
            text="Enter Book Dimensions (cm)",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#192a56"
        ).pack(anchor="w", pady=(5, 15))

        self.entries = {}

        fields = [
            ("Book Width:", "width"),
            ("Book Height:", "height"),
            ("Book Thickness:", "thickness")
        ]

        for label, key in fields:
            row = tk.Frame(left, bg="white")
            row.pack(fill="x", pady=8)

            tk.Label(
                row,
                text=label,
                font=("Arial", 10),
                bg="white",
                width=17,
                anchor="w"
            ).pack(side="left")

            entry = tk.Entry(
                row,
                font=("Arial", 11),
                width=12,
                relief="solid",
                bd=1
            )
            entry.pack(side="right", padx=5)

            self.entries[key] = entry

        tk.Label(
            left,
            text="Select Cover Sheet Size",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#192a56"
        ).pack(anchor="w", pady=(25, 8))

        self.selected_size = tk.StringVar(value="Medium Cover")

        self.size_combo = ttk.Combobox(
            left,
            textvariable=self.selected_size,
            values=list(self.cover_sizes.keys()),
            state="readonly",
            font=("Arial", 10),
            width=25
        )
        self.size_combo.pack(anchor="w", pady=5)
        self.size_combo.bind(
            "<<ComboboxSelected>>",
            lambda event: self.draw_preview()
        )

        self.size_label = tk.Label(
            left,
            text="Sheet Size: 42 x 30 cm",
            font=("Arial", 10),
            bg="#eaf2f8",
            fg="#192a56",
            padx=10,
            pady=10
        )
        self.size_label.pack(fill="x", pady=15)

        self.size_combo.bind(
            "<<ComboboxSelected>>",
            self.change_size
        )

        tk.Button(
            left,
            text="CHECK COVER FIT",
            font=("Arial", 11, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            relief="flat",
            cursor="hand2",
            command=self.check_fit
        ).pack(fill="x", pady=(15, 8), ipady=7)

        tk.Button(
            left,
            text="RESET",
            font=("Arial", 11, "bold"),
            bg="#e17075",
            fg="white",
            activebackground="#c0392b",
            relief="flat",
            cursor="hand2",
            command=self.reset
        ).pack(fill="x", pady=5, ipady=7)

        # Right panel
        right = tk.LabelFrame(
            main,
            text=" COVER SIZE PREVIEW ",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#192a56",
            padx=10,
            pady=10
        )
        right.place(x=390, y=0, width=520, height=430)

        self.canvas = tk.Canvas(
            right,
            width=480,
            height=260,
            bg="#f8f9fa",
            highlightthickness=0
        )
        self.canvas.pack(pady=10)

        self.result_label = tk.Label(
            right,
            text="Enter book dimensions and check the cover fit.",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#192a56",
            wraplength=450
        )
        self.result_label.pack(pady=10)

        self.details_label = tk.Label(
            right,
            text="",
            font=("Arial", 10),
            bg="white",
            fg="#34495e",
            justify="left"
        )
        self.details_label.pack(pady=5)

    def change_size(self, event=None):
        width, height = self.cover_sizes[self.selected_size.get()]

        self.size_label.config(
            text=f"Sheet Size: {width} x {height} cm"
        )

        self.draw_preview()

    def draw_preview(self):
        self.canvas.delete("all")

        width, height = self.cover_sizes[self.selected_size.get()]

        scale = min(300 / width, 170 / height)

        x1 = (480 - width * scale) / 2
        y1 = (260 - height * scale) / 2
        x2 = x1 + width * scale
        y2 = y1 + height * scale

        # Cover sheet outline
        self.canvas.create_rectangle(
            x1, y1, x2, y2,
            fill="#d6eaf8",
            outline="#2980b9",
            width=3
        )

        # Book outline
        self.canvas.create_rectangle(
            x1 + 10, y1 + 10,
            x2 - 10, y2 - 10,
            fill="#aed6f1",
            outline="#192a56",
            width=2
        )

        self.canvas.create_text(
            240, 130,
            text="COVER SHEET",
            fill="#192a56",
            font=("Arial", 12, "bold")
        )

        self.canvas.create_text(
            240, 245,
            text=f"{width} cm x {height} cm",
            fill="#192a56",
            font=("Arial", 10, "bold")
        )

    def check_fit(self):
        try:
            book_width = float(self.entries["width"].get())
            book_height = float(self.entries["height"].get())
            thickness = float(self.entries["thickness"].get())

            if book_width <= 0 or book_height <= 0 or thickness <= 0:
                messagebox.showerror(
                    "Invalid Input",
                    "Please enter dimensions greater than zero."
                )
                return

            # Allow 2 cm extra on each side for wrapping
            required_width = (2 * book_width) + thickness + 4
            required_height = book_height + 4

            sheet_width, sheet_height = self.cover_sizes[
                self.selected_size.get()
            ]

            fits = (
                required_width <= sheet_width
                and required_height <= sheet_height
            )

            if fits:
                self.result_label.config(
                    text="COVER FITS THE BOOK!",
                    fg="#27ae60"
                )

                messagebox.showinfo(
                    "Cover Fit Result",
                    "SUCCESS! The selected cover sheet is large enough."
                )
            else:
                self.result_label.config(
                    text="COVER DOES NOT FIT!",
                    fg="#c0392b"
                )

                messagebox.showwarning(
                    "Cover Fit Result",
                    "The selected cover sheet is too small.\n"
                    "Please choose a larger cover size."
                )

            self.details_label.config(
                text=(
                    f"Required Sheet Width: {required_width:.1f} cm\n"
                    f"Required Sheet Height: {required_height:.1f} cm\n"
                    f"Available Sheet: {sheet_width} x {sheet_height} cm"
                )
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter valid numeric dimensions."
            )

    def reset(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.selected_size.set("Medium Cover")
        self.change_size()

        self.result_label.config(
            text="Enter book dimensions and check the cover fit.",
            fg="#192a56"
        )

        self.details_label.config(text="")

    def create_footer(self):
        footer = tk.Frame(
            self.root,
            bg="#192a56",
            height=40
        )
        footer.pack(side="bottom", fill="x")

        tk.Label(
            footer,
            text="SMALL LIBRARY BOOK-COVER SIZE TOOL | Library Management System",
            font=("Arial", 9),
            bg="#192a56",
            fg="white"
        ).pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = BookCoverSizeTool(root)
    root.mainloop()

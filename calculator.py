import tkinter as tk
from tkinter import ttk

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)
        self.configure(bg="#f3f3f3")
        self._create_widgets()
        self.expression = ""

    def _create_widgets(self):
        self.display = tk.Entry(self, font=("Segoe UI", 20), borderwidth=2, relief="ridge", justify="right", bg="#fff")
        self.display.grid(row=0, column=0, columnspan=4, padx=8, pady=8, sticky="nsew")

        btn_style = dict(font=("Segoe UI", 16), width=4, height=2, bd=0, bg="#e0e0e0", activebackground="#d4d4d4")
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
            ('=', 5, 0, 4)
        ]
        for (text, row, col, *span) in buttons:
            colspan = span[0] if span else 1
            btn = tk.Button(self, text=text, **btn_style,
                            command=lambda t=text: self._on_button_click(t))
            btn.grid(row=row, column=col, columnspan=colspan, padx=4, pady=4, sticky="nsew")

        for i in range(6):
            self.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.grid_columnconfigure(i, weight=1)

    def _on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.display.delete(0, tk.END)
        elif char == '=':
            try:
                result = str(eval(self.expression))
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, result)
                self.expression = result
            except Exception:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")
                self.expression = ""
        else:
            self.expression += str(char)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, self.expression)

if __name__ == "__main__":
    app = Calculator()
    app.mainloop()

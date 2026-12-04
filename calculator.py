import tkinter as tk


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Calculator")
        self.root.geometry("360x560")
        self.root.configure(bg="#1C1C1C")
        self.root.resizable(False, False)

        self.expression = ""

     

        self.display = tk.Entry(
            root,
            font=("Segoe UI", 28, "bold"),
            bg="#1C1C1C",
            fg="white",
            bd=0,
            justify="right",
            insertbackground="white"
        )

        self.display.grid(
            row=0,
            column=0,
            columnspan=4,
            sticky="nsew",
            padx=12,
            pady=20,
            ipady=18
        )



        BG = "#1C1C1C"
        NUMBER = "#333333"
        OPERATOR = "#FF9500"
        TOP = "#A5A5A5"

        

        buttons = [
            ("C", TOP), ("(", TOP), (")", TOP), ("÷", OPERATOR),
            ("7", NUMBER), ("8", NUMBER), ("9", NUMBER), ("×", OPERATOR),
            ("4", NUMBER), ("5", NUMBER), ("6", NUMBER), ("−", OPERATOR),
            ("1", NUMBER), ("2", NUMBER), ("3", NUMBER), ("+", OPERATOR),
            ("0", NUMBER), (".", NUMBER), ("=", OPERATOR)
        ]

        row = 1
        col = 0

        for text, color in buttons:

            if text == "0":
                btn = self.create_button(text, color)
                btn.grid(
                    row=row,
                    column=col,
                    columnspan=2,
                    sticky="nsew",
                    padx=6,
                    pady=6
                )
                col += 2
                continue

            btn = self.create_button(text, color)
            btn.grid(
                row=row,
                column=col,
                sticky="nsew",
                padx=6,
                pady=6
            )

            col += 1

            if col > 3:
                col = 0
                row += 1

        # Make grid responsive
        for i in range(6):
            self.root.grid_rowconfigure(i, weight=1)

        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)

   

    def create_button(self, text, color):

        button = tk.Button(
            self.root,
            text=text,
            font=("Segoe UI", 18, "bold"),
            bg=color,
            fg="white",
            bd=0,
            relief="flat",
            activebackground="#666666",
            activeforeground="white",
            command=lambda t=text: self.click(t)
        )

        # Hover effect
        button.bind("<Enter>", lambda e: button.config(bg=self.lighten(color)))
        button.bind("<Leave>", lambda e: button.config(bg=color))

        return button


    def lighten(self, color):
        colors = {
            "#333333": "#4A4A4A",
            "#FF9500": "#FFB143",
            "#A5A5A5": "#C5C5C5"
        }
        return colors.get(color, color)

    

    def click(self, value):

        if value == "C":
            self.expression = ""
            self.update_display()
            return

        if value == "=":
            self.calculate()
            return

        symbols = {
            "×": "*",
            "÷": "/",
            "−": "-"
        }

        self.expression += symbols.get(value, value)
        self.update_display()


    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)


    def calculate(self):

        try:
            result = str(eval(self.expression))
            self.expression = result

        except ZeroDivisionError:
            self.expression = "Cannot divide by zero"

        except Exception:
            self.expression = "Error"

        self.update_display()

if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
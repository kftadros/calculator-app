# Calculator App - Simple calculator built with tkinter
# Features: basic math, keyboard support, percentage, parentheses

import tkinter as tk

# Main Calculator class - handles all GUI and calculations
class Calculator:
    # Initialize the calculator window and all buttons
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x500")
        
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        display = tk.Entry(
            root,
            textvar=self.display_var,
            font=("Arial", 24),
            justify="right"
        )
        display.pack(pady=20, padx=10, fill="both", ipady=15)
        
        self.buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
            ["(", ")", "^", "C"]
        ]
        
        button_frame = tk.Frame(root)
        button_frame.pack(padx=10, pady=10, fill="both", expand=True)
        
        for row in self.buttons:
            row_frame = tk.Frame(button_frame)
            row_frame.pack(fill="both", expand=True, pady=5)
            
            for btn_text in row:
                self.create_button(row_frame, btn_text)
    
    def create_button(self, frame, text):
        btn = tk.Button(
            frame,
            text=text,
            font=("Arial", 18),
            command=lambda: self.on_button_click(text)
        )
        
        if text in ["=", "+", "-", "*", "/"]:
            btn.config(bg="#FF9500", fg="white")
        elif text == "C":
            btn.config(bg="#FF3B30", fg="white")
        else:
            btn.config(bg="#E8E8E8")
        
        btn.pack(side="left", fill="both", expand=True, padx=2)
    
    # Handle button clicks and perform calculations
    def on_button_click(self, char):
        current = self.display_var.get()
        if char == "C":
            self.display_var.set("0")
        elif char == "Backspace":
            if len(current) > 1:
                self.display_var.set(current[:-1])
            else:
                self.display_var.set("0")
        elif char == "√":
            try:
                result = float(current) ** 0.5
                self.display_var.set(str(result))
            except:
                self.display_var.set("Error")
        elif char == "^":
            try:
                result = float(current) ** 2
                self.display_var.set(str(result))
            except:
                self.display_var.set("Error")
        elif char == "%":
            try:
                result = float(current) / 100
                self.display_var.set(str(result))
            except:
                self.display_var.set("Error")
        elif char == "=":
            try:
                result = eval(current)
                self.last_result = result
                self.display_var.set(str(result))
            except:
                self.display_var.set("Error")
        else:
            if current == "0":
                self.display_var.set(char)
            else:
                self.display_var.set(current + char)

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()
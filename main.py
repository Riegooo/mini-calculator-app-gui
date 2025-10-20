import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.result = 0
        self.setup_ui()
    
    def setup_ui(self):
        self.root.geometry("400x550")
        self.root.title("Calculator")
        self.root.resizable(False, False)

        self.bg_color = "#1e1e2e"
        self.fg_color = "#cdd6f4"
        self.accent_color = "#89b4fa"
        self.error_color = "#f38ba8"
        self.success_color = "#a6e3a1"
        
        self.root.configure(bg=self.bg_color)
        
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title = tk.Label(
            main_frame,
            text="Simple Calculator",
            font=('Segoe UI', 24, 'bold'),
            bg=self.bg_color,
            fg=self.accent_color
        )
        title.pack(pady=(0, 20))
        
        self.result_label = tk.Label(
            main_frame,
            text="0",
            font=('Segoe UI', 32, 'bold'),
            bg="#313244",
            fg=self.fg_color,
            relief=tk.FLAT,
            anchor="e",
            padx=15,
            pady=20
        )
        self.result_label.pack(fill=tk.X, pady=(0, 20))
        
        input_frame = tk.Frame(main_frame, bg=self.bg_color)
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(input_frame, text="Operator:", font=('Segoe UI', 10, 'bold'), bg=self.bg_color, fg=self.fg_color).pack(anchor="w")
        self.operator_entry = tk.Entry(
            input_frame,
            font=('Segoe UI', 12),
            bg="#313244",
            fg=self.accent_color,
            relief=tk.FLAT,
            width=20
        )
        self.operator_entry.pack(fill=tk.X, pady=(5, 15))
        
        tk.Label(input_frame, text="Number 1:", font=('Segoe UI', 10, 'bold'), bg=self.bg_color, fg=self.fg_color).pack(anchor="w")
        self.num_entry_1 = tk.Entry(
            input_frame,
            font=('Segoe UI', 12),
            bg="#313244",
            fg=self.accent_color,
            relief=tk.FLAT,
            width=20
        )
        self.num_entry_1.pack(fill=tk.X, pady=(5, 15))
        
        tk.Label(input_frame, text="Number 2:", font=('Segoe UI', 10, 'bold'), bg=self.bg_color, fg=self.fg_color).pack(anchor="w")
        self.num_entry_2 = tk.Entry(
            input_frame,
            font=('Segoe UI', 12),
            bg="#313244",
            fg=self.accent_color,
            relief=tk.FLAT,
            width=20
        )
        self.num_entry_2.pack(fill=tk.X, pady=(5, 0))
        
        self.detection_label = tk.Label(
            main_frame,
            text="",
            font=('Segoe UI', 9),
            bg=self.bg_color,
            fg=self.error_color,
            wraplength=350,
            justify=tk.LEFT
        )
        self.detection_label.pack(fill=tk.X, pady=(15, 10))
        
        button_frame = tk.Frame(main_frame, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        self.calc_button = tk.Button(
            button_frame,
            text="Calculate",
            command=self.calculate,
            font=('Segoe UI', 11, 'bold'),
            bg=self.accent_color,
            fg=self.bg_color,
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=12
        )
        self.calc_button.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 7))
        
        self.clear_button = tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_all,
            font=('Segoe UI', 11, 'bold'),
            bg=self.error_color,
            fg=self.bg_color,
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=12
        )
        self.clear_button.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(7, 0))
    
    def calculate(self):
        operator = self.operator_entry.get().strip()
        num1_str = self.num_entry_1.get().strip()
        num2_str = self.num_entry_2.get().strip()
        
        self.detection_label.config(text="")
        
        if not operator:
            self.set_error("Please enter an operator (+, -, *, /)")
            return
        
        if not num1_str or not num2_str:
            self.set_error("Please enter both numbers")
            return
        
        try:
            num1 = float(num1_str)
            num2 = float(num2_str)
        except ValueError:
            self.set_error("Numbers only! No letters allowed.")
            return
        
        if operator not in ["+", "-", "*", "/"]:
            self.set_error("Invalid operator. Use +, -, *, or /")
            return
        
        try:
            if operator == "+":
                self.result = num1 + num2
            elif operator == "-":
                self.result = num1 - num2
            elif operator == "*":
                self.result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    self.set_error("Cannot divide by zero")
                    return
                self.result = num1 / num2
            
            if isinstance(self.result, float) and self.result.is_integer():
                self.result_label.config(text=str(int(self.result)))
            else:
                self.result_label.config(text=f"{self.result:.6g}")
            
            self.detection_label.config(text="Calculation complete", fg=self.success_color)
        
        except Exception as e:
            self.set_error(f"Error: {str(e)}")
    
    def set_error(self, message):
        self.detection_label.config(text=message, fg=self.error_color)
    
    def clear_all(self):
        confirm = messagebox.askyesno("Clear All", "Do you want to clear all fields?")
        if confirm:
            self.result = 0
            self.operator_entry.delete(0, tk.END)
            self.num_entry_1.delete(0, tk.END)
            self.num_entry_2.delete(0, tk.END)
            self.result_label.config(text="0")
            self.detection_label.config(text="")

if __name__ == "__main__":
    window = tk.Tk()
    app = Calculator(window)
    window.mainloop()
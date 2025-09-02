import tkinter as tk
from tkinter import ttk, messagebox
from java_optimizer import optimize_java_code
from lex_optimizer import optimize_lex_code
from python_optimizer import optimize_python_code
from c_optimizer import optimize_c_code

class CodeOptimizerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("✨ Multi-Language Code Optimizer")
        self.root.geometry("1000x780")
        self.root.configure(bg="#eaf0f6")  # soft blue-gray background

        self.language_var = tk.StringVar()

        # ======= Header =======
        header = tk.Label(root, text="🧠 Multi-Language Code Optimizer", font=("Segoe UI", 22, "bold"),
                          bg="#eaf0f6", fg="#1a1a1a")
        header.pack(pady=20)

        # ======= Language Dropdown =======
        frame_top = tk.Frame(root, bg="#ffffff", bd=1, relief="ridge")
        frame_top.pack(pady=10)
        frame_top.configure(highlightbackground="#d0d0d0", highlightthickness=1)

        self.language_label = tk.Label(frame_top, text="Select Language:", font=("Segoe UI", 12, "bold"), bg="#ffffff")
        self.language_label.pack(side=tk.LEFT, padx=10, pady=10)

        self.language_menu = ttk.Combobox(frame_top, textvariable=self.language_var, font=("Segoe UI", 11),
                                          width=20, state="readonly")
        self.language_menu['values'] = ("Java", "Lex", "Python", "C")
        self.language_menu.pack(side=tk.LEFT, padx=10, pady=10)

        # ======= Input Section =======
        self._create_section("Input Code:", "input_text", row_height=15)

        # ======= Optimize Button =======
        self.optimize_button = tk.Button(root, text="✨ Optimize Code", command=self.optimize_code,
                                         font=("Segoe UI", 12, "bold"), bg="#009688", fg="white",
                                         activebackground="#00796b", relief="flat", padx=30, pady=10, cursor="hand2",
                                         bd=0)
        self.optimize_button.pack(pady=20)
        self.optimize_button.configure(highlightbackground="#ccc", highlightthickness=0)

        # ======= Output Section =======
        self._create_section("Optimized Code:", "output_text", row_height=15)

    def _create_section(self, label_text, text_attr, row_height):
        label = tk.Label(self.root, text=label_text, font=("Segoe UI", 12, "bold"), bg="#eaf0f6", fg="#1a1a1a")
        label.pack()

        frame = tk.Frame(self.root, bg="#ffffff", bd=2, relief="groove")
        frame.pack(padx=20, pady=10)

        text_widget = tk.Text(frame, height=row_height, width=110, font=("Consolas", 11),
                              bg="#fefefe", fg="#333333", relief="flat", wrap=tk.WORD)
        text_widget.pack(padx=10, pady=10)

        setattr(self, text_attr, text_widget)

    def optimize_code(self):
        language = self.language_var.get()
        code = self.input_text.get("1.0", tk.END)

        if not code.strip():
            messagebox.showerror("Error", "Please enter or paste some code.")
            return

        if language == "Java":
            optimized_code = optimize_java_code(code)
        elif language == "Lex":
            optimized_code = optimize_lex_code(code)
        elif language == "Python":
            optimized_code = optimize_python_code(code)
        elif language == "C":
            optimized_code = optimize_c_code(code)
        else:
            messagebox.showerror("Error", "Please select a programming language.")
            return

        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, optimized_code)

if __name__ == '__main__':
    root = tk.Tk()
    app = CodeOptimizerGUI(root)
    root.mainloop()

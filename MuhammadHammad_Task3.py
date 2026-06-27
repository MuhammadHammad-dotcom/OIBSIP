"""
Oasis Infobyte Internship - Task 3: Password Generator (Advanced GUI)
Author: Muhammad Hammad
Domain: Python Programming
"""

import tkinter as tk
from tkinter import messagebox
import string
import secrets  
import pyperclip  

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Secure Pass Gen Pro")
        self.root.geometry("420x520")
        self.root.configure(bg="#1e272e")
        self.root.resizable(False, False)

        # Header Title
        title = tk.Label(root, text="🛡️ SECURE PASSWORD GENERATOR", font=("Helvetica", 14, "bold"), bg="#1e272e", fg="#05c46b")
        title.pack(pady=20)

        # --- Length Controller ---
        tk.Label(root, text="Password Length:", font=("Helvetica", 11), bg="#1e272e", fg="#d2dae2").pack(anchor="w", padx=40)
        self.length_slider = tk.Scale(root, from_=8, to=32, orient="horizontal", bg="#2f3542", fg="white", highlightthickness=0, troughcolor="#57606f")
        self.length_slider.set(12)  
        self.length_slider.pack(fill="x", padx=40, pady=5)

        # --- Complexity Checkboxes ---
        self.use_uppercase = tk.BooleanVar(value=True)
        self.use_lowercase = tk.BooleanVar(value=True)
        self.use_numbers = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=True)
        self.exclude_ambiguous = tk.BooleanVar(value=False)

        cb_frame = tk.LabelFrame(root, text=" Character Customization ", font=("Helvetica", 10), bg="#1e272e", fg="#808e9b", bd=1)
        cb_frame.pack(fill="x", padx=40, pady=15)

        tk.Checkbutton(cb_frame, text="Include Uppercase (A-Z)", variable=self.use_uppercase, bg="#1e272e", fg="white", selectcolor="#2f3542", activebackground="#1e272e", activeforeground="white").pack(anchor="w", padx=10, pady=2)
        tk.Checkbutton(cb_frame, text="Include Lowercase (a-z)", variable=self.use_lowercase, bg="#1e272e", fg="white", selectcolor="#2f3542", activebackground="#1e272e", activeforeground="white").pack(anchor="w", padx=10, pady=2)
        tk.Checkbutton(cb_frame, text="Include Numbers (0-9)", variable=self.use_numbers, bg="#1e272e", fg="white", selectcolor="#2f3542", activebackground="#1e272e", activeforeground="white").pack(anchor="w", padx=10, pady=2)
        tk.Checkbutton(cb_frame, text="Include Symbols (@, #, $, etc.)", variable=self.use_symbols, bg="#1e272e", fg="white", selectcolor="#2f3542", activebackground="#1e272e", activeforeground="white").pack(anchor="w", padx=10, pady=2)
        tk.Checkbutton(cb_frame, text="Exclude Ambiguous Characters (e.g. l, 1, O, 0)", variable=self.exclude_ambiguous, bg="#1e272e", fg="#ffdd59", selectcolor="#2f3542", activebackground="#1e272e", activeforeground="#ffdd59").pack(anchor="w", padx=10, pady=5)

        # --- Generate Button ---
        gen_btn = tk.Button(root, text="Generate Password", font=("Helvetica", 12, "bold"), bg="#05c46b", fg="white", activebackground="#04a757", activeforeground="white", cursor="hand2", command=self.generate_password)
        gen_btn.pack(pady=10, ipadx=10)

        # --- Output Entry & Strength Bar ---
        self.output_entry = tk.Entry(root, font=("Courier", 14, "bold"), bg="#2f3542", fg="#0be881", bd=0, justify="center")
        self.output_entry.pack(fill="x", padx=40, pady=10, ipady=8)

        self.strength_label = tk.Label(root, text="Strength: Unknown", font=("Helvetica", 10, "italic"), bg="#1e272e", fg="#808e9b")
        self.strength_label.pack()

        # --- Copy Button ---
        copy_btn = tk.Button(root, text="📋 Copy to Clipboard", font=("Helvetica", 10), bg="#3c6382", fg="white", activebackground="#0a3d62", activeforeground="white", command=self.copy_to_clipboard)
        copy_btn.pack(pady=10)

    def generate_password(self):
        char_pool = ""
        if self.use_uppercase.get(): char_pool += string.ascii_uppercase
        if self.use_lowercase.get(): char_pool += string.ascii_lowercase
        if self.use_numbers.get(): char_pool += string.digits
        if self.use_symbols.get(): char_pool += string.punctuation

        if self.exclude_ambiguous.get():
            for char in "l1O0I|o":
                char_pool = char_pool.replace(char, "")

        if not char_pool:
            messagebox.showerror("Error", "Please select at least one character type!")
            return

        length = self.length_slider.get()
        
        # Cryptographically secure character compilation
        password = "".join(secrets.choice(char_pool) for _ in range(length))

        self.output_entry.delete(0, tk.END)
        self.output_entry.insert(0, password)
        
        self.evaluate_strength(password, length)

    def evaluate_strength(self, pwd, length):
        types_count = sum([self.use_uppercase.get(), self.use_lowercase.get(), self.use_numbers.get(), self.use_symbols.get()])
        
        if length >= 14 and types_count >= 3:
            self.strength_label.config(text="Strength: Strong 💪", fg="#05c46b")
        elif length >= 10 and types_count >= 2:
            self.strength_label.config(text="Strength: Medium ⚠️", fg="#ffdd59")
        else:
            self.strength_label.config(text="Strength: Weak ❌", fg="#ff5e57")

    def copy_to_clipboard(self):
        password = self.output_entry.get()
        if password:
            pyperclip.copy(password)
            messagebox.showinfo("Success", "Password copied to clipboard successfully!")
        else:
            messagebox.showwarning("Warning", "Generate a password first!")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()
"""
Oasis Infobyte Internship - Task 2: BMI Calculator (Advanced GUI)
Author: Muhammad Hammad
Domain: Python Programming
"""

import tkinter as tk
from tkinter import messagebox

class BMICalculatorApp:
    def __init__(self, window):
        self.window = window
        self.window.title("BMI Calculator & Analyzer")
        self.window.geometry("400x480")
        self.window.configure(bg="#f4f6f9")
        self.window.resizable(False, False)

        # Main Title Label
        title_label = tk.Label(
            window, 
            text="Body Mass Index Calculator", 
            font=("Helvetica", 16, "bold"), 
            bg="#f4f6f9", 
            fg="#2c3e50"
        )
        title_label.pack(pady=20)

        # --- Input Fields Container ---
        input_frame = tk.Frame(window, bg="#f4f6f9")
        input_frame.pack(pady=10)

        # Weight Input
        tk.Label(input_frame, text="Weight (kg):", font=("Helvetica", 11, "bold"), bg="#f4f6f9", fg="#34495e").grid(row=0, column=0, sticky="w", pady=10)
        self.weight_entry = tk.Entry(input_frame, font=("Helvetica", 11), width=15, bd=2, relief="groove")
        self.weight_entry.grid(row=0, column=1, padx=10, pady=10)

        # Height Input
        tk.Label(input_frame, text="Height (meters):", font=("Helvetica", 11, "bold"), bg="#f4f6f9", fg="#34495e").grid(row=1, column=0, sticky="w", pady=10)
        self.height_entry = tk.Entry(input_frame, font=("Helvetica", 11), width=15, bd=2, relief="groove")
        self.height_entry.grid(row=1, column=1, padx=10, pady=10)

        # --- Action Button ---
        calculate_btn = tk.Button(
            window, 
            text="Calculate BMI", 
            font=("Helvetica", 12, "bold"), 
            bg="#3498db", 
            fg="white", 
            padx=20, 
            pady=5,
            activebackground="#2980b9",
            activeforeground="white",
            command=self.perform_bmi_calculation
        )
        calculate_btn.pack(pady=20)

        # --- Results Display Container ---
        self.result_frame = tk.LabelFrame(window, text=" Your Assessment ", font=("Helvetica", 10, "bold"), bg="white", fg="#7f8c8d", bd=2, relief="solid")
        self.result_frame.pack(padx=30, pady=15, fill="both", expand=True)

        self.bmi_value_label = tk.Label(self.result_frame, text="BMI: --", font=("Helvetica", 14, "bold"), bg="white", fg="#2c3e50")
        self.bmi_value_label.pack(pady=10)

        self.status_label = tk.Label(self.result_frame, text="Category: Pending", font=("Helvetica", 12), bg="white", fg="#7f8c8d")
        self.status_label.pack(pady=5)

    def determine_category(self, bmi):
        """Categorizes BMI value and maps it to a unique alert color"""
        if bmi < 18.5:
            return "Underweight", "#e67e22"  # Orange
        elif 18.5 <= bmi < 24.9:
            return "Normal Weight", "#2ecc71"  # Green
        elif 25.0 <= bmi < 29.9:
            return "Overweight", "#f1c40f"  # Yellow
        else:
            return "Obese", "#e74c3c"  # Red

    def perform_bmi_calculation(self):
        """Validates entry fields and calculates the metric BMI value"""
        try:
            raw_weight = self.weight_entry.get().strip()
            raw_height = self.height_entry.get().strip()

            if not raw_weight or not raw_height:
                messagebox.showwarning("Missing Fields", "Please fill out both weight and height entries.")
                return

            weight = float(raw_weight)
            height = float(raw_height)

            if weight <= 0 or height <= 0:
                messagebox.showerror("Invalid Values", "Weight and height must be positive numbers greater than zero.")
                return

            # Mathematical Formula: BMI = kg / m^2
            calculated_bmi = weight / (height ** 2)
            rounded_bmi = round(calculated_bmi, 2)

            category_text, status_color = self.determine_category(rounded_bmi)

            # Dynamic UI Status Update
            self.bmi_value_label.config(text=f"BMI: {rounded_bmi:.2f}", fg=status_color)
            self.status_label.config(text=f"Category: {category_text}", fg=status_color)

        except ValueError:
            messagebox.showerror("Type Error", "Please enter valid numeric digits (e.g., Weight: 70, Height: 1.75).")

if __name__ == "__main__":
    root_window = tk.Tk()
    app_instance = BMICalculatorApp(root_window)
    root_window.mainloop()
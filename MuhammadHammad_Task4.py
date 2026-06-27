"""
Oasis Infobyte Internship - Task 4: Weather Forecast App (Advanced GUI)
Author: Muhammad Hammad
Domain: Python Programming
"""

import tkinter as tk
from tkinter import messagebox
import requests

class WeatherForecastApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SkyCast - Weather Terminal")
        self.root.geometry("450x550")
        self.root.configure(bg="#2c3e50")
        self.root.resizable(False, False)

        # Replace this with your actual OpenWeatherMap API Key
        self.api_key = "YOUR_API_KEY_HERE"

        # --- Header ---
        title_label = tk.Label(root, text="🌤 ... LIVE WEATHER STATION", font=("Helvetica", 14, "bold"), bg="#2c3e50", fg="#ecf0f1")
        title_label.pack(pady=15)

        # --- Search Box ---
        search_frame = tk.Frame(root, bg="#2c3e50")
        search_frame.pack(pady=10)

        self.city_entry = tk.Entry(search_frame, font=("Helvetica", 12), width=20, bd=0, justify="center")
        self.city_entry.insert(0, "Karachi")  
        self.city_entry.grid(row=0, column=0, padx=10, ipady=5)

        search_btn = tk.Button(search_frame, text="Get Weather", font=("Helvetica", 10, "bold"), bg="#1abc9c", fg="white", bd=0, activebackground="#16a085", activeforeground="white", command=self.fetch_weather_data)
        search_btn.grid(row=0, column=1, padx=5, ipady=4)

        # --- Weather Parameters Layout ---
        self.weather_frame = tk.LabelFrame(root, text=" Current Conditions ", font=("Helvetica", 10, "bold"), bg="#34495e", fg="#bdc3c7", bd=1)
        self.weather_frame.pack(padx=30, pady=15, fill="both", expand=True)

        self.location_label = tk.Label(self.weather_frame, text="City: --", font=("Helvetica", 14, "bold"), bg="#34495e", fg="#ffffff")
        self.location_label.pack(pady=10)

        self.temp_label = tk.Label(self.weather_frame, text="--°C", font=("Helvetica", 36, "bold"), bg="#34495e", fg="#e74c3c")
        self.temp_label.pack()

        self.desc_label = tk.Label(self.weather_frame, text="Condition: Pending", font=("Helvetica", 12, "italic"), bg="#34495e", fg="#ecf0f1")
        self.desc_label.pack(pady=5)

        meta_frame = tk.Frame(self.weather_frame, bg="#34495e")
        meta_frame.pack(pady=15)

        self.humidity_label = tk.Label(meta_frame, text="Humidity: --%", font=("Helvetica", 10), bg="#34495e", fg="#bdc3c7")
        self.humidity_label.grid(row=0, column=0, padx=20)

        self.wind_label = tk.Label(meta_frame, text="Wind Speed: -- m/s", font=("Helvetica", 10), bg="#34495e", fg="#bdc3c7")
        self.wind_label.grid(row=0, column=1, padx=20)

    def fetch_weather_data(self):
        city_name = self.city_entry.get().strip()

        if not city_name:
            messagebox.showwarning("Input Error", "Please write a city name first.")
            return

        weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={self.api_key}&units=metric"

        try:
            response = requests.get(weather_url, timeout=10)
            data = response.json()

            if response.status_code == 404:
                messagebox.showerror("City Not Found", f"Could not find weather records for '{city_name}'. Check spelling.")
                return
            elif response.status_code != 200:
                messagebox.showerror("API Error", "Something went wrong on the server side. Try again later.")
                return

            # Parsing elements from response payload
            parsed_city = data["name"]
            parsed_country = data["sys"]["country"]
            parsed_temp = data["main"]["temp"]
            parsed_humidity = data["main"]["humidity"]
            parsed_wind = data["wind"]["speed"]
            parsed_desc = data["weather"][0]["description"].title()

            # Assign values to labels
            self.location_label.config(text=f"{parsed_city}, {parsed_country}")
            self.temp_label.config(text=f"{parsed_temp:.1f}°C")
            self.desc_label.config(text=f"Condition: {parsed_desc}")
            self.humidity_label.config(text=f"Humidity: {parsed_humidity}%")
            self.wind_label.config(text=f"Wind Speed: {parsed_wind} m/s")

        except requests.ConnectionError:
            messagebox.showerror("Network Offline", "Failed to connect. Please check your internet connection.")
        except requests.Timeout:
            messagebox.showerror("Timeout Error", "The request timed out. Try again.")

if __name__ == "__main__":
    root_window = tk.Tk()
    app_instance = WeatherForecastApp(root_window)
    root_window.mainloop()
import tkinter as tk
from tkinter import messagebox
import csv
from datetime import datetime
import matplotlib.pyplot as plt

FILE = "bmi_data.csv"

def calculate_bmi(weight, height):
    return weight / (height ** 2)

def categorize_bmi(bmi):
    if bmi < 18.5: return "Underweight"
    elif bmi < 25: return "Normal"
    elif bmi < 30: return "Overweight"
    else: return "Obese"

def save_data(name, weight, height, bmi, category):
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, weight, height, bmi, category, datetime.now()])

def calculate():
    try:
        name = name_entry.get()
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if not name or weight <= 0 or height <= 0:
            raise ValueError

        bmi = calculate_bmi(weight, height)
        category = categorize_bmi(bmi)

        result_label.config(text=f"BMI: {bmi:.2f} | {category}")
        save_data(name, weight, height, bmi, category)

    except:
        messagebox.showerror("Error", "Please enter valid data.")

def show_history():
    dates = []
    bmis = []

    try:
        with open(FILE) as f:
            reader = csv.reader(f)
            for row in reader:
                dates.append(row[5])
                bmis.append(float(row[3]))

        plt.plot(dates, bmis, marker='o')
        plt.xticks(rotation=45)
        plt.title("BMI Trend")
        plt.xlabel("Date")
        plt.ylabel("BMI")
        plt.tight_layout()
        plt.show()

    except:
        messagebox.showerror("Error", "No data found.")

# ===== GUI =====
app = tk.Tk()
app.title("BMI Calculator")
app.geometry("350x300")

tk.Label(app, text="Name").pack()
name_entry = tk.Entry(app)
name_entry.pack()

tk.Label(app, text="Weight (kg)").pack()
weight_entry = tk.Entry(app)
weight_entry.pack()

tk.Label(app, text="Height (m)").pack()
height_entry = tk.Entry(app)
height_entry.pack()

tk.Button(app, text="Calculate BMI", command=calculate).pack(pady=10)
result_label = tk.Label(app, text="")
result_label.pack()

tk.Button(app, text="View BMI History", command=show_history).pack(pady=10)

app.mainloop()

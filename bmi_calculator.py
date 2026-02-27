import customtkinter as ctk
from tkinter import messagebox, StringVar

def bmi_calculator():
    try:
        weight = height = 0
        if unit_weight.get() == "kg":
            weight = float(entry_weight.get())
        elif unit_weight.get() == "lbs":
            weight = float(entry_weight.get()) * 0.453592
        if unit_height.get() == "m":
            height = float(entry_height.get())
        elif unit_height.get() == "cm":
            height = float(entry_height.get()) / 100
        elif unit_height.get() == "ft":
            height = float(entry_height.get()) * 0.3048
        if weight <= 0 or height <= 0:
            raise ValueError
        bmi = weight / (height * height)
        label_result.configure(text=f"BMI: {bmi:.2f}")

        if bmi < 18.5:
            label_condition.configure(text="Underweight", text_color="#FFA500")
        elif 18.5 <= bmi < 24.9:
            label_condition.configure(text="Normal Weight", text_color="#00FF00")
        elif 25 <= bmi < 29.9:
            label_condition.configure(text="Overweight", text_color="#FF4500")
        else:
            label_condition.configure(text="Obese", text_color="#FF0000")
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numbers!")

def clear_fields():
    entry_weight.delete(0, "end")
    entry_height.delete(0, "end")
    label_result.configure(text="")
    label_condition.configure(text="")
    unit_weight.set("kg")
    unit_height.set("m")

# ---------- Main Window ----------
root = ctk.CTk()
root.title("BMI Calculator")
root.geometry("400x320")  # keep original small window
ctk.set_default_color_theme("dark-blue")

# ---------- Centered Frame ----------
# ---------- Centered Frame ----------
frame = ctk.CTkFrame(root, corner_radius=15, fg_color="#2c2f41")
frame.pack(padx=10, pady=10, expand=True)  # center with padding, automatically fills nicely

# ---------- Weight ----------
label_weight = ctk.CTkLabel(frame, text="Enter your weight:", font=("Helvetica", 14, "bold"), text_color="#F5F5F5")
label_weight.grid(row=0, column=0, padx=10, pady=10, sticky="w")

entry_weight = ctk.CTkEntry(frame, width=160, font=("Helvetica", 12))
entry_weight.grid(row=0, column=1, padx=10, pady=10, sticky="w")

unit_weight = StringVar(value="kg")
radio_kg = ctk.CTkRadioButton(frame, text="Kilograms", variable=unit_weight, value="kg", text_color="#F5F5F5")
radio_kg.grid(row=1, column=0, pady=6, sticky="w")
radio_lbs = ctk.CTkRadioButton(frame, text="Pounds", variable=unit_weight, value="lbs", text_color="#F5F5F5")
radio_lbs.grid(row=1, column=1, pady=6, sticky="w")

# ---------- Height ----------
label_height = ctk.CTkLabel(frame, text="Enter your height:", font=("Helvetica", 14, "bold"), text_color="#F5F5F5")
label_height.grid(row=2, column=0, padx=10, pady=10, sticky="w")

entry_height = ctk.CTkEntry(frame, width=160, font=("Helvetica", 12))
entry_height.grid(row=2, column=1, padx=10, pady=10, sticky="w")

unit_height = StringVar(value="m")
radio_m = ctk.CTkRadioButton(frame, text="Meters", variable=unit_height, value="m", text_color="#F5F5F5")
radio_cm = ctk.CTkRadioButton(frame, text="Centimeters", variable=unit_height, value="cm", text_color="#F5F5F5")
radio_ft = ctk.CTkRadioButton(frame, text="Feet", variable=unit_height, value="ft", text_color="#F5F5F5")
radio_m.grid(row=3, column=0, pady=6, sticky="w")
radio_cm.grid(row=3, column=1, pady=6, sticky="w")
radio_ft.grid(row=3, column=2, pady=6, sticky="w")

# ---------- Buttons ----------
button_calc = ctk.CTkButton(frame, text="Calculate BMI", command=bmi_calculator,
                            fg_color="#1ABC9C", hover_color="#16A085", font=("Helvetica", 12, "bold"))
button_calc.grid(row=4, column=0, columnspan=3, pady=12, sticky="ew", padx=10)

reset_button = ctk.CTkButton(frame, text="Reset", command=clear_fields,
                             fg_color="#E74C3C", hover_color="#C0392B", font=("Helvetica", 11, "bold"))
reset_button.grid(row=5, column=2, sticky="e", padx=10, pady=8)

# ---------- Result Labels ----------
label_result = ctk.CTkLabel(frame, text="", font=("Helvetica", 13, "bold"), text_color="#F5F5F5")
label_result.grid(row=5, column=0, columnspan=2, sticky="w", padx=10, pady=8)

label_condition = ctk.CTkLabel(frame, text="", font=("Helvetica", 13, "bold"))
label_condition.grid(row=6, column=0, columnspan=3, pady=8)

frame.grid_columnconfigure((0,1,2), weight=1)

root.mainloop()
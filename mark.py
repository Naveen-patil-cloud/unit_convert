import tkinter as tk
from tkinter import ttk

def convert_units():
    unit_type = unit_type_var.get()
    value = input_value.get()

    try:
        value = float(value)
    except ValueError:
        result_label.config(text="Enter a valid number")
        return

    result = ""

    if unit_type == "Temperature":
        if from_unit.get() == "Celsius" and to_unit.get() == "Fahrenheit":
            result = value * 9 / 5 + 32
        elif from_unit.get() == "Fahrenheit" and to_unit.get() == "Celsius":
            result = (value - 32) * 5 / 9
        else:
            result = value

    elif unit_type == "Weight":
        if from_unit.get() == "Kilograms" and to_unit.get() == "Pounds":
            result = value * 2.20462
        elif from_unit.get() == "Pounds" and to_unit.get() == "Kilograms":
            result = value / 2.20462
        else:
            result = value

    elif unit_type == "Length":
        if from_unit.get() == "Meters" and to_unit.get() == "Feet":
            result = value * 3.28084
        elif from_unit.get() == "Feet" and to_unit.get() == "Meters":
            result = value / 3.28084
        else:
            result = value

    result_label.config(text=f"Result: {round(result, 2)}")

def update_units(event):
    unit_type = unit_type_var.get()
    if unit_type == "Temperature":
        options = ["Celsius", "Fahrenheit"]
    elif unit_type == "Weight":
        options = ["Kilograms", "Pounds"]
    elif unit_type == "Length":
        options = ["Meters", "Feet"]

    from_unit['values'] = options
    to_unit['values'] = options
    from_unit.current(0)
    to_unit.current(1)

# GUI setup
root = tk.Tk()
root.title("Unit Converter")
root.geometry("350x300")
root.resizable(False, False)

unit_type_var = tk.StringVar()
unit_type_label = tk.Label(root, text="Select Unit Type:")
unit_type_label.pack(pady=5)

unit_type_menu = ttk.Combobox(root, textvariable=unit_type_var, values=["Temperature", "Weight", "Length"])
unit_type_menu.current(0)
unit_type_menu.bind("<<ComboboxSelected>>", update_units)
unit_type_menu.pack()

from_unit = ttk.Combobox(root)
to_unit = ttk.Combobox(root)
update_units(None)  # Initialize dropdowns
from_unit.pack(pady=5)
to_unit.pack(pady=5)

input_value = tk.Entry(root)
input_value.pack(pady=5)
input_value.insert(0, "Enter value")

convert_btn = tk.Button(root, text="Convert", command=convert_units)
convert_btn.pack(pady=10)

result_label = tk.Label(root, text="Result: ")
result_label.pack(pady=10)

root.mainloop()

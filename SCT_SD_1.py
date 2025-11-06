import tkinter as tk
from tkinter import messagebox

def convert_all_scales(value):
    """Convert a temperature value into Celsius, Fahrenheit, and Kelvin assuming input is Celsius."""
    try:
        value = float(value)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number!")
        return None

    # Input assumed as Celsius
    celsius = value
    fahrenheit = (celsius * 9 / 5) + 32
    kelvin = celsius + 273.15

    return round(celsius, 2), round(fahrenheit, 2), round(kelvin, 2)

def perform_conversion():
    """Perform conversion and display results."""
    value = entry_value.get()

    result = convert_all_scales(value)
    if result:
        c, f, k = result
        result_label.config(
            text=(
                f"🌡️ Converted Values:\n\n"
                f"• Celsius: {c} °C\n"
                f"• Fahrenheit: {f} °F\n"
                f"• Kelvin: {k} K"
            ),
            fg="#0078D7"
        )

# ---------------- GUI SETUP ----------------
root = tk.Tk()
root.title("🌡️ 3-Scale Temperature Converter")
root.geometry("400x380")
root.resizable(False, False)
root.config(bg="#f4f6f7")

# Title
title = tk.Label(
    root,
    text="🌡️ Temperature Converter ",
    font=("Helvetica", 15, "bold"),
    bg="#f4f6f7",
    fg="#333"
)
title.pack(pady=20)

# Input Frame
input_frame = tk.Frame(root, bg="#f4f6f7")
input_frame.pack(pady=10)

tk.Label(input_frame, text="Enter Temperature (°C):", bg="#f4f6f7", font=("Arial", 12)).grid(row=0, column=0, padx=5)
entry_value = tk.Entry(input_frame, font=("Arial", 12), width=10, justify="center")
entry_value.grid(row=0, column=1, padx=5)

# Convert Button
convert_btn = tk.Button(
    root, text="Convert", command=perform_conversion,
    font=("Arial", 13, "bold"), bg="#0078D7", fg="white",
    relief="raised", width=12
)
convert_btn.pack(pady=20)

# Result Label
result_label = tk.Label(root, text="", bg="#f4f6f7", font=("Arial", 13))
result_label.pack(pady=10)

# Footer
footer = tk.Label(root, text="Developed with ❤️ in Python", font=("Arial", 10), bg="#f4f6f7", fg="#777")
footer.pack(side="bottom", pady=10)

root.mainloop()

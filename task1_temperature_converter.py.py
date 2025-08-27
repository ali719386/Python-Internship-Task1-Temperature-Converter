# Internship Task 1: Temperature Converter

def temperature_converter():
    temp = input("Enter temperature (e.g., 37C or 98F): ").strip().upper()

    if temp[-1] == "C":
        celsius = float(temp[:-1])
        # Apply formula
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius}°C = {fahrenheit:.2f}°F")

    elif temp[-1] == "F":
        fahrenheit = float(temp[:-1])
        # Apply formula
        celsius = (fahrenheit - 32) * 5/9
        print(f"{fahrenheit}°F = {celsius:.2f}°C")

    else:
        # Error handling
        print("Invalid input! Please enter like 37C or 98F.")

temperature_converter()


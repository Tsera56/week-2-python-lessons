print("--- Temperature Converter ---")

temp = float(input("Enter temperature: "))
unit = input("Convert to (C/F): ").upper()

if unit == "C":
    converted = (temp - 32) * 5/9
    print(f"{temp}°F = {converted:.2f}°C")

elif unit == "F":
    converted = (temp * 9/5) + 32
    print(f"{temp}°C = {converted:.2f}°F")

else:
    print("Invalid unit.")
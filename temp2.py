# temperature_alert.py

# Accept temperature in Celsius
temp = float(input("Enter temperature in °C: "))

# Check condition
if temp < 20:
    status = "Cold"
elif 20 <= temp <= 30:
    status = "Normal"
else:
    status = "Hot"

# Convert to Fahrenheit
fahrenheit = (temp * 9/5) + 32

# Display results
print("Temperature:", temp, "°C")
print("Status:", status)
print("Temperature in Fahrenheit:", round(fahrenheit, 2), "°F")

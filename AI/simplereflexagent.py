#Create simple reflex agent program for fan
# Actuate fan ON/OFF based solely on current temperature threshold
temp = float(input("Enter the temperature:"))
if temp >= 25.50:
    print("Fan ON")
else:
    print("Fan OFF")

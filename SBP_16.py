#  Write a program that will determine weather when the value of temperature and humidity is provided by the user. 
Temperature = float(input("Enter the temperature in Celsius: "))
Humidity = float(input("Enter the humidity percentage: "))
if Temperature >= 30 and Humidity >= 90:
    print("The weather is hot and humid.")
elif Temperature >= 30 and Humidity < 90:
    print("The weather is hot.")
elif Temperature < 30 and Humidity >= 90:
    print("The weather is Cool and Humid.")
elif Temperature < 30 and Humidity < 90:
    print("The weather is Cool.")

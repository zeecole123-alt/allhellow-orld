def celsius_to_fahrenheit(celsius): 
    return (celsius * 9/5) + 32
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9
while True:
 choice1 = input("Convert temperature from Celsius to Fahrenheit? (yes/no): ")
 if choice1 == "yes":
  celcius = float(input("Enter temperature in Celsius: "))
  print(f"{celcius} Celsius is {celsius_to_fahrenheit(celcius)} Fahrenheit")
 else:
  choice2 = input("Convert temperature from Fahrenheit to Celsius? (yes/no): ")
  if choice2 == "yes":
   fahrenheit = float(input("Enter temperature in Fahrenheit: "))
   print(f"{fahrenheit} Fahrenheit is {fahrenheit_to_celsius(fahrenheit)} Celsius")
  else:
   break
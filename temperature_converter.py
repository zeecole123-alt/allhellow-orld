choice = input("Convert from celsius or fahrenheit?")
if choice == "celsius":
    temp = float(input("Whats the temperature in degrees"))
    result = ((temp * 9/5) + 32)
    print(result)
elif choice == "fahrenheit":
    temp = float(input("Whats the temperature in degrees"))
    result = (temp - 32) * 5/9
    print(result)
else:
    print("Invalid choice!")

shopping = ['milk', 'eggs', 'bread']

print("Milk is number 1")
print("Eggs is number 2")
print("Bread is number 3")

user_input = input("Would you like to add anything to the list")


if user_input == ("yes"):
    add = input("What would you like to add?")
    shopping.append(add)
    print(shopping)

elif user_input == ("no"):

    user_input = input("Would you like to remove anything?")

    if user_input == ("yes"):
        remove = input("what would you like to remove")
        shopping.remove(remove)
        print(shopping)

    else:
        print("Thanks for using our shopping list")

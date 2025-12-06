# lab_functions.py

# PART 1 - Basic Function Arguments
def describe_pet(animal_type, pet_name):
    print(f"I have a {animal_type} and its name is {pet_name}.")

print("PART 1")
describe_pet("dog", "Cobe")
describe_pet("cat", "Clide")
describe_pet("hamster", "Nibbles")


# PART 2 - Positional vs Keyword Arguments
print("\nPART 2")
describe_pet("dog", "Gigi")                            # positional
describe_pet("rabbit", "Chloe")                      # positional
describe_pet(pet_name="Milo", animal_type="cat")        # keyword
describe_pet(animal_type="bird", pet_name="Tweety")     # keyword


# PART 3 - Default Arguments
def describe_pet(pet_name, animal_type="dog"):
    print(f"I have a {animal_type} and its name is {pet_name}.")

print("\nPART 3")
describe_pet("Brownie")
describe_pet("Nugget", "chicken")


# PART 4 - Create Your Own Function
def order_drink(drink, size="medium", iced=False):
    if iced:
        return f"Your order: {size} iced {drink}"
    else:
        return f"Your order: {size} hot {drink}"

print("\nPART 4")
print(order_drink("coffee"))
print(order_drink("chocolate", "large", False))
print(order_drink("milk tea", size="small", iced=True))


# PART 5 - Mini Challenge (Calculator)
def compute(operation, num1, num2=1):
    if operation == "add":
        return num1 + num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "subtract":
        return num1 - num2
    else:
        return "Invalid operation"

print("\nPART 5")
print(compute("add", 5, 10))
print(compute("multiply", num1=3, num2=4))
print(compute("subtract", 20))
print(compute("divide", 10, 2))
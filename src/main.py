from utils import square, is_even, celsius_to_fahrenheit

def main():
    num= float(input("Enter a number:"))
    print(f"square: {square(num)}")
    if is_even(num):
        print(f"{num} is even")
    else:
        print(f"{num} is odd")

    print(f"As celsius, that's {celsius_to_fahrenheit(num)}°F") 

if __name__ == "__main__":
    main()

from utils import square, is_even, celsius_to_fahrenheit, greet

def main():
    name = input("What is your name? ") 
    print(greet(name))

    num= float(input("Enter a number:"))
    print(f"square: {square(num)}")

    if is_even(num):
        print(f"{num} is even")
    else:
        print(f"{num} is odd")
    print(f"As celsius, that's {celsius_to_fahrenheit(num)}°F")

if __name__ == "__main__":
    main()

#!/usr/bin/python3
def fizzbuzz():
    """Print 1 to 100, replacing multiples of 3 and 5 with Fizz and Buzz."""
    for number in range(1, 101):
        if number % 15 == 0:
            print("FizzBuzz", end=" ")
        elif number % 3 == 0:
            print("Fizz", end=" ")
        elif number % 5 == 0:
            print("Buzz", end=" ")
        else:
            print("{:d}".format(number), end=" ")

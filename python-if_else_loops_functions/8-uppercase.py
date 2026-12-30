#!/usr/bin/python3
def uppercase(str):
    """Print str in uppercase, followed by a new line."""
    for c in str:
        print("{:c}".format(ord(c) - 32 if "a" <= c <= "z" else ord(c)),
              end="")
    print("{}".format(""))

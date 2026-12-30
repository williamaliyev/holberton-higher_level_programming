#!/usr/bin/python3
for code in range(ord("a"), ord("z") + 1):
    if chr(code) not in "qe":
        print("{:c}".format(code), end="")

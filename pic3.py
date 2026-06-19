# This block of code prints out the picture below in the terminal

for x in range(6 - 1):
    for y in range(x + 1):
        print(" ", end = "")
    for z in range(2* (6 - x - 2) + 1):
        print("#", end = "")
    print()